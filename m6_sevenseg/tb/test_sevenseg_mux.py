"""Tests for sevenseg_mux.sv, with REFRESH_DIV=4 (4 cycles per digit).

Decoding the display needs the 7-segment patterns you wrote in module 2's
tb/seg_table.py, so finish that first.

Predict the waveform before running: value = 0x76543210, nothing blanked.
Draw an_n and seg_n for 40 cycles.
"""
import sys
from collections import Counter
from pathlib import Path

import cocotb

from tbhelpers import ROOT, as_int, mid_cycle, run_sim, setup_clocked, todo

sys.path.insert(0, str(ROOT / "m2_combinational" / "tb"))
from seg_table import SEG_N  # noqa: E402  (your module-2 table)

DIV = 4


def decode_char(seg_n: int) -> str:
    """seg_n -> hex digit character, '?' if unknown, ' ' if blank."""
    if seg_n == 0x7F:
        return " "
    for k, v in SEG_N.items():
        if v == seg_n:
            return f"{k:X}"
    return "?"


async def scan(dut, cycles: int):
    """Sample the outputs every cycle for `cycles` cycles. Returns:
       per_digit: {digit index: Counter of (seg_n, dp_n) seen while lit}
       multi:     number of cycles with more than one anode active
       dark:      number of cycles with no anode active
    """
    per_digit = {i: Counter() for i in range(8)}
    multi = dark = 0
    for _ in range(cycles):
        an = as_int(dut.an_n)
        active = [i for i in range(8) if not (an >> i) & 1]
        if len(active) > 1:
            multi += 1
        elif not active:
            dark += 1
        else:
            per_digit[active[0]][(as_int(dut.seg_n), as_int(dut.dp_n))] += 1
        await mid_cycle(dut.clk)
    return per_digit, multi, dark


def shown(per_digit) -> str:
    """The 8 characters on the display, leftmost (digit 7) first."""
    out = ""
    for i in reversed(range(8)):
        if not per_digit[i]:
            out += "_"
        else:
            (seg, _dp), _ = per_digit[i].most_common(1)[0]
            out += decode_char(seg)
    return out


@cocotb.test()
async def smoke_all_anodes_used(dut):
    dut.value.value, dut.blank.value, dut.dp.value = 0x76543210, 0, 0
    await setup_clocked(dut)
    per_digit, multi, _ = await scan(dut, 3 * 8 * DIV)
    unused = [i for i in range(8) if not per_digit[i]]
    assert not unused and multi == 0, f"digits never lit: {unused}; cycles with >1 anode: {multi}"


@cocotb.test()
async def shows_value(dut):
    if len(SEG_N) != 16:
        todo("m2's decoder and SEG_N stop at 7: widen seven_seg_decoder's hex "
             "input to 4 bits and add 0x8-0xF to SEG_N in m2_combinational/tb/seg_table.py")
    dut.value.value, dut.blank.value, dut.dp.value = 0x76543210, 0, 0
    await setup_clocked(dut)
    per_digit, multi, dark = await scan(dut, 4 * 8 * DIV)
    todo(f"task 1: check the display (reads '{shown(per_digit)}', multi={multi}, dark={dark})")


def test_sevenseg_mux():
    run_sim(__file__, "sevenseg_mux",
            ["rtl/sevenseg_mux.sv",
             "../m2_combinational/rtl/seven_seg_decoder.sv",
             "../m3_sequential/rtl/strobe_gen.sv"],
            parameters={"REFRESH_DIV": DIV})
