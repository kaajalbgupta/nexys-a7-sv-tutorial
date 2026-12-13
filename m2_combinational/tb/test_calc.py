"""Tests for board/m2_calc.sv, the five-function calculator.

Needs every unit working: mult, leading_one, num_ones and add_sub.
Predict before running: with SW = 0x0102, what do the LEDs show for each
button? What if you hold BTNU and BTNL together?
"""
import itertools
import random

import cocotb

from tbhelpers import as_int, run_sim, settle

BUTTONS = ["BTNC", "BTNU", "BTND", "BTNL", "BTNR"]   # priority order


def to_signed(x: int, n: int) -> int:
    return x - (1 << n) if x & (1 << (n - 1)) else x


def model(sw: int, pressed: dict[str, int]) -> int:
    a, b = sw >> 8, sw & 0xFF
    results = {
        "BTNC": a * b,
        "BTNU": sw.bit_length(),
        "BTND": bin(sw).count("1"),
        "BTNL": (to_signed(a, 8) + to_signed(b, 8)) & 0xFFFF,
        "BTNR": (to_signed(a, 8) - to_signed(b, 8)) & 0xFFFF,
    }
    for name in BUTTONS:
        if pressed[name]:
            return results[name]
    return 0


@cocotb.test()
async def buttons(dut):
    sws = [0x0000, 0xFFFF, 0x0102, 0x8001, 0x7F01, 0x0080] + [random.getrandbits(16) for _ in range(40)]
    for sw in sws:
        # every combination of the five buttons, including none
        for combo in itertools.product((0, 1), repeat=5):
            pressed = dict(zip(BUTTONS, combo))
            dut.SW.value = sw
            for name, v in pressed.items():
                getattr(dut, name).value = v
            await settle()
            got, want = as_int(dut.LED), model(sw, pressed)
            held = "+".join(n for n in BUTTONS if pressed[n]) or "none"
            assert got == want, f"SW={sw:#06x}, holding {held}: LED={got:#06x}, want {want:#06x}"


def test_calc():
    run_sim(__file__, "m2_calc",
            ["rtl/mult.sv", "rtl/leading_one.sv", "rtl/num_ones.sv",
             "rtl/add_sub.sv", "board/m2_calc.sv"])
