# Module manifest for m10_spi_accel (read by the root Makefile).
# Reuses the whole VGA design from m9 (and m3's strobe_gen through it).
VGA        := ../m9_vga/rtl/vga_timing.sv ../m9_vga/rtl/test_pattern.sv \
              ../m9_vga/rtl/moving_square.sv ../m9_vga/rtl/vga_demo.sv \
              ../m3_sequential/rtl/strobe_gen.sv
RTL        := rtl/spi_master.sv rtl/adxl362_ctrl.sv rtl/tilt_to_velocity.sv
LINT_TOPS  := spi_master adxl362_ctrl tilt_to_velocity
BOARD_TOP  := m10_top
BOARD_SRCS := $(RTL) $(VGA) board/m10_top.sv
XDC        := board/m10_top.xdc
