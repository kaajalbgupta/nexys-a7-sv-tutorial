"""Tests for mux2.sv and mux4.sv, at two widths each.

Predict the waveform: hold d0..d3 at four distinct constants and step sel
through 0, 1, 2, 3, 0. Draw y. Now: what does y do at the instant sel changes?
Does the simulator show any glitch? (Would real hardware?)
"""
import random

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
async def random_selects(dut):
    # TODO(task 2): ~100 iterations: random data on every d input
    # (random.getrandbits(len(dut.y))), random sel, check y.
    # The same test runs for mux2 and mux4: use hasattr(dut, "d2") to tell
    # them apart, or collect the inputs in a list [dut.d0, dut.d1, ...].
    todo("write random_selects()")
    random.seed(1)


@pytest.mark.parametrize("top", ["mux2", "mux4"])
@pytest.mark.parametrize("width", [1, 8])
def test_mux(top, width):
    run_sim(__file__, top, [f"rtl/{top}.sv"], parameters={"WIDTH": width})
