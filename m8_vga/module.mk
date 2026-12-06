# Module manifest for m8_vga (read by the root Makefile).
# Reuses strobe_gen (m3) as the 25 MHz pixel enable.
RTL        := rtl/vga_timing.sv rtl/test_pattern.sv rtl/moving_square.sv rtl/vga_demo.sv \
              ../m3_sequential/rtl/strobe_gen.sv
LINT_TOPS  := vga_timing test_pattern moving_square vga_demo
BOARD_TOP  := m8_top
BOARD_SRCS := $(RTL) board/m8_top.sv
XDC        := board/m8_top.xdc
