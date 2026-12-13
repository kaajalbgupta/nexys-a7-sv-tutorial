"""Tests for shift3.sv: nonblocking vs blocking assignments.

Predict the waveform before running: drive d=1 for exactly one cycle, then 0.
Draw every stage of both shift registers for six cycles, then compare with
`make waves M=m3 T=shift3` (expand the shift3 scope for internal signals).
"""
import random

import cocotb

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked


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
async def nonblocking_random_stream(dut):
    """q_nb must replay any bit pattern on d, exactly three edges late."""
    rng = random.Random(3)
    dut.d.value = 0
    await setup_clocked(dut, rst=None)
    await mid_cycle(dut.clk, 4)                    # flush: all stages hold 0
    driven = [0, 0]                                # d before the flush ended
    for t in range(64):
        bit = rng.getrandbits(1)
        dut.d.value = bit
        driven.append(bit)
        await mid_cycle(dut.clk)                   # edge t+1
        expected = driven[-3]                      # d from two drives earlier
        got = as_int(dut.q_nb)
        assert got == expected, (
            f"after edge {t + 1}: q_nb={got}, expected {expected} "
            f"(d history, newest last: {driven[-6:]})")


@cocotb.test()
async def blocking_behaviour(dut):
    dut.d.value = 0
    await setup_clocked(dut, rst=None)
    await mid_cycle(dut.clk, 4)
    _, blk = await pulse_and_record(dut)
    # With `=`, each line reads the value the line above just wrote, so d
    # passes through one, two and q_blk within a single edge: one flip-flop.
    assert blk == [1, 0, 0, 0, 0, 0], f"q_blk over time: {blk}"


def test_shift3():
    run_sim(__file__, "shift3", ["rtl/shift3.sv"])
