"""Tests for spi_master.sv with CLK_DIV=4 (sclk period = 8 clk cycles).

Predict the waveform BEFORE running: tx_byte = 0xA5, the slave replies 0x3C.
Draw sclk, mosi and miso for the whole byte. Mark the 8 rising edges where
both sides sample. How many clk cycles from `start` to `done`?
"""
import cocotb

from spi_models import SpiByteSlave
from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked, todo

CLK_DIV = 4


async def transfer(dut, tx: int, max_cycles: int = 400) -> int:
    """Start one byte transfer and wait for done; return rx_byte."""
    dut.tx_byte.value = tx
    dut.start.value = 1
    await mid_cycle(dut.clk)
    dut.start.value = 0
    for _ in range(max_cycles):
        if as_int(dut.done):
            return as_int(dut.rx_byte)
        await mid_cycle(dut.clk)
    raise AssertionError(f"no done pulse within {max_cycles} cycles of start")


async def reset_dut(dut):
    dut.start.value = 0
    dut.tx_byte.value = 0
    await setup_clocked(dut)


@cocotb.test(timeout_time=1, timeout_unit="ms")
async def smoke_one_byte(dut):
    slave = SpiByteSlave(dut.sclk, dut.mosi, dut.miso, reply=0x3C)
    await reset_dut(dut)
    rx = await transfer(dut, 0xA5)
    assert slave.received == [0xA5], f"slave saw {[hex(b) for b in slave.received]}"
    assert rx == 0x3C, f"rx_byte = {rx:#04x}, want 0x3c"


@cocotb.test(timeout_time=5, timeout_unit="ms")
async def protocol(dut):
    slave = SpiByteSlave(dut.sclk, dut.mosi, dut.miso)
    await reset_dut(dut)
    # TODO(task 1):
    #   (a) 50 random bytes in both directions (set slave.next_reply before
    #       each transfer): every byte must arrive intact both ways
    #   (b) busy is 1 from the cycle after start until done, then 0
    #   (c) sclk is low whenever busy is 0 (mode 0 idle state)
    #   (d) slave.sclk_min_half_ns == CLK_DIV * 10 (each sclk phase is
    #       exactly CLK_DIV clocks)
    todo("write protocol()")
    await mid_cycle(dut.clk)


def test_spi_master():
    run_sim(__file__, "spi_master", ["rtl/spi_master.sv"], parameters={"CLK_DIV": CLK_DIV})
