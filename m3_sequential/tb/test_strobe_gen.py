"""Tests for strobe_gen.sv with small DIV values.

Predict the waveform before running: DIV=5. Draw clk and tick for 15
cycles after reset.
"""
import random

import cocotb
import pytest

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked

# Cycle numbering used throughout: cycle i is the sample taken i rising edges
# after reset was released. Cycle 0 is the output while still in reset.


async def tick_cycles(dut, n: int) -> list[int]:
    """Sample cycles 0..n; return the cycle numbers where tick == 1."""
    hits = []
    for i in range(n + 1):
        if as_int(dut.tick):
            hits.append(i)
        if i < n:
            await mid_cycle(dut.clk)
    return hits


def check_ticks(hits: list[int], div: int, n: int, where: str) -> int:
    """Check one reset-free stretch of cycles 0..n; return the first tick."""
    assert hits, f"{where}: no tick in {n} cycles after reset"
    first = hits[0]
    # For DIV > 1, tick must be low in reset (cycle 0). For DIV = 1 "every
    # cycle" may include the reset cycle, so either 0 or 1 is fine.
    lo = 0 if div == 1 else 1
    assert lo <= first <= div, (
        f"{where}: first tick at cycle {first}; it must come within the first "
        f"DIV={div} edges after reset" + ("" if lo == 0 else ", and not during reset"))
    gaps = [b - a for a, b in zip(hits, hits[1:])]
    assert all(g == div for g in gaps), (
        f"{where}: tick spacing should always be {div}, got ticks at {hits[:8]}")
    # Every whole DIV-cycle window must hold a tick, so none may be missing
    # at the end either.
    assert n - hits[-1] < div, f"{where}: ticks stopped after cycle {hits[-1]}"
    return first


@cocotb.test()
async def smoke_rate(dut):
    div = int(dut.DIV.value)
    await setup_clocked(dut)
    hits = await tick_cycles(dut, 10 * div)
    ticks = [h for h in hits if h >= 1]          # skip the in-reset sample
    assert len(ticks) == 10, f"DIV={div}: expected 10 ticks in {10*div} cycles, got {len(ticks)}"


@cocotb.test()
async def spacing_and_width(dut):
    div = int(dut.DIV.value)
    await setup_clocked(dut)
    n = 10 * div
    hits = await tick_cycles(dut, n)
    first = check_ticks(hits, div, n, f"DIV={div}")
    # Spacing of exactly div also rules out two-cycle pulses when div > 1,
    # and for div == 1 it means tick stays high.
    dut._log.info("DIV=%d: first tick %d cycle(s) after reset", div, first)


@cocotb.test()
async def random_resets(dut):
    """Resets at random moments; after each, ticks restart with the same timing."""
    div = int(dut.DIV.value)
    rng = random.Random(div)
    dut.rst.value = 0
    await setup_clocked(dut)
    # A reset roughly every 6*div cycles: usually several full periods in
    # between, sometimes a reset in the middle of a period.
    p_rst = 1 / (6 * div)
    stretches = []                  # (hits, length) for each reset-free stretch
    hits, cycle = [], 0
    in_reset_samples = 0
    for _ in range(60 * div + 50):
        rst = int(rng.random() < p_rst)
        dut.rst.value = rst
        await mid_cycle(dut.clk)
        if rst:
            if div > 1:
                assert as_int(dut.tick) == 0, f"DIV={div}: tick high while rst was held"
            in_reset_samples += 1
            if cycle:
                stretches.append((hits, cycle))
            hits, cycle = [], 0
            continue
        cycle += 1
        if as_int(dut.tick):
            hits.append(cycle)
    stretches.append((hits, cycle))

    firsts, short_firsts = set(), []
    long_ones = 0
    for k, (h, n) in enumerate(stretches):
        if n >= div:                  # long enough that a tick is due
            firsts.add(check_ticks(h, div, n, f"DIV={div}, stretch {k}"))
            long_ones += n >= 3 * div
        elif h:                       # cut short by a reset: at most one tick
            assert len(h) == 1, f"DIV={div}, stretch {k}: ticks at {h} in only {n} cycles"
            short_firsts.append(h[0])
    assert len(firsts) == 1, f"DIV={div}: first tick after reset varies: {sorted(firsts)}"
    assert all(f in firsts for f in short_firsts), (
        f"DIV={div}: first tick after reset varies: {sorted(firsts)} vs {short_firsts}")
    assert in_reset_samples >= 3 and long_ones >= 3, (
        f"coverage: {in_reset_samples} resets, {long_ones} stretches of 3+ periods")


@pytest.mark.parametrize("div", [1, 2, 5, 16])
def test_strobe_gen(div):
    run_sim(__file__, "strobe_gen", ["rtl/strobe_gen.sv"], parameters={"DIV": div})
