# Module manifest for m6_sevenseg (read by the root Makefile).
# Reuses seven_seg_decoder (m2), strobe_gen and counter (m3).
DEPS       := ../m2_combinational/rtl/seven_seg_decoder.sv ../m3_sequential/rtl/strobe_gen.sv
RTL        := rtl/sevenseg_mux.sv rtl/bin2bcd.sv $(DEPS)
LINT_TOPS  := sevenseg_mux bin2bcd
BOARD_TOP  := m6_top
BOARD_SRCS := $(RTL) ../m3_sequential/rtl/counter.sv board/m6_top.sv
XDC        := board/m6_top.xdc
