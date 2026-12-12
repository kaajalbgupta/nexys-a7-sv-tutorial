# Module manifest for m2_combinational (read by the root Makefile).
RTL        := rtl/bit_tricks.sv rtl/mux2.sv rtl/mux4.sv rtl/full_adder.sv rtl/adder.sv \
              rtl/seven_seg_decoder.sv rtl/prio_enc.sv
LINT_TOPS  := bit_tricks mux2 mux4 full_adder adder seven_seg_decoder prio_enc
# One bitstream per design: make bit M=m2 B=adder (or mux, bits, seg, prio).
BOARD_TOPS := m2_adder m2_mux m2_bits m2_seg m2_prio
BOARD_SRCS_m2_adder := rtl/full_adder.sv rtl/adder.sv board/m2_adder.sv
BOARD_SRCS_m2_mux   := rtl/mux2.sv rtl/mux4.sv board/m2_mux.sv
BOARD_SRCS_m2_bits  := rtl/bit_tricks.sv board/m2_bits.sv
BOARD_SRCS_m2_seg   := rtl/seven_seg_decoder.sv board/m2_seg.sv
BOARD_SRCS_m2_prio  := rtl/prio_enc.sv board/m2_prio.sv
XDC_m2_adder := board/m2_adder.xdc
XDC_m2_mux   := board/m2_mux.xdc
XDC_m2_bits  := board/m2_bits.xdc
XDC_m2_seg   := board/m2_seg.xdc
XDC_m2_prio  := board/m2_prio.xdc
