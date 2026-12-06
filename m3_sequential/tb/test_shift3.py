"""Tests for shift3.sv: nonblocking vs blocking assignments.

Predict the waveform BEFORE running: drive d=1 for exactly one cycle, then 0.
Draw d, s1, s2, s3 (q_nb), and b1, b2, b3 (q_blk) for six cycles. Then
`make waves M=m3 T=shift3` and add the internal signals (expand the shift3
scope in Surfer). Where does q_blk differ from your drawing, and why?
"""
import cocotb

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked, todo


async def pulse_and_record(dut, cycles: int = 6) -> tuple[list[int], list[int]]:
    """Drive a one-cycle pulse on d; return (q_nb, q_blk) sampled each cycle."""
    nb, blk = [], []
    dut.d.value = 1
    await mid_cycle(dut.clk)
    dut.d.value = 0
    for _ in range(cycles):
        nb.append(as_int(dut.q_nb))
        blk.append(as_int(dut.q_blk))
        await mid_cycle(dut.clk)
    return nb, blk


@cocotb.test()
async def nonblocking_delays_three(dut):
    dut.d.value = 0
    await setup_clocked(dut, rst=None)   # shift3 has no reset
    await mid_cycle(dut.clk, 4)          # flush unknown initial contents
    nb, _ = await pulse_and_record(dut)
    # nb[i] is q_nb sampled at mid-cycle, i+1 rising edges after d=1 was driven.
    assert nb == [0, 0, 1, 0, 0, 0], f"q_nb over time: {nb}"


@cocotb.test()
async def blocking_behaviour(dut):
    dut.d.value = 0
    await setup_clocked(dut, rst=None)
    await mid_cycle(dut.clk, 4)
    _, blk = await pulse_and_record(dut)
    # TODO(task 2): write down what you *observed* for q_blk as an assertion,
    # e.g. assert blk == [...]. A test that documents surprising behaviour is
    # still a useful test. Then explain the result in one sentence in a comment.
    todo(f"assert what q_blk actually does (it was {blk})")


def test_shift3():
    run_sim(__file__, "shift3", ["rtl/shift3.sv"])
