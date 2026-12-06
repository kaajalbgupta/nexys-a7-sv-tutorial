"""Tests for uart_tx.sv with CLKS_PER_BIT=8 (bit time 80 ns at 10 ns/clock).

Predict the waveform before running: send 0x41 ('A'). Draw tx and ready for
the whole frame.
"""
import cocotb
from cocotb.triggers import Timer

from tbhelpers import as_int, mid_cycle, run_sim, setup_clocked, todo
from uart_model import UartMonitor

CPB = 8
BIT_NS = CPB * 10


async def send_byte(dut, byte: int) -> None:
    """Present `byte` with valid=1 until accepted (valid && ready), then drop valid.
    Fails if ready doesn't come within 2 frame times."""
    dut.data.value = byte
    dut.valid.value = 1
    for _ in range(20 * CPB):
        accepted = as_int(dut.ready) == 1
        await mid_cycle(dut.clk)
        if accepted:
            dut.valid.value = 0
            return
    raise AssertionError(f"uart_tx never accepted byte {byte:#04x}: ready stayed 0 for {20 * CPB} cycles")


@cocotb.test(timeout_time=2, timeout_unit="ms")
async def smoke_one_byte(dut):
    dut.valid.value = 0
    dut.data.value = 0
    await setup_clocked(dut)
    mon = UartMonitor(dut.tx, BIT_NS)
    await mid_cycle(dut.clk, 3 * CPB)          # some idle time first
    await send_byte(dut, 0x41)
    await Timer(12 * BIT_NS, unit="ns")
    assert bytes(mon.bytes) == b"A" and not mon.errors, f"line decoded as {bytes(mon.bytes)!r}, errors {mon.errors}"


@cocotb.test(timeout_time=2, timeout_unit="ms")
async def stream_and_handshake(dut):
    dut.valid.value = 0
    dut.data.value = 0
    await setup_clocked(dut)
    mon = UartMonitor(dut.tx, BIT_NS)
    todo(f"task 1: test the transmitter (monitor so far: {bytes(mon.bytes)!r})")
    await mid_cycle(dut.clk)


def test_uart_tx():
    run_sim(__file__, "uart_tx", ["rtl/uart_tx.sv"], parameters={"CLKS_PER_BIT": CPB})
