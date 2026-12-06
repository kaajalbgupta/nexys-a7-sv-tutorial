# Module manifest for m3_sequential (read by the root Makefile).
RTL        := rtl/reg_en.sv rtl/shift3.sv rtl/counter.sv rtl/strobe_gen.sv
LINT_TOPS  := reg_en shift3 counter strobe_gen
BOARD_TOP  := m3_top
BOARD_SRCS := rtl/counter.sv rtl/strobe_gen.sv board/m3_top.sv
XDC        := board/m3_top.xdc
