"""Tests for calc_pkg::apply_op, through tb/apply_op_wrap.sv.

Predict before running: apply_op(OP_SUB, 0, 1)? apply_op(OP_MULT,
32'h0001_0000, 16'h0001_0000 >> 4)? apply_op(OP_DIV, 7, 2)?
"""
import itertools
import random

import cocotb

from tbhelpers import as_int, run_sim, settle

OPS = {"OP_NONE": 0, "OP_ADD": 1, "OP_SUB": 2, "OP_MULT": 3, "OP_DIV": 4}
M32 = (1 << 32) - 1


def model(op: str, acc: int, sw: int) -> int:
    if op == "OP_ADD":
        return (acc + sw) & M32
    if op == "OP_SUB":
        return (acc - sw) & M32
    if op == "OP_MULT":
        return (acc * sw) & M32
    return acc


@cocotb.test()
async def every_op(dut):
    accs = [0, 1, 0xFFFF, 0x10000, M32, 0x8000_0000]
    sws = [0, 1, 0x7FFF, 0xFFFF]
    pairs = list(itertools.product(accs, sws))
    pairs += [(random.getrandbits(32), random.getrandbits(16)) for _ in range(300)]
    for op, code in OPS.items():
        for acc, sw in pairs:
            dut.op.value, dut.acc.value, dut.sw.value = code, acc, sw
            await settle()
            got, want = as_int(dut.y), model(op, acc, sw)
            assert got == want, f"apply_op({op}, {acc:#010x}, {sw:#06x}) = {got:#010x}, want {want:#010x}"


def test_calc_pkg():
    run_sim(__file__, "apply_op_wrap", ["rtl/calc_pkg.sv", "tb/apply_op_wrap.sv"])
