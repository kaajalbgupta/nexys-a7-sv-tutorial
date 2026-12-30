"""Tests for ram_sdp.sv (WIDTH=8, DEPTH=16).

Predict the waveform before running: write 0xAB to address 3, then present
raddr=3. Draw clk, we, raddr and rdata. In which cycle does 0xAB appear?
"""
import cocotb

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked

DEPTH = 16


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
async def every_address_keeps_its_own_value(dut):
    """Write every address, then read them all back."""
    await start(dut)
    want = {addr: 0xA0 + addr for addr in range(DEPTH)}
    for addr, data in want.items():
        await write(dut, addr, data)
    for addr, data in want.items():
        got = await read(dut, addr)
        assert got == data, f"after writing every address: read {got:#04x} from address {addr}, want {data:#04x}"


@cocotb.test()
async def no_write_when_we_is_low(dut):
    await start(dut)
    await write(dut, 5, 0x3C)
    dut.we.value, dut.waddr.value, dut.wdata.value = 0, 5, 0xC3
    await mid_cycle(dut.clk)
    got = await read(dut, 5)
    assert got == 0x3C, f"address 5 held 0x3c, then we=0 with wdata=0xc3: read {got:#04x}, want 0x3c"


@cocotb.test()
async def same_edge_reads_old_then_new(dut):
    """Read and write one address on the same edge, then hold raddr one more cycle."""
    await start(dut)
    await write(dut, 6, 0x11)
    dut.raddr.value = 6
    await write(dut, 6, 0x22)
    got = as_int(dut.rdata)
    assert got == 0x11, f"address 6 read on the edge that changes it from 0x11 to 0x22: rdata={got:#04x}, want 0x11"
    await mid_cycle(dut.clk)
    got = as_int(dut.rdata)
    assert got == 0x22, f"one edge after address 6 was changed to 0x22: rdata={got:#04x}, want 0x22"


@cocotb.test()
async def read_right_after_each_write(dut):
    """Overwrite one address several times, reading it one cycle after each write."""
    await start(dut)
    for data in (0x00, 0xFF, 0x55, 0xAA):
        await write(dut, 9, data)
        got = await read(dut, 9)
        assert got == data, f"read address 9 one cycle after writing {data:#04x}: got {got:#04x}"


@cocotb.test()
async def write_right_after_a_read(dut):
    """Read an address, then write it on the next edge while reading another one."""
    await start(dut)
    await write(dut, 2, 0x12)
    await write(dut, 10, 0x9A)
    got = await read(dut, 2)
    assert got == 0x12, f"address 2 before the write: read {got:#04x}, want 0x12"
    dut.raddr.value = 10
    await write(dut, 2, 0x34)
    got = as_int(dut.rdata)
    assert got == 0x9A, f"reading address 10 while address 2 is written: rdata={got:#04x}, want 0x9a"
    got = await read(dut, 2)
    assert got == 0x34, f"address 2 after the write: read {got:#04x}, want 0x34"


def test_ram_sdp():
    run_sim(__file__, "ram_sdp", ["rtl/ram_sdp.sv"], parameters={"WIDTH": 8, "DEPTH": DEPTH})
