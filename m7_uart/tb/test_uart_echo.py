"""Tests for uart_echo.sv with CLKS_PER_BIT=8.

Predict: the tb sends "Hi" back-to-back. How long after the end of the 'H'
stop bit does the echoed 'H' start on tx? Could the second byte be lost?
"""
import cocotb
from cocotb.triggers import Timer

from tbhelpers import as_int, run_sim, setup_clocked, todo
from uart_model import UartMonitor, uart_send_bytes

CPB = 8
BIT_NS = CPB * 10


@cocotb.test(timeout_time=2, timeout_unit="ms")
async def smoke_hi(dut):
    dut.rx.value = 1
    await setup_clocked(dut)
    mon = UartMonitor(dut.tx, BIT_NS)
    await Timer(3 * BIT_NS, unit="ns")
    await uart_send_bytes(dut.rx, b"Hi", BIT_NS, gap_bits=2)
    await Timer(25 * BIT_NS, unit="ns")
    assert bytes(mon.bytes) == b"Hi", f"echo was {bytes(mon.bytes)!r}"
    assert as_int(dut.last_byte) == ord("i")


@cocotb.test(timeout_time=2, timeout_unit="ms")
async def back_to_back(dut):
    dut.rx.value = 1
    await setup_clocked(dut)
    mon = UartMonitor(dut.tx, BIT_NS)
    # TODO(task 3): send a 64-byte message with NO gap between frames and
    # check the echo is complete. If bytes go missing, find out why in the
    # waves (`make waves M=m7 T=echo`) before changing anything.
    todo(f"write back_to_back() (echo so far {bytes(mon.bytes)!r})")
    await Timer(1, unit="ns")


def test_uart_echo():
    run_sim(__file__, "uart_echo",
            ["rtl/uart_echo.sv", "rtl/uart_rx.sv", "rtl/uart_tx.sv", "../m4_inputs/rtl/sync2.sv"],
            parameters={"CLKS_PER_BIT": CPB})
