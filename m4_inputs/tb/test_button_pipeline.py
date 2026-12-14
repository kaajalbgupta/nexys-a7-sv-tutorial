"""Tests for button_pipeline.sv (STABLE_CYCLES=16).

Predict before running: how many press pulses do 5 bouncy presses give
with bypass=0, and with bypass=1?
"""
import random

import cocotb
from cocotb.triggers import FallingEdge, RisingEdge, Timer

from bouncy import PulseCounter, bouncy_press, clean_press
from tbhelpers import as_int, run_sim, setup_clocked

PERIOD = 10.0      # ns
STABLE = 16        # STABLE_CYCLES the test builds with

# Edge counts, from the moment btn_async changes (at an arbitrary time) to the
# rising edge after which the output shows it. "Edge 1" is the first rising
# edge after the change.
#   sync2 shows it after edge 2. In bypass that is level.
#   debounce first samples the synchronized value at edge 3 and switches on
#   the STABLE-th sample in a row: edge 2 + STABLE.
#   rise_detect is registered (see test_rise_detect.py): one edge after level.
LEVEL_EDGES = {1: 2, 0: 2 + STABLE}     # keyed by bypass
PRESS_EDGES = {b: n + 1 for b, n in LEVEL_EDGES.items()}


def random_offset(rng: random.Random) -> float:
    """A moment within one period after a falling edge, 0.2 ns clear of both
    clock edges (a change right on a rising edge is a race in simulation)."""
    while True:
        t = round(rng.uniform(0.2, PERIOD - 0.2), 1)
        if abs(t - PERIOD / 2) >= 0.2:
            return t


async def change_async(dut, value: int, rng: random.Random) -> None:
    """Change btn_async at a random moment, not lined up with the clock."""
    await FallingEdge(dut.clk)
    await Timer(random_offset(rng), unit="ns")
    dut.btn_async.value = value


async def watch(dut, edges: int) -> list[tuple[int, int]]:
    """(level, press) read mid-cycle after each of the next `edges` rising edges."""
    seen = []
    for _ in range(edges):
        await RisingEdge(dut.clk)
        await FallingEdge(dut.clk)
        seen.append((as_int(dut.level), as_int(dut.press)))
    return seen


def check_window(seen, level_from: int, old: int, press_at: int | None, what: str):
    """level must be `old` before edge `level_from` and the new value from it
    on; press must be 1 at edge `press_at` only (never, if None)."""
    for i, (lvl, prs) in enumerate(seen, start=1):
        want_lvl = old if i < level_from else 1 - old
        want_prs = int(i == press_at)
        assert (lvl, prs) == (want_lvl, want_prs), (
            f"{what}: after edge {i} (level, press) = {(lvl, prs)}, "
            f"want {(want_lvl, want_prs)}. Edge-by-edge so far: {seen[:i]}")


async def start(dut, bypass: int) -> None:
    dut.btn_async.value = 0
    dut.bypass.value = bypass
    await setup_clocked(dut)


@cocotb.test()
async def smoke_clean_presses(dut):
    await start(dut, 0)
    presses = PulseCounter(dut.clk, dut.press)
    for _ in range(5):
        await clean_press(dut.btn_async)
    assert presses.count == 5, f"5 clean presses -> {presses.count} press pulses"


async def exact_latency(dut, bypass: int, trials: int) -> None:
    rng = random.Random(10 + bypass)
    lvl_n, prs_n = LEVEL_EDGES[bypass], PRESS_EDGES[bypass]
    tail = prs_n + 5
    for t in range(trials):
        await change_async(dut, 1, rng)
        check_window(await watch(dut, tail), lvl_n, 0, prs_n,
                     f"bypass={bypass} press {t}")
        await change_async(dut, 0, rng)
        check_window(await watch(dut, tail), lvl_n, 1, None,
                     f"bypass={bypass} release {t}")


@cocotb.test()
async def bypass_latency(dut):
    """bypass=1: level follows the pin 2 edges later, press 1 edge after that."""
    await start(dut, 1)
    await exact_latency(dut, 1, 40)


@cocotb.test()
async def debounced_latency(dut):
    """bypass=0: level only moves once the pin has held for STABLE cycles."""
    await start(dut, 0)
    await exact_latency(dut, 0, 15)


@cocotb.test()
async def short_blip(dut):
    """A clean pulse on the pin shorter than STABLE cycles: a press in bypass,
    nothing when debounced. Then the same with a just-long-enough pulse."""
    await start(dut, 1)
    rng = random.Random(3)
    for bypass in (1, 0):
        dut.bypass.value = bypass
        for t in range(10):
            short = rng.randint(3, STABLE - 2)
            presses = PulseCounter(dut.clk, dut.press)
            levels = PulseCounter(dut.clk, dut.level)
            await change_async(dut, 1, rng)
            await Timer(short * PERIOD, unit="ns")
            dut.btn_async.value = 0
            await Timer((STABLE + 10) * PERIOD, unit="ns")
            presses.stop()
            levels.stop()
            want = 1 if bypass else 0
            assert presses.count == want and (levels.count > 0) == bool(bypass), (
                f"bypass={bypass} blip {t} (~{short} cycles): {presses.count} press "
                f"cycles, level high for {levels.count} cycles; want {want} press")
    # Long enough: ~STABLE + 2 cycles always gives STABLE clean samples.
    presses = PulseCounter(dut.clk, dut.press)
    await change_async(dut, 1, rng)
    await Timer((STABLE + 2) * PERIOD, unit="ns")
    dut.btn_async.value = 0
    await Timer((STABLE + 10) * PERIOD, unit="ns")
    assert presses.count == 1, f"a {STABLE + 2}-cycle pulse gave {presses.count} press cycles, want 1"


@cocotb.test()
async def bouncy_presses(dut):
    """Why the debouncer is there: the same 5 bouncy presses, both ways."""
    counts = {}
    for bypass in (0, 1):
        await start(dut, bypass)
        presses = PulseCounter(dut.clk, dut.press)
        for i in range(5):
            await bouncy_press(dut.btn_async, rng=random.Random(100 + i))
        presses.stop()
        counts[bypass] = presses.count
    dut._log.info(f"5 bouncy presses: {counts[0]} press pulses debounced, "
                  f"{counts[1]} in bypass")
    assert counts[0] == 5, f"debounced: 5 bouncy presses -> {counts[0]} press pulses"
    assert counts[1] > 5, (f"bypass: 5 bouncy presses -> only {counts[1]} press "
                           "pulses; the bounces should show up as extra presses")


def test_button_pipeline():
    run_sim(__file__, "button_pipeline",
            ["rtl/sync2.sv", "rtl/debounce.sv", "rtl/rise_detect.sv", "rtl/button_pipeline.sv"],
            parameters={"STABLE_CYCLES": 16})
