"""Bit-level UART driver and monitor (8N1). Complete: just use them.

uart_send(dut.rx, 0x41, bit_ns)       drive one byte onto a line
await uart_recv(dut.tx, bit_ns)       wait for and decode one byte from a line
UartMonitor(dut.tx, bit_ns)           background decoder: .bytes collects
                                      everything sent; .errors lists framing
                                      errors with timestamps.
bit_ns = CLKS_PER_BIT * clock period. Pass `skew` (e.g. 1.02) to send 2% slow.
"""
from __future__ import annotations

import cocotb
from cocotb.triggers import FallingEdge, First, Timer
from cocotb.utils import get_sim_time


def _ps(ns: float) -> int:
    return int(round(ns * 1000))


async def uart_send(line, byte: int, bit_ns: float, skew: float = 1.0) -> None:
    """Drive one 8N1 frame. Leaves the line idle (1) afterwards."""
    bit_ps = _ps(bit_ns * skew)
    bits = [0] + [(byte >> i) & 1 for i in range(8)] + [1]
    for b in bits:
        line.value = b
        await Timer(bit_ps, unit="ps")


async def uart_send_bytes(line, data: bytes, bit_ns: float, gap_bits: float = 0.0,
                          skew: float = 1.0) -> None:
    for b in data:
        await uart_send(line, b, bit_ns, skew)
        if gap_bits:
            await Timer(_ps(gap_bits * bit_ns), unit="ps")


async def uart_recv(line, bit_ns: float, timeout_ns: float | None = None) -> int:
    """Wait for a start bit on `line`, sample mid-bit, return the byte.
    Raises AssertionError on a framing error or timeout."""
    while int(line.value) != 1:            # wait for idle
        await Timer(_ps(bit_ns / 4), unit="ps")
    edge = FallingEdge(line)
    if timeout_ns is not None:
        t = Timer(_ps(timeout_ns), unit="ps")
        if await First(edge, t) is t:
            raise AssertionError(f"no start bit within {timeout_ns} ns")
    else:
        await edge
    await Timer(_ps(bit_ns / 2), unit="ps")
    assert int(line.value) == 0, f"start bit glitch at {get_sim_time('ns')} ns"
    byte = 0
    for i in range(8):
        await Timer(_ps(bit_ns), unit="ps")
        byte |= int(line.value) << i
    await Timer(_ps(bit_ns), unit="ps")
    assert int(line.value) == 1, f"framing error (stop bit 0) at {get_sim_time('ns')} ns, byte {byte:#04x}"
    return byte


class UartMonitor:
    """Decode every frame on `line` in the background."""

    def __init__(self, line, bit_ns: float):
        self.line, self.bit_ns = line, bit_ns
        self.bytes = bytearray()
        self.errors: list[str] = []
        self._task = cocotb.start_soon(self._run())

    async def _run(self):
        while True:
            try:
                self.bytes.append(await uart_recv(self.line, self.bit_ns))
            except AssertionError as e:
                self.errors.append(str(e))

    def stop(self):
        self._task.cancel()
