"""cocotb test for sw_led.sv.

Predict the waveform before running: as sw changes, what does led do, and
when?
"""
import cocotb

from tbhelpers import as_int, run_sim, settle, todo


@cocotb.test()
async def smoke(dut):
    """Provided: one vector."""
    dut.sw.value = 0b1010_0101
    await settle()
    assert as_int(dut.led) == 0b1010_0101, f"led = {as_int(dut.led):08b}"


@cocotb.test()
async def thorough(dut):
    todo("task 1: test sw_led thoroughly")


def test_sw_led():
    run_sim(__file__, "sw_led", ["rtl/sw_led.sv"])
