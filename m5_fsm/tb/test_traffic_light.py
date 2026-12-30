"""Tests for traffic_light.sv, with GREEN=3, YELLOW=1, ALL_RED=1 ticks and a
tick every 4 clock cycles (tick_driver below, complete).

Predict the waveform before running: draw the state and the ns/ew colours
for the first 12 ticks after reset, and where walk is high if ped is held.
"""
import random

import cocotb
from cocotb.triggers import FallingEdge

from tbhelpers import as_int, mid_cycle, run_sim, settle, setup_clocked

COLOR = {0b100: "R", 0b110: "Y", 0b010: "G"}
TICK_EVERY = 4
GREEN, YELLOW, ALL_RED = 3, 1, 1        # durations in ticks, see the bottom

# One full trip round the state machine: (lights, how many ticks they last).
SEQUENCE = [("GR", GREEN), ("YR", YELLOW), ("RR", ALL_RED),
            ("RG", GREEN), ("RY", YELLOW), ("RR", ALL_RED)]
ALLOWED = {name for name, _ in SEQUENCE}


class Model:
    """What the lights should be. Call step() once per rising clock edge."""

    def __init__(self):
        self.phase = 0          # index into SEQUENCE
        self.ticks = 0          # ticks already spent in this phase

    @property
    def lights(self) -> str:
        return SEQUENCE[self.phase][0]

    def step(self, rst: int, tick: int) -> None:
        if rst:
            self.phase = self.ticks = 0
        elif tick:
            self.ticks += 1
            if self.ticks == SEQUENCE[self.phase][1]:
                self.phase = (self.phase + 1) % len(SEQUENCE)
                self.ticks = 0


def lights(dut) -> str:
    """Current lights as a 2-letter string, NS then EW: e.g. "GR" or "RY"."""
    return COLOR.get(as_int(dut.ns_rgb), "?") + COLOR.get(as_int(dut.ew_rgb), "?")


def diff(want: list[str], seen: list[str], unit: str) -> str:
    """Failure message with want and saw lined up, and ^^ under each mismatch."""
    bad = [i for i, (w, s) in enumerate(zip(want, seen)) if w != s]
    if not bad:
        return "no difference"
    i = bad[0]
    marks = " ".join("^^" if w != s else "  " for w, s in zip(want, seen))
    return (f"{len(bad)} of {len(want)} wrong, first at {unit} {i}: want {want[i]}, saw {seen[i]}\n"
            f"| want  {' '.join(want)}\n| saw   {' '.join(seen)}\n| diff  {marks.rstrip()}")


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
    """Three trips through every state, with a steady tick."""
    dut.tick.value = 0
    dut.ped.value = 0
    await setup_clocked(dut)
    cocotb.start_soon(tick_driver(dut))
    want = [name for name, ticks in SEQUENCE for _ in range(ticks)] * 3
    seen = await record(dut, len(want))
    assert seen == want, diff(want, seen, "tick")


@cocotb.test()
async def tick_off_holds(dut):
    """With tick = 0 the lights never change, whichever state they're in."""
    dut.tick.value = 0
    dut.ped.value = 0
    await setup_clocked(dut)
    for ticks_so_far in range(sum(ticks for _, ticks in SEQUENCE)):
        # Let the design settle, then it has to hold for 50 cycles.
        await mid_cycle(dut.clk, 2)
        before = lights(dut)
        for cycle in range(50):
            await mid_cycle(dut.clk)
            assert lights(dut) == before, (
                f"after {ticks_so_far} ticks: lights went {before} -> {lights(dut)} "
                f"with tick = 0 (cycle {cycle})")
        dut.tick.value = 1
        await mid_cycle(dut.clk)
        dut.tick.value = 0


@cocotb.test()
async def tick_always_on(dut):
    """With tick = 1 all the time, a tick is a clock cycle: green lasts 3 cycles."""
    dut.tick.value = 1
    dut.ped.value = 0
    await setup_clocked(dut)
    want = [name for name, ticks in SEQUENCE for _ in range(ticks)] * 3
    seen = []
    for _ in want:
        seen.append(lights(dut))
        await mid_cycle(dut.clk)
    assert seen == want, diff(want, seen, "cycle")


