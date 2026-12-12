"""Tests for prio_enc.sv.

Predict the waveform before running: count req from 0 to 15 and sketch idx
and valid.
"""
import cocotb

from tbhelpers import as_int, run_sim, settle


@cocotb.test()
async def smoke(dut):
    dut.req.value = 0b0110
    await settle()
    assert as_int(dut.valid) == 1 and as_int(dut.idx) == 2, \
        f"req=0110: valid={as_int(dut.valid)} idx={as_int(dut.idx)}, want valid=1 idx=2"


@cocotb.test()
async def exhaustive(dut):
    for req in range(16):
        dut.req.value = req
        await settle()
        valid = as_int(dut.valid)
        idx = as_int(dut.idx)  # as_int fails on X/Z, which covers req == 0
        if req == 0:
            assert valid == 0, f"req=0000: valid={valid}, want 0"
        else:
            want = req.bit_length() - 1
            assert valid == 1 and idx == want, \
                f"req={req:04b}: valid={valid} idx={idx}, want valid=1 idx={want}"


def test_prio_enc():
    run_sim(__file__, "prio_enc", ["rtl/prio_enc.sv"])
