"""Tests for ram_sdp.sv (WIDTH=8, DEPTH=16).

Predict the waveform before running: write 0xAB to address 3, then present
raddr=3. Draw clk, we, raddr and rdata. In which cycle does 0xAB appear?
"""
import cocotb

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked, todo


async def start(dut):
    dut.we.value = dut.waddr.value = dut.wdata.value = dut.raddr.value = 0
    await setup_clocked(dut, rst=None)
    await mid_cycle(dut.clk)


async def write(dut, addr: int, data: int) -> None:
    dut.we.value, dut.waddr.value, dut.wdata.value = 1, addr, data
    await mid_cycle(dut.clk)
    dut.we.value = 0


async def read(dut, addr: int) -> int:
    dut.raddr.value = addr
    await mid_cycle(dut.clk)
    return as_int(dut.rdata)


@cocotb.test()
async def smoke_write_read(dut):
    await start(dut)
    await write(dut, 3, 0xAB)
    got = await read(dut, 3)
    assert got == 0xAB, f"wrote 0xab to address 3, read back {got:#04x}"


@cocotb.test()
async def ram_behaviour(dut):
    await start(dut)
    todo("task 1: agree the test cases for the RAM first")


def test_ram_sdp():
    run_sim(__file__, "ram_sdp", ["rtl/ram_sdp.sv"], parameters={"WIDTH": 8, "DEPTH": 16})