@cocotb.test()
async def walk_is_mealy(dut):
    """walk follows ped with no clock edge in between, but only when both are red."""
    dut.tick.value = 0
    dut.ped.value = 0
    await setup_clocked(dut)
    cocotb.start_soon(tick_driver(dut))
    checked = set()
    for _ in range(100):
        now = lights(dut)
        for ped in (1, 0, 1, 0):
            dut.ped.value = ped
            await settle()              # 1 ns: still before the next rising edge
            want = int(now == "RR" and ped)
            assert as_int(dut.walk) == want, (
                f"lights {now}, ped just became {ped}: walk = {as_int(dut.walk)}, want {want}")
        checked.add(now)
        await mid_cycle(dut.clk)
    assert "RR" in checked and len(checked) > 1, f"only saw lights {sorted(checked)}"


@cocotb.test()
async def only_allowed_lights(dut):
    """Safety: no input sequence may ever show a combination outside ALLOWED."""
    rng = random.Random(1)
    dut.tick.value = 0
    dut.ped.value = 0
    await setup_clocked(dut)
    for cycle in range(1000):
        assert lights(dut) in ALLOWED, f"cycle {cycle}: unsafe lights {lights(dut)}"
        dut.tick.value = rng.randint(0, 1)
        dut.ped.value = rng.randint(0, 1)
        dut.rst.value = int(rng.random() < 0.02)
        await mid_cycle(dut.clk)


def timeline(rows: list[dict]) -> str:
    """One column per clock cycle: the inputs in it, and the lights during it."""
    out = []
    for name in ("cycle", "rst", "tick", "ped", "want", "saw"):
        out.append(f"| {name:<6}" + " ".join(f"{r[name]:>3}" for r in rows))
    marks = " ".join(" ^^" if r["want"] != r["saw"] else "   " for r in rows)
    return "\n".join(out + [f"| {'diff':<6}{marks.rstrip()}"])


@cocotb.test()
async def random_against_model(dut):
    """Random tick, ped and rst, compared with Model on every clock cycle.

    On a mismatch it keeps going for a few cycles, then prints the timeline.
    A "w" after the lights means walk = 1.
    """
    BEFORE, AFTER = 16, 8               # cycles to print around the first mismatch
    rng = random.Random(7)
    dut.tick.value = 0
    dut.ped.value = 0
    await setup_clocked(dut)
    model = Model()
    reset_from = set()
    rows, first_bad = [], None
    tick_chance = 0.5
    for cycle in range(3000):
        if cycle % 50 == 0:             # mix slow, medium and constant ticks
            tick_chance = rng.choice([0.1, 0.5, 1.0])
        tick = int(rng.random() < tick_chance)
        rst = int(rng.random() < 0.03)
        ped = rng.randint(0, 1)
        dut.tick.value = tick
        dut.rst.value = rst
        dut.ped.value = ped
        await settle()                  # still before the next rising edge
        want = model.lights + ("w" if model.lights == "RR" and ped else "")
        saw = lights(dut) + ("w" if as_int(dut.walk) else "")
        rows.append(dict(cycle=cycle, rst=rst, tick=tick, ped=ped, want=want, saw=saw))
        if first_bad is None and want != saw:
            first_bad = cycle
        if first_bad is not None and cycle == first_bad + AFTER:
            break
        if rst:
            reset_from.add(model.phase)
        await mid_cycle(dut.clk)
        model.step(rst, tick)
    if first_bad is not None:
        bad = rows[first_bad]
        raise AssertionError(
            f"first wrong at cycle {first_bad}: want {bad['want']}, saw {bad['saw']}\n"
            + timeline(rows[max(0, first_bad - BEFORE):]))
    # Make sure the random run reset the design from every state.
    assert len(reset_from) == len(SEQUENCE), f"only reset from phases {sorted(reset_from)}"


def test_traffic_light():
    run_sim(__file__, "traffic_light", ["rtl/traffic_light.sv"],
            parameters={"GREEN_TICKS": GREEN, "YELLOW_TICKS": YELLOW, "ALL_RED_TICKS": ALL_RED})
