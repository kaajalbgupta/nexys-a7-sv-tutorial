"""Tests for strobe_gen.sv with small DIV values.

Predict the waveform: DIV=5. Draw clk and tick for 15 cycles after reset.
How wide is each tick pulse? How far apart are their rising edges?
"""
import cocotb
import pytest

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked, todo


async def tick_cycles(dut, n: int) -> list[int]:
    """Return the list of cycle indices (0-based, after reset) where tick == 1."""
    hits = []
    for i in range(n):
        if as_int(dut.tick):
            hits.append(i)
        await mid_cycle(dut.clk)
    return hits


@cocotb.test()
async def smoke_rate(dut):
    div = int(dut.DIV.value)
    await setup_clocked(dut)
    hits = await tick_cycles(dut, 10 * div)
    assert len(hits) == 10, f"DIV={div}: expected 10 ticks in {10*div} cycles, got {len(hits)}"


@cocotb.test()
async def spacing_and_width(dut):
    div = int(dut.DIV.value)
    await setup_clocked(dut)
    hits = await tick_cycles(dut, 10 * div)
    # TODO(task 4): assert that
    #   - consecutive ticks are exactly `div` cycles apart
    #   - the first tick is where you decided it should be after reset
    #   - (for div > 1) tick is never high two cycles in a row
    todo(f"check spacing (tick seen at cycles {hits[:4]}...)")


@pytest.mark.parametrize("div", [1, 2, 5, 16])
def test_strobe_gen(div):
    run_sim(__file__, "strobe_gen", ["rtl/strobe_gen.sv"], parameters={"DIV": div})
