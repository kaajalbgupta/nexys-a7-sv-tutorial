#!/usr/bin/env python3
"""Board test for module 7: send random bytes over the USB-UART, check the echo.

Usage (from the repo root, board programmed with m7):
    .venv/bin/python m7_uart/board/echo_check.py [/dev/ttyUSBn] [count]
"""
import glob
import os
import sys

import serial

dev = sys.argv[1] if len(sys.argv) > 1 else (glob.glob("/dev/serial/by-id/*Digilent*if01-port0") or ["/dev/ttyUSB1"])[0]
count = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
payload = os.urandom(count)
with serial.Serial(dev, 115200, timeout=2) as port:
    port.reset_input_buffer()
    port.write(payload)
    echo = port.read(count)
ok = echo == payload
first_bad = next((i for i, (a, b) in enumerate(zip(payload, echo)) if a != b), None)
print(f"{dev}: sent {count}, got {len(echo)} back, "
      + ("all match" if ok else f"MISMATCH (first difference at byte {first_bad})"))
sys.exit(0 if ok else 1)
