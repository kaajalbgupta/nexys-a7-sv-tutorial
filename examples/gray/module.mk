# Module manifest read by the root Makefile. Paths are relative to this directory.
RTL       := rtl/gray_codec.sv
LINT_TOPS := gray_codec
BOARD_TOP  := gray_top
BOARD_SRCS := rtl/gray_codec.sv board/gray_top.sv
XDC        := board/gray_top.xdc
