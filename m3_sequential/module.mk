# Module manifest for m3_sequential (read by the root Makefile).
RTL        := rtl/reg_en.sv rtl/shift3.sv rtl/counter.sv rtl/strobe_gen.sv
LINT_TOPS  := reg_en shift3 counter strobe_gen
# Two bitstreams: make bit M=m3 B=top (blinky etc.) or B=calc.
BOARD_TOPS := m3_top m3_calc
BOARD_SRCS_m3_top  := rtl/counter.sv rtl/strobe_gen.sv board/m3_top.sv
BOARD_SRCS_m3_calc := ../m2_combinational/rtl/mult.sv ../m2_combinational/rtl/leading_one.sv \
                      ../m2_combinational/rtl/num_ones.sv ../m2_combinational/rtl/add_sub.sv \
                      ../m2_combinational/board/m2_calc.sv rtl/reg_en.sv board/m3_calc.sv
XDC_m3_top  := board/m3_top.xdc
XDC_m3_calc := board/m3_calc.xdc
