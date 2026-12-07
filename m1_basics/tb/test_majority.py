"""cocotb test for majority.sv.

Predict the waveform before running: apply all 8 input combinations in
counting order. Where is y high?
"""
import cocotb
import itertools
from tbhelpers import as_int, run_sim, settle, todo


@cocotb.test()
async def smoke(dut):
    dut.a.value, dut.b.value, dut.c.value = 1, 1, 0
    await settle()
    assert as_int(dut.y) == 1, "two of three inputs are 1, so y should be 1"


@cocotb.test()
async def exhaustive(dut):
      for a, b, c in itertools.product([0,1], repeat=3):
        dut.a.value = a
        dut.b.value = b
        dut.c.value = c
        await settle()
        assert as_int(dut.y) == (a + b + c >= 2)


def test_majority():
    run_sim(__file__, "majority", ["rtl/majority.sv"])
