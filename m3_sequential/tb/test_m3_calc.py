"""Tests for board/m3_calc.sv: the m2 calculator with its result held.

Needs your m2 calculator (all of m2 tasks 6-9) and your reg_en.
Predict before running: SW = 0x0304, hold BTNL for 2 cycles, release, then
change SW to 0x0000. What do the LEDs show at each step?
"""
import random
import sys

import cocotb

from tbhelpers import ROOT, as_int, mid_cycle, run_sim, setup_clocked

sys.path.insert(0, str(ROOT / "m2_combinational" / "tb"))
from test_calc import BUTTONS, model  # noqa: E402  (the m2 calculator's model)


def set_buttons(dut, held: set[str]):
    for name in BUTTONS:
        getattr(dut, name).value = int(name in held)


@cocotb.test()
async def holds_last_result(dut):
    dut.SW.value = 0
    set_buttons(dut, set())
    await setup_clocked(dut, clk="CLK100MHZ", rst="CPU_RESETN", active_low=True)
    assert as_int(dut.LED) == 0, f"after reset LED={as_int(dut.LED):#06x}, want 0"

    shown = 0
    for i in range(60):
        sw = random.getrandbits(16)
        dut.SW.value = sw
        held = {random.choice(BUTTONS)} if i % 3 else set(random.sample(BUTTONS, 2))
        set_buttons(dut, held)
        await mid_cycle(dut.CLK100MHZ, random.randint(1, 3))
        shown = model(sw, {n: int(n in held) for n in BUTTONS})
        got = as_int(dut.LED)
        assert got == shown, (f"SW={sw:#06x} holding {'+'.join(sorted(held))}: "
                              f"LED={got:#06x}, want {shown:#06x}")

        # let go and change the switches: the LEDs must not change
        set_buttons(dut, set())
        for _ in range(random.randint(1, 4)):
            dut.SW.value = random.getrandbits(16)
            await mid_cycle(dut.CLK100MHZ)
            got = as_int(dut.LED)
            assert got == shown, f"no button held: LED changed to {got:#06x}, want it held at {shown:#06x}"

    # reset clears the held value
    dut.CPU_RESETN.value = 0
    await mid_cycle(dut.CLK100MHZ)
    dut.CPU_RESETN.value = 1
    got = as_int(dut.LED)
    assert got == 0, f"after CPU_RESETN: LED={got:#06x}, want 0"


def test_m3_calc():
    m2 = "../m2_combinational/"
    run_sim(__file__, "m3_calc",
            [m2 + "rtl/mult.sv", m2 + "rtl/leading_one.sv", m2 + "rtl/num_ones.sv",
             m2 + "rtl/add_sub.sv", m2 + "board/m2_calc.sv",
             "rtl/reg_en.sv", "board/m3_calc.sv"])
