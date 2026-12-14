# Module manifest for m4_inputs (read by the root Makefile).
# Reuses counter.sv from module 3.
RTL        := rtl/sync2.sv rtl/debounce.sv rtl/rise_detect.sv rtl/button_pipeline.sv \
              rtl/gray_cdc.sv rtl/handshake_cdc.sv
LINT_TOPS  := sync2 debounce rise_detect button_pipeline gray_cdc handshake_cdc
# Two bitstreams: make bit M=m4 B=top (press counter + ILA) or B=cdc (task 7).
BOARD_TOPS := m4_top m4_cdc
BOARD_SRCS_m4_top := rtl/sync2.sv rtl/debounce.sv rtl/rise_detect.sv rtl/button_pipeline.sv \
                     ../m3_sequential/rtl/counter.sv board/m4_top.sv board/ila_m4.tcl
BOARD_SRCS_m4_cdc := $(RTL) ../m3_sequential/rtl/counter.sv board/m4_cdc.sv board/clk_wiz_m4.tcl
XDC_m4_top := board/m4_top.xdc
XDC_m4_cdc := board/m4_cdc.xdc
