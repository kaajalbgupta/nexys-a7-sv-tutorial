"""Tests for prio_enc.sv.

Predict the waveform before running: count req from 0 to 15 and sketch idx
and valid.
"""
import cocotb

from tbhelpers import as_int, run_sim, settle, todo


@cocotb.test()
async def smoke(dut):
    dut.req.value = 0b0110
    await settle()
    assert as_int(dut.valid) == 1 and as_int(dut.idx) == 2, \
        f"req=0110: valid={as_int(dut.valid)} idx={as_int(dut.idx)}, want valid=1 idx=2"


@cocotb.test()
async def exhaustive(dut):
    # TODO(task 5): all 16 values of req:
    #   - req != 0: check idx and valid
    #   - req == 0: check valid, and that idx isn't X
    todo("task 5: test the priority encoder")


def test_prio_enc():
    run_sim(__file__, "prio_enc", ["rtl/prio_enc.sv"])
