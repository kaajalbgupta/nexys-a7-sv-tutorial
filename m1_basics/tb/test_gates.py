"""cocotb tests for gates.sv and gates_comb.sv (same ports, same behaviour).

Predict the waveform before running: sketch y_xor and y_nand while (a, b)
steps through 00, 01, 10, 11. Then `make waves M=m1 T=gates` and compare.
"""
import cocotb
import pytest
import itertools
from tbhelpers import as_int, run_sim, settle, todo


@cocotb.test()
async def smoke_and(dut):
    """Provided: one check so the test fails until the RTL works."""
    dut.a.value = 1
    dut.b.value = 1
    await settle()
    assert as_int(dut.y_and) == 1, f"1 AND 1 should be 1, got {as_int(dut.y_and)}"


@cocotb.test()
async def truth_table(dut):
    for a, b in itertools.product([0,1], repeat=2):
        dut.a.value = a
        dut.b.value = b
        await settle()
        assert as_int(dut.y_and) == a & b
        assert as_int(dut.y_or) == a | b
        assert as_int(dut.y_xor) == a ^ b
        assert as_int(dut.y_nand) == ~(a & b) & 1
        assert as_int(dut.y_nor) == ~(a | b) & 1
        assert as_int(dut.y_not_a) == ~a & 1


@pytest.mark.parametrize("top", ["gates", "gates_comb"])
def test_gates(top):
    run_sim(__file__, top, [f"rtl/{top}.sv"])
