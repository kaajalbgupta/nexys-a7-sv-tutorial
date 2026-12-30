"""SPI slave models, mode 0. Complete: just use them.

SpiByteSlave(sclk, mosi, miso)
    No chip select: exchanges single bytes. .next_reply is what goes out on
    miso for the next byte; .received collects every byte from mosi.

Adxl362Model(csn, sclk, mosi, miso)
    Behaves like the ADXL362 register interface: 0x0A = write, 0x0B = read,
    auto-incrementing addresses, 64 registers. Records each transaction as
    (cmd, addr, [data bytes]) in .transactions; protocol problems (sclk high
    when csn falls, csn rising mid-byte, unknown command) go in .violations.
    Set .regs[0x08] / .regs[0x09] to change what XDATA / YDATA read back.
    .sclk_min_half_ns is the shortest sclk high or low time seen.
"""
from __future__ import annotations

import cocotb
from cocotb.triggers import Edge, FallingEdge, First, RisingEdge
from cocotb.utils import get_sim_time

POWER_CTL, XDATA, YDATA, DEVID_AD = 0x2D, 0x08, 0x09, 0x00


def _bit(sig) -> int:
    v = sig.value
    return int(v) if v.is_resolvable else 0


class _SclkTimer:
    """Tracks the shortest sclk high/low phase."""

    def __init__(self, sclk):
        self.sclk, self.min_half_ns = sclk, float("inf")
        cocotb.start_soon(self._run())

    async def _run(self):
        last = None
        while True:
            await Edge(self.sclk)
            now = get_sim_time("ns")
            if last is not None:
                self.min_half_ns = min(self.min_half_ns, round(now - last, 3))
            last = now


class SpiByteSlave:
    def __init__(self, sclk, mosi, miso, reply: int = 0x00):
        self.sclk, self.mosi, self.miso = sclk, mosi, miso
        self._idle = True
        self.next_reply = reply
        self.received: list[int] = []
        self._timer = _SclkTimer(sclk)
        cocotb.start_soon(self._run())

    @property
    def next_reply(self) -> int:
        return self._reply

    @next_reply.setter
    def next_reply(self, value: int) -> None:
        """Reply for the next byte. Between bytes, bit 7 goes out at once."""
        self._reply = value & 0xFF
        if self._idle:
            self.miso.value = (self._reply >> 7) & 1

    @property
    def sclk_min_half_ns(self):
        return self._timer.min_half_ns

    async def _run(self):
        while True:
            self._idle = True
            self.miso.value = (self._reply >> 7) & 1  # b7 valid before 1st rising edge
            got = 0
            for i in range(8):
                await RisingEdge(self.sclk)
                if i == 0:
                    self._idle, out = False, self._reply
                got = (got << 1) | _bit(self.mosi)
                if i < 7:
                    await FallingEdge(self.sclk)
                    self.miso.value = (out >> (6 - i)) & 1
            self.received.append(got)
            await FallingEdge(self.sclk)


class Adxl362Model:
    def __init__(self, csn, sclk, mosi, miso):
        self.csn, self.sclk, self.mosi, self.miso = csn, sclk, mosi, miso
        self.regs = [0] * 64
        self.regs[0x00], self.regs[0x01], self.regs[0x02] = 0xAD, 0x1D, 0xF2  # DEVID_AD, DEVID_MST, PARTID
        self.transactions: list[tuple[int, int, list[int]]] = []
        self.violations: list[str] = []
        self._timer = _SclkTimer(sclk)
        miso.value = 0
        cocotb.start_soon(self._run())

    @property
    def sclk_min_half_ns(self):
        return self._timer.min_half_ns

    @property
    def measuring(self) -> bool:
        return (self.regs[POWER_CTL] & 0x3) == 0x2

    async def _run(self):
        while True:
            await FallingEdge(self.csn)
            if _bit(self.sclk):
                self.violations.append(f"{get_sim_time('ns')} ns: sclk high when csn fell (mode 0 needs it low)")
            await self._transaction()

    def _read_reg(self, a: int) -> int:
        if a in (XDATA, YDATA) and not self.measuring:
            return 0      # in standby the data registers don't update
        return self.regs[a]

    async def _transaction(self):
        nbyte, cmd, addr, ptr, data, out = 0, None, 0, 0, [], 0
        while True:
            got = 0
            for i in range(8):
                if not _bit(self.csn):                   # (csn may already be high)
                    await First(RisingEdge(self.sclk), RisingEdge(self.csn))
                if _bit(self.csn):                       # csn went high: end
                    if i != 0:
                        self.violations.append(f"{get_sim_time('ns')} ns: csn rose after {i} bits of a byte")
                    if cmd is not None:
                        self.transactions.append((cmd, addr, data))
                    self.miso.value = 0
                    return
                got = (got << 1) | _bit(self.mosi)        # sample on rising edge
                if i < 7:
                    await FallingEdge(self.sclk)          # shift out on falling edge
                    self.miso.value = (out >> (6 - i)) & 1
            # one full byte received
            if nbyte == 0:
                cmd = got
                if cmd not in (0x0A, 0x0B):
                    self.violations.append(f"{get_sim_time('ns')} ns: unknown command {cmd:#04x}")
            elif nbyte == 1:
                addr = ptr = got & 0x3F
            elif cmd == 0x0A:
                self.regs[ptr] = got
                data.append(got)
                ptr = (ptr + 1) & 0x3F
            elif cmd == 0x0B:
                data.append(out)                          # what we sent during this byte
            nbyte += 1
            if cmd == 0x0B and nbyte >= 2:
                out = self._read_reg(ptr)
                ptr = (ptr + 1) & 0x3F
            else:
                out = 0
            # bit 7 of the next byte goes out when sclk falls after this byte
            await First(FallingEdge(self.sclk), RisingEdge(self.csn))
            if not _bit(self.csn):
                self.miso.value = (out >> 7) & 1
