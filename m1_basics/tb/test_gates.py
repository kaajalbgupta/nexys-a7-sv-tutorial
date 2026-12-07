"""cocotb tests for gates.sv and gates_comb.sv (same ports, same behaviour).

Predict the waveform before running: sketch y_xor and y_nand while (a, b)
steps through 00, 01, 10, 11. Then `make waves M=m1 T=gates` and compare.
"""
import cocotb
import pytest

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
    # TODO(task 2):
    #   - write the expected value of each of the six outputs as a function of a and b
    #   - for all four (a, b) combinations, drive the inputs, settle(), and assert
    #     every output, with a, b and the output name in the message
    todo("task 2: check every output for every input combination")


@pytest.mark.parametrize("top", ["gates", "gates_comb"])
def test_gates(top):
    run_sim(__file__, top, [f"rtl/{top}.sv"])
