"""Tests for seven_seg_decoder.sv.

Predict the waveform: step hex from 0 to 7. Which segment is lit for the most
digits? Which for the fewest? (Use the drawing in the RTL file.)
"""
import cocotb

from tbhelpers import as_int, run_sim, settle, todo
from sevenseg import side_by_side
from seg_table import SEG_N


DIGITS = 8  # hex is 3 bits: 0-7


@cocotb.test()
async def smoke(dut):
    """The input is 3 bits, and every value drives seg_n to a real 0/1 pattern."""
    assert len(dut.hex) == 3, f"hex should be 3 bits wide, is {len(dut.hex)}"
    for h in range(DIGITS):
        dut.hex.value = h
        await settle()
        as_int(dut.seg_n)  # fails if any bit is X or Z


@cocotb.test()
async def all_digits(dut):
    missing = [h for h in range(DIGITS) if h not in SEG_N]
    if missing:
        todo(f"fill in SEG_N in tb/seg_table.py (missing {missing})")
    for h in range(DIGITS):
        dut.hex.value = h
        await settle()
        got = as_int(dut.seg_n)
        assert got == SEG_N[h], f"digit {h:X}\n" + side_by_side(got, SEG_N[h], labels=["got", "want"])


def test_seven_seg():
    run_sim(__file__, "seven_seg_decoder", ["rtl/seven_seg_decoder.sv"])
