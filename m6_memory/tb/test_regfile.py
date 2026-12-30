"""Tests for regfile.sv.

Predict the waveform before running: x5 holds 1. In one cycle, raddr1 = 5
and you write 2 to x5. Draw clk, we, wdata and rdata1 for that cycle and the
next.
"""
import cocotb

from tbhelpers import as_int, mid_cycle, run_sim, settle, setup_clocked, todo


async def start(dut):
    dut.we.value = dut.waddr.value = dut.wdata.value = 0
    dut.raddr1.value = dut.raddr2.value = 0
    await setup_clocked(dut, rst=None)
    await mid_cycle(dut.clk)


async def write(dut, reg: int, data: int) -> None:
    dut.we.value, dut.waddr.value, dut.wdata.value = 1, reg, data
    await mid_cycle(dut.clk)
    dut.we.value = 0


async def read(dut, reg1: int, reg2: int) -> tuple[int, int]:
    """Read two registers. No clock edge: the read ports are combinational."""
    dut.raddr1.value, dut.raddr2.value = reg1, reg2
    await settle()
    return as_int(dut.rdata1), as_int(dut.rdata2)


@cocotb.test()
async def smoke_two_registers(dut):
    await start(dut)
    await write(dut, 5, 0x1234_5678)
    await write(dut, 6, 0xDEAD_BEEF)
    got = await read(dut, 5, 6)
    assert got == (0x1234_5678, 0xDEAD_BEEF), f"x5, x6 = {got[0]:#010x}, {got[1]:#010x}"


@cocotb.test()
async def regfile_behaviour(dut):
    await start(dut)
    todo("task 3: agree the test cases for the register file first")


def test_regfile():
    run_sim(__file__, "regfile", ["rtl/regfile.sv"])
