# Module manifest for m7_sevenseg (read by the root Makefile).
# Reuses seven_seg_decoder (m2), strobe_gen and counter (m3).
DEPS       := ../m2_combinational/rtl/seven_seg_decoder.sv ../m3_sequential/rtl/strobe_gen.sv
RTL        := rtl/sevenseg_mux.sv rtl/bin2bcd.sv $(DEPS)
LINT_TOPS  := sevenseg_mux bin2bcd
# Two bitstreams: make bit M=m7 B=top (switches and seconds) or B=calc.
BOARD_TOPS := m7_top m7_calc
BOARD_SRCS_m7_top  := $(RTL) ../m3_sequential/rtl/counter.sv board/m7_top.sv
BOARD_SRCS_m7_calc := ../m5_fsm/rtl/calc_pkg.sv ../m5_fsm/rtl/divider_nr.sv \
                      ../m5_fsm/rtl/calculator.sv ../m4_inputs/rtl/sync2.sv \
                      ../m4_inputs/rtl/debounce.sv ../m4_inputs/rtl/rise_detect.sv \
                      ../m4_inputs/rtl/button_pipeline.sv $(DEPS) rtl/sevenseg_mux.sv \
                      board/m7_calc.sv
XDC_m7_top  := board/m7_top.xdc
XDC_m7_calc := board/m7_calc.xdc
