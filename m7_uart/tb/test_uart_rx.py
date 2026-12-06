"""Tests for uart_rx.sv with CLKS_PER_BIT=8.

Predict the waveform: the tb sends 0xA5. Mark on a drawing of rx where your
receiver samples each bit (in the middle!), and the cycle where valid pulses.
"""
import cocotb
from cocotb.triggers import Timer

from bytes_collector import ByteCollector
from tbhelpers import run_sim, setup_clocked, todo
from uart_model import uart_send, uart_send_bytes

CPB = 8
BIT_NS = CPB * 10


@cocotb.test(timeout_time=2, timeout_unit="ms")
async def smoke_one_byte(dut):
    dut.rx.value = 1
    await setup_clocked(dut)
    got = ByteCollector(dut)
    await Timer(5 * BIT_NS, unit="ns")
    await uart_send(dut.rx, 0xA5, BIT_NS)
    await Timer(2 * BIT_NS, unit="ns")
    assert got.data == [0xA5], f"received {[hex(b) for b in got.data]}, want [0xa5]"


@cocotb.test(timeout_time=2, timeout_unit="ms")
async def all_bytes_errors_and_skew(dut):
    dut.rx.value = 1
    await setup_clocked(dut)
    got = ByteCollector(dut)
    # TODO(task 2):
    #   (a) all 256 values back-to-back (uart_send_bytes with no gap): got.data
    #       must equal list(range(256)), and got.frame_errors must be 0
    #   (b) a frame whose stop bit is 0 (drive it by hand: start, 8 bits, then
    #       0 instead of 1) must give one frame error
    #   (c) a 2% slow and a 2% fast sender (skew=1.02 / 0.98) still work.
    #       At what skew does your receiver start failing? Print it.
    #   (d) a 1-cycle low glitch on an idle line must NOT produce a byte
    todo("write all_bytes_errors_and_skew()")
    await uart_send_bytes(dut.rx, b"", BIT_NS)


def test_uart_rx():
    run_sim(__file__, "uart_rx", ["rtl/uart_rx.sv", "../m4_inputs/rtl/sync2.sv"],
            parameters={"CLKS_PER_BIT": CPB})
