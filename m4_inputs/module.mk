# Module manifest for m4_inputs (read by the root Makefile).
# Reuses counter.sv from module 3.
RTL        := rtl/sync2.sv rtl/debounce.sv rtl/rise_detect.sv rtl/button_pipeline.sv
LINT_TOPS  := sync2 debounce rise_detect button_pipeline
BOARD_TOP  := m4_top
BOARD_SRCS := $(RTL) ../m3_sequential/rtl/counter.sv board/m4_top.sv board/ila_m4.tcl
XDC        := board/m4_top.xdc
