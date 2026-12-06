"""Tests for prio_enc.sv.

Predict the waveform: count req from 0 to 15. Sketch idx and valid. How many
times does idx change? Which req values give idx = 3?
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
    # TODO(task 5): all 16 inputs. For req != 0 check idx and valid; for
    # req == 0 check only valid (idx is "don't care", but as_int() still fails
    # if it's X, and a latch could make it anything...).
    todo("write exhaustive()")


def test_prio_enc():
    run_sim(__file__, "prio_enc", ["rtl/prio_enc.sv"])
