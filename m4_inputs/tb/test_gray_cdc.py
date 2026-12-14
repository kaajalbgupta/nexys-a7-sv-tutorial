"""Tests for gray_cdc.sv: a counter crossing from a 10 ns clock to a dst
clock that is slower (15.4 ns, roughly the board's 65 MHz) or faster (6.3 ns),
at a random phase.

Predict before running: the counter goes 3 -> 4 just as a dst_clk edge
samples `crossing`. In plain binary (011 -> 100) and in Gray code, which values
could the dst side's first flops catch? Which of those are real counts?
"""
import random

import cocotb
import pytest
from cocotb.triggers import FallingEdge, Timer

from tbhelpers import as_int, run_sim
from twoclock import Watcher, dst_period_from_env, start_two_clocks


@cocotb.test()
async def counter_crossing(dut):
    width = len(dut.src_data)
    mod = 1 << width
    dst_ns = dst_period_from_env()
    rng = random.Random(width * 1000 + round(dst_ns * 10))
    clocks = await start_two_clocks(dut, dst_ns, seed=rng.getrandbits(32))

    crossing = Watcher(clocks, dut.crossing, "src")
    out = Watcher(clocks, dut.dst_data, "dst")
    assert out.value == 0, f"after reset dst_data = {out.value:#x}, want 0"
    settle_ns = 5 * dst_ns + 3 * 10

    total = 0           # the counter's value without wrapping
    matched = 0         # the unwrapped count dst_data showed most recently
    checked_outputs = 0

    def check_outputs():
        """Every new dst_data value must be a count the counter really had,
        no earlier than the last one shown and no later than now."""
        nonlocal matched, checked_outputs
        for _, v in out.changes[checked_outputs + 1:]:
            ahead = (v - matched) % mod
            assert matched + ahead <= total, (
                f"dst_data = {v:#x}, but the counter has only reached "
                f"{total % mod:#x}: not a value it has had yet")
            matched += ahead
        checked_outputs = len(out.changes) - 1

    def check_cross():
        prev = crossing.changes[0][1]
        for t, v in crossing.changes[1:]:
            flipped = bin(prev ^ v).count("1")
            assert flipped == 1, (
                f"crossing changed {prev:#0{width + 2}b} -> {v:#0{width + 2}b} at "
                f"{clocks.describe(t)}: {flipped} bits flipped at once. If the "
                f"dst side samples mid-change it can catch any mix of the two.")
            prev = v

    for burst in range(40):
        # A burst of counting: sometimes every cycle, sometimes sparse.
        p_count = rng.choice([1.0, 0.5, 0.1])
        for _ in range(rng.randint(5, 60)):
            await FallingEdge(dut.src_clk)
            if rng.random() < p_count:
                total += 1
                dut.src_data.value = total % mod
        # Then hold still long enough for the dst side to catch up.
        await Timer(settle_ns, unit="ns")
        crossing.check()
        out.check()
        check_cross()
        check_outputs()
        got = as_int(dut.dst_data)
        assert got == total % mod, (
            f"burst {burst}: counter stopped at {total % mod:#x} {settle_ns} ns ago, "
            f"but dst_data is {got:#x}")

    assert total > 2 * mod, f"coverage: only {total} counts, the counter never wrapped twice"
    assert len(crossing.changes) > 100, "coverage: crossing hardly changed"


@pytest.mark.parametrize("dst_ns", [15.4, 6.3])
def test_gray_cdc(dst_ns):
    run_sim(__file__, "gray_cdc", ["rtl/sync2.sv", "rtl/gray_cdc.sv"],
            parameters={"WIDTH": 8}, env={"DST_NS": dst_ns})
