"""Tests for debounce.sv with STABLE_CYCLES=16 (the board uses 1_000_000).

Predict the waveform before running: a bouncy press (blips of up to ~6
cycles), held, then a bouncy release. Draw d and q.
"""
import random

import cocotb
from cocotb.triggers import Timer

from bouncy import PulseCounter, bouncy_press, clean_press
from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked

# The timing convention these tests pin down: q changes on the rising edge
# that samples d's new value for the STABLE_CYCLES-th time in a row. With d
# driven at mid-cycle, q still shows the old value after STABLE_CYCLES - 1
# edges and the new one after STABLE_CYCLES. If your design is deliberately
# one cycle later, change this (and say why in debounce.sv's header) rather
# than loosening the checks.
def latency(stable: int) -> int:
    return stable


async def drive(dut, value: int, cycles: int) -> None:
    """Hold d at `value` for `cycles` rising edges (driven at mid-cycle)."""
    dut.d.value = value
    await mid_cycle(dut.clk, cycles)


async def expect_q_over(dut, cycles: int, want: list[int] | int, what: str) -> None:
    """Advance `cycles` edges with d unchanged, checking q after each one.
    `want` is one value for all, or a list with one entry per edge."""
    wants = want if isinstance(want, list) else [want] * cycles
    for i, w in enumerate(wants):
        await mid_cycle(dut.clk)
        got = as_int(dut.q)
        assert got == w, f"{what}: after edge {i + 1}, q={got}, want {w}"


@cocotb.test()
async def smoke_clean_press(dut):
    dut.d.value = 0
    await setup_clocked(dut)
    dut.d.value = 1
    await Timer(1000, unit="ns")
    assert as_int(dut.q) == 1, "q should be 1 after d held 1 for 100 cycles"


@cocotb.test()
async def one_transition_per_edge(dut):
    dut.d.value = 0
    await setup_clocked(dut)
    q_mon = PulseCounter(dut.clk, dut.q)
    for i in range(5):
        before = (len(q_mon.rises), len(q_mon.falls))
        rng = random.Random(i)

        async def check_held():
            await Timer(1500, unit="ns")   # bounce is long over, still holding
            assert as_int(dut.q) == 1, f"press {i}: q={as_int(dut.q)} while the button is held"

        cocotb.start_soon(check_held())
        await bouncy_press(dut.d, rng=rng)
        rises = len(q_mon.rises) - before[0]
        falls = len(q_mon.falls) - before[1]
        assert (rises, falls) == (1, 1), (
            f"press {i}: q rose {rises} and fell {falls} times; one bouncy press "
            f"should give exactly one of each")
        assert as_int(dut.q) == 0, f"press {i}: q={as_int(dut.q)} after release"


@cocotb.test()
async def exact_delay_and_glitch_rejection(dut):
    n = int(dut.STABLE_CYCLES.value)
    lat = latency(n)
    dut.d.value = 0
    await setup_clocked(dut)
    await expect_q_over(dut, 2 * n, 0, "after reset, d=0")

    # Clean rise: q flips on exactly the lat-th edge, not one sooner.
    dut.d.value = 1
    await expect_q_over(dut, lat, [0] * (lat - 1) + [1], "d 0->1")
    await expect_q_over(dut, n, 1, "d held at 1")

    # Clean fall, same rule.
    dut.d.value = 0
    await expect_q_over(dut, lat, [0 if k == lat - 1 else 1 for k in range(lat)], "d 1->0")

    # A blip one cycle too short is ignored entirely...
    await drive(dut, 1, n - 1)
    dut.d.value = 0
    await expect_q_over(dut, 2 * n, 0, f"after a {n - 1}-cycle blip of 1")
    # ...and one of exactly STABLE_CYCLES gets through.
    await drive(dut, 1, n)
    assert as_int(dut.q) == 1, f"q={as_int(dut.q)} after d=1 for exactly {n} cycles"
    dut.d.value = 0
    await expect_q_over(dut, lat, [1] * (lat - 1) + [0], f"back to 0 after an {n}-cycle 1")

    # "Consecutive": n-1 cycles of 1, a one-cycle dip, then 1 again. The count
    # must restart at the dip, so q waits a full lat edges after it.
    await drive(dut, 1, n - 1)
    await drive(dut, 0, 1)
    assert as_int(dut.q) == 0, "q rose during the dip"
    dut.d.value = 1
    await expect_q_over(dut, lat, [0] * (lat - 1) + [1],
                        f"d=1 again after {n - 1} cycles of 1 and a 1-cycle dip")
    # The same in the other direction, starting from q=1.
    await drive(dut, 0, n - 1)
    await drive(dut, 1, 1)
    assert as_int(dut.q) == 1, "q fell during the dip"
    dut.d.value = 0
    await expect_q_over(dut, lat, [1] * (lat - 1) + [0],
                        f"d=0 again after {n - 1} cycles of 0 and a 1-cycle dip")


@cocotb.test()
async def random_against_model(dut):
    """Random runs of d (1 to 2*STABLE_CYCLES cycles long), checked every
    cycle against a model of the rule above."""
    n = int(dut.STABLE_CYCLES.value)
    assert latency(n) == n, "the model assumes latency(n) == n; update it with latency()"
    rng = random.Random(4)
    dut.d.value = 0
    await setup_clocked(dut)
    q, last, run = 0, 0, 0          # model: q, last sample of d, run length
    cycle = 0
    for _ in range(300):
        value, length = rng.getrandbits(1), rng.randint(1, 2 * n)
        dut.d.value = value
        for _ in range(length):
            await mid_cycle(dut.clk)
            cycle += 1
            run = run + 1 if value == last else 1
            last = value
            if run >= n:
                q = value
            got = as_int(dut.q)
            assert got == q, (f"cycle {cycle}: d has been {value} for {run} edge(s), "
                              f"q={got}, want {q}")


def test_debounce():
    run_sim(__file__, "debounce", ["rtl/debounce.sv"], parameters={"STABLE_CYCLES": 16})
