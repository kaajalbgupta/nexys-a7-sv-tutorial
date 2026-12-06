"""Tests for pwm.sv (WIDTH=4, so the period is 16 cycles).

Predict the waveform: duty = 0, 1, 8, 15, each held for two periods. Draw out.
"""
import cocotb
import pytest

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked, todo


async def high_cycles(dut, cycles: int) -> int:
    n = 0
    for _ in range(cycles):
        n += as_int(dut.out)
        await mid_cycle(dut.clk)
    return n


@cocotb.test()
async def smoke_half(dut):
    period = 2 ** len(dut.duty)
    dut.duty.value = period // 2
    await setup_clocked(dut)
    await mid_cycle(dut.clk, period)   # let it run one full period first
    n = await high_cycles(dut, 4 * period)
    assert n == 2 * period, f"duty 50%: out high {n} of {4*period} cycles"


@cocotb.test()
async def every_duty(dut):
    period = 2 ** len(dut.duty)
    dut.duty.value = 0
    await setup_clocked(dut)
    # TODO(task 3): for every duty value 0..period-1, set duty, skip one period
    # (why?), then measure high_cycles over exactly one period and assert it
    # equals duty.
    todo(f"write every_duty() (period {period})")


@pytest.mark.parametrize("width", [4])
def test_pwm(width):
    run_sim(__file__, "pwm", ["rtl/pwm.sv"], parameters={"WIDTH": width})
