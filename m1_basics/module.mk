# Module manifest for m1_basics (read by the root Makefile).
RTL        := rtl/sw_led.sv rtl/gates.sv rtl/gates_comb.sv rtl/majority.sv
LINT_TOPS  := sw_led gates gates_comb majority
BOARD_TOP  := m1_top
BOARD_SRCS := rtl/sw_led.sv rtl/gates.sv rtl/majority.sv board/m1_top.sv
XDC        := board/m1_top.xdc
SVTB       := tb/tb_gates.sv
SVTB_TOP   := tb_gates
