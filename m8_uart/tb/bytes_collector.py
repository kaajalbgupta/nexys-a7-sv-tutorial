"""Collects uart_rx's parallel output: every cycle with valid=1 appends data."""
import cocotb
from cocotb.triggers import FallingEdge


class ByteCollector:
    def __init__(self, dut):
        self.dut = dut
        self.data: list[int] = []
        self.frame_errors = 0
        self._task = cocotb.start_soon(self._run())

    async def _run(self):
        while True:
            await FallingEdge(self.dut.clk)
            if self.dut.valid.value.is_resolvable and int(self.dut.valid.value):
                self.data.append(int(self.dut.data.value))
            fe = self.dut.frame_err.value
            if fe.is_resolvable and int(fe):
                self.frame_errors += 1
