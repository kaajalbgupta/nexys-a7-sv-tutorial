"""Tests for board/m6_calc.sv: the module 5 calculator on the display.

Needs your m5 calculator, your m6 display driver, your m4 button pipeline,
and a 16-entry SEG_N (m2). Runs with REFRESH_DIV=4 and STABLE_CYCLES=4.
Predict before running: after "12 * 3 =", which digits are lit, and what
does each show?
"""
import random
import sys
from collections import Counter

import cocotb

from tbhelpers import ROOT, as_int, mid_cycle, run_sim, setup_clocked, todo

sys.path.insert(0, str(ROOT / "m5_fsm" / "tb"))
from test_calculator import Model  # noqa: E402  (the m5 calculator's model)
from test_sevenseg_mux import DIV, SEG_N, shown  # noqa: E402

STABLE = 4
BUTTON = {"op_add": "BTNL", "op_sub": "BTNR", "op_mult": "BTNU", "op_div": "BTND", "op_eq": "BTNC"}


def expected_text(value: int) -> str:
    """8 characters, leftmost digit first; '_' for a blank digit."""
    digits = f"{value:08X}"
    stripped = digits.lstrip("0") or "0"
    return "_" * (8 - len(stripped)) + stripped


async def scan(dut, cycles: int):
    """Like test_sevenseg_mux.scan, but on the board pins (AN, CA..CG, DP)."""
    per_digit = {i: Counter() for i in range(8)}
    multi = 0
    for _ in range(cycles):
        an = as_int(dut.AN)
        active = [i for i in range(8) if not (an >> i) & 1]
        if len(active) > 1:
            multi += 1
        elif active:
            seg = sum(as_int(getattr(dut, f"C{c}")) << i for i, c in enumerate("ABCDEFG"))
            per_digit[active[0]][(seg, as_int(dut.DP))] += 1
        await mid_cycle(dut.CLK100MHZ)
    return per_digit, multi, 0


async def press(dut, button: str):
    getattr(dut, button).value = 1
    await mid_cycle(dut.CLK100MHZ, STABLE + 6)
    getattr(dut, button).value = 0
    await mid_cycle(dut.CLK100MHZ, STABLE + 6)


@cocotb.test()
async def shows_results(dut):
    if len(SEG_N) != 16:
        todo("needs SEG_N for 0x0-0xF: widen m2's seven_seg_decoder to 4 bits and "
             "add 0x8-0xF to m2_combinational/tb/seg_table.py")
    dut.SW.value = 0
    for b in BUTTON.values():
        getattr(dut, b).value = 0
    await setup_clocked(dut, clk="CLK100MHZ", rst="CPU_RESETN", active_low=True,
                        reset_cycles=STABLE + 4)

    per_digit, _, _ = await scan(dut, 3 * 8 * DIV)
    assert shown(per_digit) == expected_text(0), f"after reset the display reads '{shown(per_digit)}'"

    m = Model()
    # (button, switches when it's pressed): "12 * 3 =" is * with 12, then = with 3
    steps = [("op_mult", 12), ("op_eq", 3)]                  # 36 = 0x24: two digits
    steps += [("op_mult", 0xFFFF), ("op_eq", 0xFFFF)]        # 0xFFFE0001: all eight
    steps += [("op_div", 1000), ("op_eq", 7)]                # 142 = 0x8E, via the divider
    steps += [("op_sub", 5), ("op_eq", 5)]                   # 0: only digit 0 lit
    steps += [(random.choice(list(BUTTON)), random.randint(1, 0xFFFF)) for _ in range(15)]
    history = []
    for op, sw in steps:
        dut.SW.value = sw
        m.press(op, sw)
        history.append(f"{op}({sw:#x})")
        await press(dut, BUTTON[op])
        await mid_cycle(dut.CLK100MHZ, 4 * 32 + 20)      # room for a division
        per_digit, multi, _ = await scan(dut, 3 * 8 * DIV)
        want = expected_text(m.accum)
        got = shown(per_digit)
        assert got == want and multi == 0, \
            (f"after {' '.join(history[-3:])}: display reads '{got}', want '{want}'"
             f" (result {m.accum:#010x}; '_' = blank)")


def test_m6_calc():
    m4, m5, m2, m3 = "../m4_inputs/rtl/", "../m5_fsm/rtl/", "../m2_combinational/rtl/", "../m3_sequential/rtl/"
    run_sim(__file__, "m6_calc",
            [m5 + "calc_pkg.sv", m5 + "divider_nr.sv", m5 + "calculator.sv",
             m4 + "sync2.sv", m4 + "debounce.sv", m4 + "rise_detect.sv", m4 + "button_pipeline.sv",
             m2 + "seven_seg_decoder.sv", m3 + "strobe_gen.sv", "rtl/sevenseg_mux.sv",
             "board/m6_calc.sv"],
            parameters={"REFRESH_DIV": DIV, "STABLE_CYCLES": STABLE})
