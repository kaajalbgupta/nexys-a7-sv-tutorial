"""cocotb tests for gates.sv and gates_comb.sv (same ports, same behaviour).

Compare this with tb/tb_gates.sv: the stimulus loop and the expected values
are ordinary Python, and a failed `assert` stops the test with a message.

Predict the waveform before running: the truth_table test applies (a, b) =
00, 01, 10, 11 about 1 ns apart. Sketch y_xor and y_nand over time on paper,
then run `make waves M=m1 T=gates` and compare. Did anything surprise you?
"""
import itertools

import cocotb
import pytest

from tbhelpers import as_int, run_sim, settle, todo

OUTPUTS = ["y_and", "y_or", "y_xor", "y_nand", "y_nor", "y_not_a"]


def expected(a: int, b: int) -> dict[str, int]:
    """Return {output name: expected value} for inputs a, b (each 0 or 1).

    TODO(task 2): fill in all six. Careful: in Python ~1 == -2, so to invert a
    single bit use `1 - x` or `x ^ 1`.
    """
    todo("write expected() in tb/test_gates.py")
    return {}


@cocotb.test()
async def smoke_and(dut):
    """Provided: one check so the test fails meaningfully until the RTL works."""
    dut.a.value = 1
    dut.b.value = 1
    await settle()
    assert as_int(dut.y_and) == 1, f"1 AND 1 should be 1, got {as_int(dut.y_and)}"


@cocotb.test()
async def truth_table(dut):
    for a, b in itertools.product([0, 1], repeat=2):
        dut.a.value = a
        dut.b.value = b
        await settle()
        exp = expected(a, b)
        # TODO(task 2): for every name in OUTPUTS, read getattr(dut, name) with
        # as_int() and assert it equals exp[name]. Put a, b, the name, and both
        # values in the assertion message: you'll thank yourself later.
        todo("check every output in truth_table()")
        del exp


@pytest.mark.parametrize("top", ["gates", "gates_comb"])
def test_gates(top):
    run_sim(__file__, top, [f"rtl/{top}.sv"])
