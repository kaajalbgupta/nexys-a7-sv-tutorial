"""Tests for board/m3_alt_calc.sv: remember the operation, keep the result live.

Needs your m2 calculator (all of m2 tasks 6-9).
Predict before running: SW = 0x0304, hold BTNL for 2 cycles, release, then
change SW to 0x0506 without pressing anything. What do the LEDs show at each
step, and how many clock edges after each change?
"""
import random
import sys

import cocotb

from tbhelpers import ROOT, as_int, mid_cycle, run_sim, settle, setup_clocked

sys.path.insert(0, str(ROOT / "m2_combinational" / "tb"))
from test_calc import BUTTONS, model  # noqa: E402  (the m2 calculator's model)


def set_buttons(dut, held: set[str]):
    for name in BUTTONS:
        getattr(dut, name).value = int(name in held)


def expect(remembered: set[str], sw: int) -> int:
    """What the LEDs should show: m2's calculator on the live SW."""
    return model(sw, {n: int(n in remembered) for n in BUTTONS})


def name(held: set[str]) -> str:
    return "+".join(n for n in BUTTONS if n in held) or "nothing"


async def start(dut):
    dut.SW.value = 0
    set_buttons(dut, set())
    await setup_clocked(dut, clk="CLK100MHZ", rst="CPU_RESETN", active_low=True)


async def press(dut, held: set[str], cycles: int = 1):
    """Hold `held` for `cycles` rising edges, then let go of everything."""
    set_buttons(dut, held)
    await mid_cycle(dut.CLK100MHZ, cycles)
    set_buttons(dut, set())


async def check_live(dut, remembered: set[str], where: str, n: int = 4):
    """Flip SW a few times with no clock edge in between: LED must follow."""
    for _ in range(n):
        sw = random.getrandbits(16)
        dut.SW.value = sw
        await settle()
        got, want = as_int(dut.LED), expect(remembered, sw)
        assert got == want, (f"{where}: remembered {name(remembered)}, SW={sw:#06x}: "
                             f"LED={got:#06x}, want {want:#06x}")


@cocotb.test()
async def nothing_before_first_press(dut):
    """After reset no operation is chosen, so LED stays 0 whatever SW does."""
    await start(dut)
    await check_live(dut, set(), "after reset, before any press", n=8)
    await mid_cycle(dut.CLK100MHZ, 3)                 # clock edges change nothing
    await check_live(dut, set(), "after reset, a few cycles later")


@cocotb.test()
async def each_button_then_live_switches(dut):
    """Press each button once; afterwards the result tracks SW with no press."""
    await start(dut)
    for btn in BUTTONS + BUTTONS[::-1]:
        await press(dut, {btn}, random.randint(1, 3))
        await check_live(dut, {btn}, f"after pressing {btn}")
        await mid_cycle(dut.CLK100MHZ, random.randint(1, 3))
        await check_live(dut, {btn}, f"{btn}, still remembered some cycles later")


@cocotb.test()
async def while_held(dut):
    """While a button is held, the LEDs show its operation (from the next edge)."""
    await start(dut)
    for btn in BUTTONS:
        set_buttons(dut, {btn})
        await mid_cycle(dut.CLK100MHZ)
        await check_live(dut, {btn}, f"holding {btn}")
    set_buttons(dut, set())


@cocotb.test()
async def several_buttons_and_release_order(dut):
    """Several buttons: m2's priority applies, and what is remembered is
    whatever was still held at the last edge before everything was released."""
    await start(dut)
    for _ in range(30):
        held = set(random.sample(BUTTONS, random.randint(2, 4)))
        set_buttons(dut, held)
        await mid_cycle(dut.CLK100MHZ)
        await check_live(dut, held, f"holding {name(held)}")
        # let go one button at a time, a clock edge or more apart
        order = random.sample(sorted(held), len(held))
        for btn in order[:-1]:
            held = held - {btn}
            set_buttons(dut, held)
            await mid_cycle(dut.CLK100MHZ, random.randint(1, 2))
            await check_live(dut, held, f"released {btn}, still holding {name(held)}")
        set_buttons(dut, set())
        await mid_cycle(dut.CLK100MHZ)
        await check_live(dut, held, f"released {order[-1]} last")


@cocotb.test()
async def reset_forgets(dut):
    """CPU_RESETN clears the operation, even while SW is non-zero."""
    await start(dut)
    for btn in BUTTONS:
        await press(dut, {btn})
        await check_live(dut, {btn}, f"after pressing {btn}")
        dut.CPU_RESETN.value = 0
        await mid_cycle(dut.CLK100MHZ)
        dut.CPU_RESETN.value = 1
        await check_live(dut, set(), f"pressed {btn}, then reset")
        await mid_cycle(dut.CLK100MHZ, 2)
        await check_live(dut, set(), f"pressed {btn}, reset, then waited")


@cocotb.test()
async def random_sequence(dut):
    """A long random mix of presses, idle stretches, switch flips and resets,
    checked against a model of what should be remembered."""
    await start(dut)
    remembered: set[str] = set()
    for step in range(300):
        r = random.random()
        if r < 0.05:
            dut.CPU_RESETN.value = 0
            await mid_cycle(dut.CLK100MHZ)
            dut.CPU_RESETN.value = 1
            remembered = set()
            where = "reset"
        elif r < 0.45:
            held = set(random.sample(BUTTONS, random.choice([1, 1, 1, 2])))
            await press(dut, held, random.randint(1, 3))
            remembered = held
            where = f"pressed {name(held)}"
        else:
            await mid_cycle(dut.CLK100MHZ, random.randint(1, 4))
            where = "idle"
        await check_live(dut, remembered, f"step {step} ({where})", n=2)


def test_m3_alt_calc():
    m2 = "../m2_combinational/"
    run_sim(__file__, "m3_alt_calc",
            [m2 + "rtl/mult.sv", m2 + "rtl/leading_one.sv", m2 + "rtl/num_ones.sv",
             m2 + "rtl/add_sub.sv", m2 + "board/m2_calc.sv",
             "rtl/reg_en.sv", "board/m3_alt_calc.sv"])
