# Module manifest for m5_fsm (read by the root Makefile).
# Reuses strobe_gen (m3) and the button pipeline (m4).
RTL        := rtl/traffic_light.sv rtl/pwm.sv
LINT_TOPS  := traffic_light pwm
BOARD_TOP  := m5_top
BOARD_SRCS := $(RTL) ../m3_sequential/rtl/strobe_gen.sv \
              ../m4_inputs/rtl/sync2.sv ../m4_inputs/rtl/debounce.sv \
              ../m4_inputs/rtl/rise_detect.sv ../m4_inputs/rtl/button_pipeline.sv \
              board/m5_top.sv
XDC        := board/m5_top.xdc
