"""cocotb test for majority.sv.

Predict the waveform: if you apply all 8 input combinations in counting order
(000, 001, ..., 111), how many separate pulses does y have, and where?
"""
import cocotb

from tbhelpers import as_int, run_sim, settle, todo


def model(a: int, b: int, c: int) -> int:
    """TODO(task 4): the reference model, in plain Python. Note that writing it
    differently from your RTL (e.g. by counting ones instead of a Boolean
    expression) makes the test more likely to catch a mistake. Why?"""
    todo("write model() in tb/test_majority.py")
    return 0


@cocotb.test()
async def smoke(dut):
    dut.a.value, dut.b.value, dut.c.value = 1, 1, 0
    await settle()
    assert as_int(dut.y) == 1, "two of three inputs are 1, so y should be 1"


@cocotb.test()
async def exhaustive(dut):
    # TODO(task 4): loop over all 8 combinations, drive a, b, c, settle(), and
    # compare dut.y against model(a, b, c).
    todo("write exhaustive()")


def test_majority():
    run_sim(__file__, "majority", ["rtl/majority.sv"])
