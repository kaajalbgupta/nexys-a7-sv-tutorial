"""Tests for sync2.sv.

Predict the waveform before running: d changes at an arbitrary moment between
clock edges. Draw clk, d, both flops and q.
"""
import random

import cocotb
import pytest
from cocotb.triggers import RisingEdge, Timer

from tbhelpers import as_int, mid_cycle, run_sim, start_clock

PERIOD = 10.0   # ns, the 100 MHz board clock


def random_offset(rng: random.Random) -> float:
    """A random moment within one clock period, measured from a falling edge,
    staying 0.2 ns clear of the rising edge (+5 ns) and the next falling edge.
    A change exactly on a rising edge is a race in simulation (and a setup/hold
    violation in hardware), so the test avoids it."""
    while True:
        t = round(rng.uniform(0.2, PERIOD - 0.2), 1)
        if abs(t - PERIOD / 2) >= 0.2:
            return t


def new_value(rng: random.Random, old: int, width: int) -> int:
    """A random value for d that differs from `old`."""
    while True:
        v = rng.getrandbits(width)
        if v != old:
            return v


@cocotb.test()
async def smoke_passes_through(dut):
    dut.d.value = 0
    start_clock(dut.clk)
    await mid_cycle(dut.clk, 3)
    dut.d.value = (1 << len(dut.d)) - 1
    await mid_cycle(dut.clk, 3)
    assert as_int(dut.q) == (1 << len(dut.d)) - 1, "q never followed d"


@cocotb.test()
async def latency_is_two(dut):
    """d changes at a random moment; q must follow on exactly the 2nd rising
    edge after the change: still old after the 1st, new after the 2nd."""
    width = len(dut.d)
    rng = random.Random(width)
    old = 0
    dut.d.value = old
    start_clock(dut.clk, PERIOD)
    await mid_cycle(dut.clk, 3)                    # both flops now hold 0
    for trial in range(100):
        await mid_cycle(dut.clk)
        offset = random_offset(rng)
        await Timer(offset, unit="ns")
        new = new_value(rng, old, width)
        dut.d.value = new
        where = f"trial {trial}: d {old:#x} -> {new:#x}, {offset} ns after a falling edge"

        await RisingEdge(dut.clk)                  # 1st edge after the change
        await Timer(1, unit="ns")
        got = as_int(dut.q)
        assert got == old, f"{where}: q={got:#x} after one edge, should still be {old:#x}"

        await RisingEdge(dut.clk)                  # 2nd edge after the change
        await Timer(1, unit="ns")
        got = as_int(dut.q)
        assert got == new, f"{where}: q={got:#x} after two edges, want {new:#x}"
        old = new


@cocotb.test()
async def random_stream(dut):
    """d changes at random moments, sometimes every cycle. At every rising
    edge, q must take the value d had at the previous rising edge, so
    nothing is skipped, reordered or held for too long."""
    width = len(dut.d)
    rng = random.Random(100 + width)
    dut.d.value = 0
    start_clock(dut.clk, PERIOD)
    await mid_cycle(dut.clk, 3)

    async def wiggle_d():
        while True:
            await RisingEdge(dut.clk)
            if rng.random() < 0.6:                 # often, but not every cycle
                await Timer(round(rng.uniform(0.2, PERIOD - 0.2), 1), unit="ns")
                dut.d.value = rng.getrandbits(width)

    driver = cocotb.start_soon(wiggle_d())
    seen = [0, 0]                                  # d at each rising edge so far
    for edge in range(300):
        await RisingEdge(dut.clk)
        seen.append(as_int(dut.d))                 # d just before this edge
        await Timer(1, unit="ns")
        got, want = as_int(dut.q), seen[-2]
        assert got == want, (f"edge {edge}: q={got:#x}, want {want:#x} "
                             f"(d at recent edges, newest last: {[hex(v) for v in seen[-4:]]})")
    driver.cancel()


@pytest.mark.parametrize("width", [1, 4])
def test_sync2(width):
    run_sim(__file__, "sync2", ["rtl/sync2.sv"], parameters={"WIDTH": width})
