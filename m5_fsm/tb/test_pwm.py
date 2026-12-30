"""Tests for pwm.sv (WIDTH=4, so the period is 16 cycles).

Predict the waveform before running: duty = 0, 1, 8, 15, each held for two
periods. Draw out.
"""
import cocotb
import pytest

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked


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
    """Each duty from 0 to the maximum: out is high for exactly duty cycles per period."""
    period = 2 ** len(dut.duty)
    dut.duty.value = 0
    await setup_clocked(dut)
    wrong = []
    for duty in range(period):
        dut.duty.value = duty
        await mid_cycle(dut.clk, period)    # let the new duty settle in
        # Three periods in a row, so a wrong period length shows up too.
        got = [await high_cycles(dut, period) for _ in range(3)]
        if got != [duty] * 3:
            wrong.append(f"| duty {duty:>2}: want {duty:>2} high in each period, saw {got}")
    assert not wrong, (
        f"{len(wrong)} of {period} duty values wrong (period = {period} cycles)\n"
        + "\n".join(wrong))


@pytest.mark.parametrize("width", [4])
def test_pwm(width):
    run_sim(__file__, "pwm", ["rtl/pwm.sv"], parameters={"WIDTH": width})
