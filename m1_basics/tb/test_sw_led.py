"""cocotb test for sw_led.sv.

Predict the waveform: you'll drive sw with a few values. What should led look
like at every instant? Is there any delay between sw changing and led changing?
"""
import random

import cocotb

from tbhelpers import as_int, run_sim, settle, todo


@cocotb.test()
async def smoke(dut):
    """Provided: one vector."""
    dut.sw.value = 0b1010_0101
    await settle()
    assert as_int(dut.led) == 0b1010_0101, f"led = {as_int(dut.led):08b}"


@cocotb.test()
async def walking_one_and_random(dut):
    # TODO(task 1): drive a "walking one" (only bit i set, for i in 0..7) and
    # then ~20 random values (random.getrandbits(8)); check led after each.
    # Why test a walking one specifically? What wiring bug would it catch that
    # a single all-ones vector would not?
    todo("write walking_one_and_random()")
    random.seed(0)


def test_sw_led():
    run_sim(__file__, "sw_led", ["rtl/sw_led.sv"])
