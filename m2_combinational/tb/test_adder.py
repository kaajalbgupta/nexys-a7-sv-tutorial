"""Tests for adder.sv at WIDTH 4, 8 and 16.

Predict the waveform before running: with WIDTH=4, a=0xF, b=0x1, what are
sum and cout for cin=0 and for cin=1?
"""
import cocotb
import pytest

from tbhelpers import as_int, run_sim, settle, todo


@cocotb.test()
async def smoke(dut):
    dut.a.value, dut.b.value, dut.cin.value = 3, 4, 0
    await settle()
    assert as_int(dut.sum) == 7, f"3 + 4 = {as_int(dut.sum)}?"


@cocotb.test()
async def arithmetic(dut):
    # TODO(task 3):
    #   - at WIDTH 4, test every combination of a, b and cin
    #   - at the larger widths, test random vectors plus hand-picked ones
    #   - check both sum and cout every time
    todo(f"task 3: test the adder (WIDTH={len(dut.a)})")


@pytest.mark.parametrize("width", [4, 8, 16])
def test_adder(width):
    run_sim(__file__, "adder", ["rtl/adder.sv"], parameters={"WIDTH": width})
