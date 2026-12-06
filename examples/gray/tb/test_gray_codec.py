"""Toolchain smoke test (complete; not a tutorial task)."""
import cocotb
import pytest

from tbhelpers import as_int, run_sim, settle


@cocotb.test()
async def gray_roundtrip(dut):
    width = len(dut.bin_i)
    prev = None
    for b in range(2**width):
        dut.bin_i.value = b
        await settle()
        g = as_int(dut.gray_o)
        assert as_int(dut.roundtrip_o) == b, f"roundtrip of {b} failed"
        if prev is not None:
            assert bin(g ^ prev).count("1") == 1, f"{prev:b} -> {g:b} differs by >1 bit"
        prev = g


@pytest.mark.parametrize("width", [4, 8])
def test_gray_codec(width):
    run_sim(__file__, "gray_codec", ["rtl/gray_codec.sv"], parameters={"WIDTH": width})
