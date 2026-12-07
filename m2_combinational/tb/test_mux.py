"""Tests for mux2.sv and mux4.sv, each at WIDTH 1 and 8.

Predict the waveform before running: hold the data inputs at distinct
constants and step sel through every value. Draw y.
"""
import cocotb
import pytest

from tbhelpers import as_int, run_sim, settle, todo


@cocotb.test()
async def smoke(dut):
    width = len(dut.y)
    dut.d0.value = 0
    dut.d1.value = (1 << width) - 1
    if hasattr(dut, "d2"):
        dut.d2.value = 0
        dut.d3.value = 0
    dut.sel.value = 1
    await settle()
    assert as_int(dut.y) == (1 << width) - 1, f"sel=1 should select d1; y = {as_int(dut.y):#x}"


@cocotb.test()
async def selects(dut):
    # TODO(task 2): about 100 iterations of random data on every d input and
    # random sel, checking y each time. The same test runs on mux2 and mux4.
    todo("task 2: test the mux (this test runs for both mux2 and mux4)")


@pytest.mark.parametrize("top", ["mux2", "mux4"])
@pytest.mark.parametrize("width", [1, 8])
def test_mux(top, width):
    run_sim(__file__, top, [f"rtl/{top}.sv"], parameters={"WIDTH": width})
