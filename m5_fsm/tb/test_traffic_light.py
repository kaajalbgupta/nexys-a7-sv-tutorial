"""Tests for traffic_light.sv, with GREEN=3, YELLOW=1, ALL_RED=1 ticks and a
tick every 4 clock cycles (tick_driver below, complete).

Predict the waveform before running: draw the state and the ns/ew colours
for the first 12 ticks after reset, and where walk is high if ped is held.
"""
import cocotb
from cocotb.triggers import FallingEdge

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked, todo

COLOR = {0b100: "R", 0b110: "Y", 0b010: "G"}
TICK_EVERY = 4


def lights(dut) -> str:
    """Current lights as a 2-letter string, NS then EW: e.g. "GR" or "RY"."""
    return COLOR.get(as_int(dut.ns_rgb), "?") + COLOR.get(as_int(dut.ew_rgb), "?")


async def tick_driver(dut):
    """Pulse dut.tick for one cycle every TICK_EVERY cycles, forever."""
    n = 0
    while True:
        dut.tick.value = 1 if n % TICK_EVERY == 0 else 0
        n += 1
        await FallingEdge(dut.clk)


async def record(dut, ticks: int) -> list[str]:
    """lights() sampled once per tick period, for `ticks` periods."""
    seen = []
    for _ in range(ticks):
        seen.append(lights(dut))
        await mid_cycle(dut.clk, TICK_EVERY)
    return seen


@cocotb.test()
async def smoke_reset_state(dut):
    dut.tick.value = 0
    dut.ped.value = 0
    await setup_clocked(dut)
    assert lights(dut) == "GR", f"after reset want NS green / EW red (GR), got {lights(dut)}"


@cocotb.test()
async def full_cycle(dut):
    dut.tick.value = 0
    dut.ped.value = 0
    await setup_clocked(dut)
    cocotb.start_soon(tick_driver(dut))
    seen = await record(dut, 24)
    todo(f"task 1: check the sequence; saw {' '.join(seen)}")


@cocotb.test()
async def walk_is_mealy(dut):
    dut.tick.value = 0
    dut.ped.value = 0
    await setup_clocked(dut)
    cocotb.start_soon(tick_driver(dut))
    todo("task 2: test walk")


def test_traffic_light():
    run_sim(__file__, "traffic_light", ["rtl/traffic_light.sv"],
            parameters={"GREEN_TICKS": 3, "YELLOW_TICKS": 1, "ALL_RED_TICKS": 1})
