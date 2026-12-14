"""Tests for rise_detect.sv.

Predict the waveform before running: d is 0 for 3 cycles, 1 for 5, 0 for 2,
1 for 1. Draw pulse.
"""
import random

import cocotb
from cocotb.triggers import RisingEdge

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked
from bouncy import PulseCounter

# The timing convention these tests pin down (a registered pulse):
#   d and rst are driven at mid-cycle k and captured by the next rising edge.
#   pulse, read at mid-cycle k, is decided by the values captured at the two
#   edges before it:
#       pulse[k] = d[k-1] & ~d[k-2]     and 0 if rst[k-1]
#   In words: pulse is 1 for the cycle right after the edge that first sees
#   d = 1. A purely combinational pulse (d & ~prev) would be one cycle earlier
#   and would fail these checks. If you want that design, say so and change
#   the model, rather than loosening it.
#
# The one place the spec doesn't decide: d held at 1 *through* reset. Is the
# first edge after reset a "rise"? Depends on what you reset the previous-d
# state to. Either answer is accepted there; everywhere else is exact.


def model(d: list[int], rst: list[int], k: int) -> int | None:
    """Expected pulse at mid-cycle k, or None if either value is fine.
    Index -1 is the in-reset cycle setup_clocked leaves us after."""
    def at(seq, i, before):
        return seq[i] if i >= 0 else before
    d1, d2 = at(d, k - 1, 0), at(d, k - 2, 0)
    r1, r2 = at(rst, k - 1, 1), at(rst, k - 2, 1)
    if r1:
        return 0
    if r2 and d1:
        return None   # first edge out of reset with d already high
    return int(d1 and not d2)


async def run_and_check(dut, d: list[int], rst: list[int] | None = None,
                        what: str = "") -> list[int]:
    """Drive d (and rst) one value per cycle, check pulse against the model
    every cycle (plus two trailing cycles), and return the observed pulses."""
    rst = rst or [0] * len(d)
    n = len(d)
    d = d + [d[-1]] * 2
    rst = rst + [0] * 2
    seen = []
    for k in range(n + 2):
        # Read before driving: the value the last edge left behind.
        got = as_int(dut.pulse)
        seen.append(got)
        want = model(d, rst, k)
        if want is not None and got != want:
            lo = max(0, k - 6)
            raise AssertionError(
                f"{what}cycle {k}: pulse={got}, want {want}\n"
                f"  cycles {lo}..{k}:\n"
                f"    d     {d[lo:k + 1]}\n"
                f"    rst   {rst[lo:k + 1]}\n"
                f"    pulse {seen[lo:k + 1]}\n"
                f"  (pulse[k] should be d[k-1] & ~d[k-2], or 0 if rst[k-1])")
        dut.d.value = d[k]
        dut.rst.value = rst[k]
        await mid_cycle(dut.clk)
    return seen


@cocotb.test()
async def smoke_one_pulse(dut):
    dut.d.value = 0
    await setup_clocked(dut)
    pulses = PulseCounter(dut.clk, dut.pulse)
    # d is driven just after a rising edge, as if it came from a flip-flop
    # (in button_pipeline it comes from the debouncer).
    await RisingEdge(dut.clk)
    dut.d.value = 1
    await mid_cycle(dut.clk, 10)
    assert pulses.count == 1, f"holding d=1 for 10 cycles gave {pulses.count} pulse cycles, want 1"


@cocotb.test()
async def pattern(dut):
    """The waveform in the docstring, checked cycle by cycle."""
    dut.d.value = 0
    await setup_clocked(dut)
    d = [0] * 3 + [1] * 5 + [0] * 2 + [1] + [0] * 3
    seen = await run_and_check(dut, d, what="pattern: ")
    assert sum(seen) == 2, f"two rises, got {sum(seen)} pulse cycles"


@cocotb.test()
async def toggling_every_cycle(dut):
    """d = 0,1,0,1,...: a rise every other cycle, so pulses come back to back
    with exactly one gap cycle between them."""
    dut.d.value = 0
    await setup_clocked(dut)
    d = [k % 2 for k in range(40)]
    seen = await run_and_check(dut, d, what="toggling: ")
    assert sum(seen) == 20, f"20 rises, got {sum(seen)} pulse cycles"


@cocotb.test()
async def held_high(dut):
    """One rise, then d stays 1 for a long time: exactly one pulse."""
    dut.d.value = 0
    await setup_clocked(dut)
    seen = await run_and_check(dut, [0] * 2 + [1] * 60, what="held high: ")
    assert sum(seen) == 1, f"one rise, got {sum(seen)} pulse cycles"


@cocotb.test()
async def held_low(dut):
    dut.d.value = 0
    await setup_clocked(dut)
    seen = await run_and_check(dut, [0] * 60, what="held low: ")
    assert sum(seen) == 0, f"d never rose, got {sum(seen)} pulse cycles"


@cocotb.test()
async def reset_cases(dut):
    """rst flattens pulse, including a rise that lands on a reset edge and
    toggling while reset is held."""
    dut.d.value = 0
    await setup_clocked(dut)
    #       rise during reset     toggle in reset    held through reset    rise right after
    d   = [0, 1, 1, 1, 0, 0] + [0, 1, 0, 1, 0, 1] + [1, 1, 1, 1, 1, 1] + [0, 0, 1, 1]
    rst = [0, 1, 0, 0, 0, 0] + [1, 1, 1, 1, 1, 1] + [0, 0, 1, 0, 0, 0] + [1, 0, 0, 0]
    await run_and_check(dut, d, rst, what="reset: ")


@cocotb.test()
async def random_against_model(dut):
    dut.d.value = 0
    await setup_clocked(dut)
    rng = random.Random(7)
    d, rst = [], []
    level = 0
    for _ in range(600):
        # Mix short and long runs so we get back-to-back rises and long holds.
        if rng.random() < rng.choice([0.15, 0.5]):
            level ^= 1
        d.append(level)
        rst.append(int(rng.random() < 0.03))
    seen = await run_and_check(dut, d, rst, what="random: ")
    rises = sum(1 for k in range(1, len(d)) if d[k] and not d[k - 1])
    resets = sum(rst)
    reset_high = sum(1 for k in range(len(d)) if rst[k] and d[k])
    assert rises > 100 and resets > 5 and reset_high > 3, (
        f"coverage: rises={rises} resets={resets} resets-with-d-high={reset_high}")
    dut._log.info(f"{rises} rises, {resets} reset cycles, {sum(seen)} pulse cycles")


def test_rise_detect():
    run_sim(__file__, "rise_detect", ["rtl/rise_detect.sv"])
