"""Tests for bit_tricks.sv.

Predict the waveform before running: for a = 0x00, 0x7F, 0x80, 0xFF, write
down zext and sext in hex.
"""
import cocotb

from tbhelpers import as_int, run_sim, settle, todo


@cocotb.test()
async def smoke(dut):
    dut.a.value = 0x80
    await settle()
    assert as_int(dut.zext) == 0x0080, f"zext(0x80) = {as_int(dut.zext):#06x}"


def reverse_bits(a):
    result = 0
    for i in range(8):
        left_shift_by = 7 - i
        result += ((a >> i) & 1) << left_shift_by
    return result

def parity(a):
    result = 0
    for _ in range(8):
        result = result ^ (a & 1)
        a = a >> 1
    return result

def to_signed(x, n):
    """Interpret an n-bit unsigned value as two's complement."""
    return x - (1 << n) if x & (1 << (n - 1)) else x

@cocotb.test()
async def all_outputs(dut):
   for a in range(0, 2**8):
       dut.a.value = a
       await settle()
       assert as_int(dut.zext) == a
       assert dut.sext.value.to_signed() == to_signed(a, 8)
       assert as_int(dut.nib_swap) == (a >> 4) | ((a << 4) & 0xFF)
       assert as_int(dut.reversed) == reverse_bits(a)
       assert as_int(dut.doubled) == (a << 8) | a
       assert as_int(dut.parity) == parity(a)

def test_bit_tricks():
    run_sim(__file__, "bit_tricks", ["rtl/bit_tricks.sv"])
