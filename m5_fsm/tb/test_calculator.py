"""Tests for calculator.sv against a Python model of the spec in its header.

Needs calc_pkg (task 5) and divider_nr (task 6).
Predict before running: from reset, press + with sw=3, then = with sw=4.
Draw clk, op_add, op_eq, accum and busy. Now the same with / and sw=12, 4.
"""
import random

import cocotb

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked

M32 = (1 << 32) - 1
PRESSES = ["op_add", "op_sub", "op_mult", "op_div", "op_eq"]
DIV_LIMIT = 4 * 32 + 12     # divider latency bound plus a few cycles of calculator overhead


class Model:
    def __init__(self):
        self.accum, self.pending = 0, None

    def apply(self, sw: int) -> int:
        p, a = self.pending, self.accum
        if p == "op_add":
            return (a + sw) & M32
        if p == "op_sub":
            return (a - sw) & M32
        if p == "op_mult":
            return (a * sw) & M32
        return a // sw

    def press(self, op: str, sw: int):
        if op == "op_eq":
            if self.pending:
                self.accum, self.pending = self.apply(sw), None
        else:
            self.accum = self.apply(sw) if self.pending else sw
            self.pending = op


async def press(dut, op: str, sw: int, divides: bool):
    dut.sw.value = sw
    getattr(dut, op).value = 1
    await mid_cycle(dut.clk)
    getattr(dut, op).value = 0
    if not divides:
        assert as_int(dut.busy) == 0, f"busy=1 after {op} with no division"
        return
    assert as_int(dut.busy) == 1, f"busy should be 1 the cycle after {op} applies a pending /"
    dut.sw.value = random.getrandbits(16)        # switches may change while busy
    for _ in range(DIV_LIMIT):
        await mid_cycle(dut.clk)
        if not as_int(dut.busy):
            return
    raise AssertionError(f"busy still 1 {DIV_LIMIT} cycles after the division started")


def clear_inputs(dut):
    dut.sw.value = 0
    for p in PRESSES:
        getattr(dut, p).value = 0


@cocotb.test()
async def smoke_add(dut):
    clear_inputs(dut)
    await setup_clocked(dut)
    await press(dut, "op_add", 3, False)
    await press(dut, "op_eq", 4, False)
    assert as_int(dut.accum) == 7, f"3 + 4 = -> accum={as_int(dut.accum)}"


@cocotb.test()
async def random_sequences(dut):
    clear_inputs(dut)
    await setup_clocked(dut)
    m = Model()
    history = []
    for _ in range(400):
        op = random.choice(PRESSES)
        sw = random.choice([0, 1, 2, 0xFFFF, random.getrandbits(16), random.getrandbits(4)])
        divides = m.pending == "op_div"   # every press applies a pending /
        if divides:
            sw = sw or 1                     # never divide by 0 here
        m.press(op, sw)
        history.append(f"| {len(history) + 1:>3}. {op:<7} sw={sw:#06x}  want accum={m.accum:#010x}")
        dut._log.info(history[-1])      # in sim.log even if the simulator stops
        await press(dut, op, sw, divides)
        got = as_int(dut.accum)
        history[-1] += f"  saw {got:#010x}" + ("" if got == m.accum else "  <--")
        assert got == m.accum, (f"after press {len(history)}, {op}({sw:#x}): accum={got:#010x}, "
                                f"want {m.accum:#010x}. Presses since reset (last 12):\n"
                                + "\n".join(history[-12:]))
        # idle cycles in between do nothing
        for _ in range(random.randint(0, 2)):
            await mid_cycle(dut.clk)
            assert as_int(dut.accum) == m.accum, "accum changed with no press"


@cocotb.test()
async def ignores_presses_while_busy(dut):
    clear_inputs(dut)
    await setup_clocked(dut)
    await press(dut, "op_add", 1000, False)       # accum = 1000, pending +
    await press(dut, "op_div", 0, False)          # accum = 1000, pending /
    dut.sw.value = 7
    dut.op_eq.value = 1
    await mid_cycle(dut.clk)                      # 1000 / 7 starts
    dut.op_eq.value = 0
    dut.op_add.value = 1                          # pressed while busy: ignored
    await mid_cycle(dut.clk)
    dut.op_add.value = 0
    for _ in range(DIV_LIMIT):
        if not as_int(dut.busy):
            break
        await mid_cycle(dut.clk)
    assert as_int(dut.accum) == 142, f"1000 / 7 = -> accum={as_int(dut.accum)}, want 142"
    await press(dut, "op_eq", 5, False)           # nothing pending: no change
    assert as_int(dut.accum) == 142, "= with nothing pending changed accum"


@cocotb.test()
async def divide_by_zero_ends(dut):
    clear_inputs(dut)
    await setup_clocked(dut)
    await press(dut, "op_div", 9, False)
    await press(dut, "op_eq", 0, True)            # any accum, but busy must end


def test_calculator():
    run_sim(__file__, "calculator",
            ["rtl/calc_pkg.sv", "rtl/divider_nr.sv", "rtl/calculator.sv"])
