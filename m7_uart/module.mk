# Module manifest for m7_uart (read by the root Makefile).
# Reuses sync2 (m4).
RTL        := rtl/uart_tx.sv rtl/uart_rx.sv rtl/uart_echo.sv ../m4_inputs/rtl/sync2.sv
LINT_TOPS  := uart_tx uart_rx uart_echo
BOARD_TOP  := m7_top
BOARD_SRCS := $(RTL) board/m7_top.sv
XDC        := board/m7_top.xdc
