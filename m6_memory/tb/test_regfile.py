"""Tests for regfile.sv.

Predict the waveform before running: x5 holds 1. In one cycle, raddr1 = 5
and you write 2 to x5. Draw clk, we, wdata and rdata1 for that cycle and the
next.
"""
import cocotb

from tbhelpers import as_int, mid_cycle, run_sim, settle, setup_clocked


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
async def every_register_on_both_ports(dut):
    """Write x1 to x31, then read them all back, a different one on each port."""
    await start(dut)
    want = {reg: (reg * 0x9E37_79B1) & 0xFFFF_FFFF for reg in range(1, 32)}
    for reg, data in want.items():
        await write(dut, reg, data)
    for reg1 in want:
        reg2 = reg1 % 31 + 1
        got1, got2 = await read(dut, reg1, reg2)
        assert got1 == want[reg1], f"port 1: x{reg1} = {got1:#010x}, want {want[reg1]:#010x}"
        assert got2 == want[reg2], f"port 2: x{reg2} = {got2:#010x}, want {want[reg2]:#010x}"


@cocotb.test()
async def no_write_when_we_is_low(dut):
    await start(dut)
    await write(dut, 7, 0x1111_1111)
    dut.we.value, dut.waddr.value, dut.wdata.value = 0, 7, 0x2222_2222
    await mid_cycle(dut.clk)
    got, _ = await read(dut, 7, 7)
    assert got == 0x1111_1111, f"x7 held 0x11111111, then we=0 with wdata=0x22222222: x7 = {got:#010x}, want 0x11111111"


@cocotb.test()
async def x0_is_always_zero(dut):
    """Try to write x0, reading it on both ports before and after the edge."""
    await start(dut)
    dut.we.value, dut.waddr.value, dut.wdata.value = 1, 0, 0xFFFF_FFFF
    got = await read(dut, 0, 0)
    assert got == (0, 0), f"while writing 0xffffffff to x0, before the edge: ports read {got[0]:#010x}, {got[1]:#010x}, want 0"
    await mid_cycle(dut.clk)
    dut.we.value = 0
    got = await read(dut, 0, 0)
    assert got == (0, 0), f"after writing 0xffffffff to x0: ports read {got[0]:#010x}, {got[1]:#010x}, want 0"


@cocotb.test()
async def old_value_until_the_edge(dut):
    """Read a register on both ports during the cycle that writes it."""
    await start(dut)
    await write(dut, 5, 1)
    dut.we.value, dut.waddr.value, dut.wdata.value = 1, 5, 2
    got = await read(dut, 5, 5)
    assert got == (1, 1), f"x5 changing from 1 to 2, before the edge: ports read {got[0]}, {got[1]}, want 1"
    await mid_cycle(dut.clk)
    got = as_int(dut.rdata1), as_int(dut.rdata2)
    assert got == (2, 2), f"x5 changing from 1 to 2, after the edge: ports read {got[0]}, {got[1]}, want 2"


def test_regfile():
    run_sim(__file__, "regfile", ["rtl/regfile.sv"])
