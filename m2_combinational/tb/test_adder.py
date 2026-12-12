"""Tests for adder.sv at WIDTH 4, 8 and 16.

Predict the waveform before running: with WIDTH=4, a=0xF, b=0x1, what are
sum and cout for cin=0 and for cin=1?
"""
import itertools
import random

import cocotb
import pytest

from tbhelpers import as_int, run_sim, settle


@cocotb.test()
async def smoke(dut):
    dut.a.value, dut.b.value, dut.cin.value = 3, 4, 0
    await settle()
    assert as_int(dut.sum) == 7, f"3 + 4 = {as_int(dut.sum)}?"


@cocotb.test()
async def arithmetic(dut):
    w = len(dut.a)
    mask = (1 << w) - 1
    if w <= 4:
        vectors = list(itertools.product(range(1 << w), range(1 << w), (0, 1)))
    else:
        alt = int("10" * w, 2) & mask  # 0b1010...
        corners = [0, 1, mask, mask - 1, alt, alt >> 1, 1 << (w - 1)]
        # every pair of corners with both carry-ins: includes mask + 0 + 1 and
        # alt + ~alt + 1, where a carry ripples through every bit
        vectors = [(a, b, c) for a in corners for b in corners for c in (0, 1)]
        vectors += [(random.getrandbits(w), random.getrandbits(w), random.getrandbits(1))
                    for _ in range(500)]
    for a, b, cin in vectors:
        dut.a.value, dut.b.value, dut.cin.value = a, b, cin
        await settle()
        total = a + b + cin
        want_sum, want_cout = total & mask, total >> w
        got_sum, got_cout = as_int(dut.sum), as_int(dut.cout)
        assert (got_sum, got_cout) == (want_sum, want_cout), \
            (f"{a:#x} + {b:#x} + {cin}: sum={got_sum:#x} cout={got_cout}, "
             f"want sum={want_sum:#x} cout={want_cout}")


@pytest.mark.parametrize("width", [4, 8, 16])
def test_adder(width):
    run_sim(__file__, "adder", ["rtl/full_adder.sv", "rtl/adder.sv"], parameters={"WIDTH": width})
