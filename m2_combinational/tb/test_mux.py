"""Tests for mux2.sv and mux4.sv, each at WIDTH 1 and 8.

Predict the waveform before running: hold the data inputs at distinct
constants and step sel through every value. Draw y.
"""
import random

import cocotb
import pytest

from tbhelpers import as_int, run_sim, settle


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
    width = len(dut.y)
    ins = [getattr(dut, f"d{i}") for i in range(4) if hasattr(dut, f"d{i}")]
    for _ in range(100):
        data = [random.getrandbits(width) for _ in ins]
        sel = random.randrange(len(ins))
        for sig, v in zip(ins, data):
            sig.value = v
        dut.sel.value = sel
        await settle()
        got = as_int(dut.y)
        assert got == data[sel], \
            f"sel={sel} d={[hex(v) for v in data]}: y = {got:#x}, want {data[sel]:#x}"


@pytest.mark.parametrize("top", ["mux2", "mux4"])
@pytest.mark.parametrize("width", [1, 8])
def test_mux(top, width):
    run_sim(__file__, top, [f"rtl/{top}.sv"], parameters={"WIDTH": width})
