"""Tests for seven_seg_decoder.sv.

Predict the waveform: step hex from 0 to F. Which segment is lit for the most
digits? Which for the fewest? (Use the drawing in the RTL file.)
"""
import cocotb

from tbhelpers import as_int, run_sim, settle, todo
from sevenseg import side_by_side
from seg_table import SEG_N


@cocotb.test()
async def smoke_eight(dut):
    """8 lights every segment, so the active-low pattern is all zeros."""
    dut.hex.value = 8
    await settle()
    got = as_int(dut.seg_n)
    assert got == 0, "8 should light all segments:\n" + side_by_side(got, 0, labels=["got", "want"])


@cocotb.test()
async def all_digits(dut):
    if len(SEG_N) != 16:
        todo(f"fill in SEG_N in tb/seg_table.py (has {len(SEG_N)} of 16 entries)")
    for h in range(16):
        dut.hex.value = h
        await settle()
        got = as_int(dut.seg_n)
        assert got == SEG_N[h], f"digit {h:X}\n" + side_by_side(got, SEG_N[h], labels=["got", "want"])


def test_seven_seg():
    run_sim(__file__, "seven_seg_decoder", ["rtl/seven_seg_decoder.sv"])
