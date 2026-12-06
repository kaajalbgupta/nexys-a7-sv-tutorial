"""Tests for traffic_light.sv, with GREEN=3, YELLOW=1, ALL_RED=1 ticks and a
tick every 4 clock cycles (tick_driver below, complete).

Predict the waveform BEFORE running: draw the state (as names) and ns/ew colors
for the first 12 ticks after reset. Mark where walk can go high if ped is held
the whole time. Then `make waves M=m5 T=traffic`: Surfer shows enum states by
value; can you match them to your names?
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
    # TODO(task 1): build the expected list of 24 entries from the parameters
    # (GREEN=3, YELLOW=1, ALL_RED=1: e.g. ["GR"] * 3 + ...) and compare.
    # If it's off by one somewhere, look at the waves: is it your RTL or your
    # model that's wrong? Then decide which one should change.
    todo(f"compare against the expected sequence; saw {''.join(s[0] + s[1] + ' ' for s in seen)}")


@cocotb.test()
async def walk_is_mealy(dut):
    dut.tick.value = 0
    dut.ped.value = 0
    await setup_clocked(dut)
    cocotb.start_soon(tick_driver(dut))
    # TODO(task 2): show that walk depends on ped *within* a state:
    #   - wait until lights() == "RR"
    #   - with ped = 0, walk must be 0
    #   - set ped = 1, and without waiting for a clock edge (use settle()
    #     from tbhelpers), walk must be 1
    #   - in any state that isn't "RR", walk must be 0 even with ped = 1
    todo("write walk_is_mealy()")


def test_traffic_light():
    run_sim(__file__, "traffic_light", ["rtl/traffic_light.sv"],
            parameters={"GREEN_TICKS": 3, "YELLOW_TICKS": 1, "ALL_RED_TICKS": 1})
