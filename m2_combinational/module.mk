# Module manifest for m2_combinational (read by the root Makefile).
RTL        := rtl/bit_tricks.sv rtl/mux2.sv rtl/mux4.sv rtl/adder.sv \
              rtl/seven_seg_decoder.sv rtl/prio_enc.sv
LINT_TOPS  := bit_tricks mux2 mux4 adder seven_seg_decoder prio_enc
BOARD_TOP  := m2_top
BOARD_SRCS := rtl/adder.sv board/m2_top.sv
XDC        := board/m2_top.xdc
