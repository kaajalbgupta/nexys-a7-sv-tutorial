"""Tests for adxl362_ctrl.sv against a model of the ADXL362's SPI interface,
with CLK_DIV=4 and POLL_DIV=2000 (a read every 20 us).

Predict before running: the bytes on mosi for the first two transactions,
and where csn goes high.
"""
import cocotb

from spi_models import POWER_CTL, XDATA, YDATA, Adxl362Model
from tbhelpers import as_int, as_signed, mid_cycle, run_sim, setup_clocked, todo

P = {"CLK_DIV": 4, "POLL_DIV": 2000}


async def wait_valid(dut, max_cycles: int = 20000) -> tuple[int, int]:
    """Wait for the next valid pulse; return (accel_x, accel_y) from it.
    Returns one cycle after the pulse, so consecutive calls see different pulses."""
    for _ in range(max_cycles):
        await mid_cycle(dut.clk)
        if as_int(dut.valid):
            xy = as_signed(dut.accel_x), as_signed(dut.accel_y)
            await mid_cycle(dut.clk)
            return xy
    raise AssertionError(f"no valid pulse within {max_cycles} cycles")


@cocotb.test(timeout_time=2, timeout_unit="ms")
async def smoke_reads_tilt(dut):
    acl = Adxl362Model(dut.csn, dut.sclk, dut.mosi, dut.miso)
    acl.regs[XDATA], acl.regs[YDATA] = 20, (-30) & 0xFF
    await setup_clocked(dut)
    await wait_valid(dut)           # the first result may predate measurement mode
    xy = await wait_valid(dut)
    assert xy == (20, -30), f"read (x, y) = {xy}; model transactions: {acl.transactions[:4]}"


@cocotb.test(timeout_time=5, timeout_unit="ms")
async def protocol_and_updates(dut):
    acl = Adxl362Model(dut.csn, dut.sclk, dut.mosi, dut.miso)
    await setup_clocked(dut)
    todo("task 2: test the controller against the protocol and its spec")
    await mid_cycle(dut.clk)


def test_adxl362_ctrl():
    run_sim(__file__, "adxl362_ctrl", ["rtl/adxl362_ctrl.sv", "rtl/spi_master.sv"], parameters=P)
