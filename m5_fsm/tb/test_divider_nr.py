"""Tests for divider_nr.sv at BITS 8 and 16.

Predict the waveform before running: with BITS=8, dividend=7, divisor=2,
how many cycles from start to done? What are quotient and remainder?
"""
import random

import cocotb
import pytest

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked


async def divide(dut, a: int, b: int) -> tuple[int, int, int]:
    """Start one division and wait for done. Returns (quotient, remainder, cycles)."""
    bits = len(dut.dividend)
    dut.dividend.value, dut.divisor.value = a, b
    dut.start.value = 1
    await mid_cycle(dut.clk)
    dut.start.value = 0
    limit = 4 * bits + 4
    for cycles in range(1, limit + 1):
        if as_int(dut.done):
            q, r = as_int(dut.quotient), as_int(dut.remainder)
            await mid_cycle(dut.clk)
            assert as_int(dut.done) == 0, f"{a} / {b}: done stayed high for more than one cycle"
            # the result is held after done
            for _ in range(2):
                assert (as_int(dut.quotient), as_int(dut.remainder)) == (q, r), \
                    f"{a} / {b}: quotient/remainder changed after done"
                await mid_cycle(dut.clk)
            return q, r, cycles
        await mid_cycle(dut.clk)
    raise AssertionError(f"{a} / {b}: no done within {limit} cycles of start")


@cocotb.test()
async def divides(dut):
    bits = len(dut.dividend)
    mask = (1 << bits) - 1
    dut.start.value = 0
    dut.dividend.value = dut.divisor.value = 0
    await setup_clocked(dut)
    corners = [0, 1, 2, 3, mask - 1, mask, 1 << (bits - 1), (1 << (bits - 1)) - 1]
    pairs = [(a, b) for a in corners for b in corners if b]
    pairs += [(random.getrandbits(bits), random.randint(1, mask)) for _ in range(300)]
    pairs += [(random.getrandbits(bits), random.randint(1, 15)) for _ in range(100)]
    for a, b in pairs:
        q, r, _ = await divide(dut, a, b)
        assert (q, r) == (a // b, a % b), \
            f"{a} / {b}: quotient={q} remainder={r}, want {a // b} and {a % b}"


@cocotb.test()
async def divide_by_zero_finishes(dut):
    dut.start.value = 0
    dut.dividend.value = dut.divisor.value = 0
    await setup_clocked(dut)
    await divide(dut, 123, 0)            # any result, but done must come
    q, r, _ = await divide(dut, 100, 7)  # and the divider still works afterwards
    assert (q, r) == (14, 2), f"after a divide by 0, 100 / 7 gave {q} r {r}"


@pytest.mark.parametrize("bits", [8, 16])
def test_divider_nr(bits):
    run_sim(__file__, "divider_nr", ["rtl/divider_nr.sv"], parameters={"BITS": bits})
