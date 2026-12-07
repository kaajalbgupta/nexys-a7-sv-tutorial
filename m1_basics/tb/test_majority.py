"""cocotb test for majority.sv.

Predict the waveform before running: apply all 8 input combinations in
counting order. Where is y high?
"""
import cocotb

from tbhelpers import as_int, run_sim, settle, todo


@cocotb.test()
async def smoke(dut):
    dut.a.value, dut.b.value, dut.c.value = 1, 1, 0
    await settle()
    assert as_int(dut.y) == 1, "two of three inputs are 1, so y should be 1"


@cocotb.test()
async def exhaustive(dut):
    # TODO(task 4):
    #   - write model(a, b, c) in Python
    #   - for all 8 input combinations, compare dut.y with the model
    todo("task 4: check all input combinations against a reference model")


def test_majority():
    run_sim(__file__, "majority", ["rtl/majority.sv"])
