# Module manifest for m5_fsm (read by the root Makefile).
# Reuses strobe_gen (m3) and the button pipeline (m4).
# calc_pkg.sv must come before the files that import it.
RTL        := rtl/traffic_light.sv rtl/pwm.sv rtl/calc_pkg.sv rtl/divider_nr.sv rtl/calculator.sv
LINT_TOPS  := traffic_light pwm divider_nr calculator
BUTTONS    := ../m4_inputs/rtl/sync2.sv ../m4_inputs/rtl/debounce.sv \
              ../m4_inputs/rtl/rise_detect.sv ../m4_inputs/rtl/button_pipeline.sv
# Two bitstreams: make bit M=m5 B=top (traffic lights) or B=calc.
BOARD_TOPS := m5_top m5_calc
BOARD_SRCS_m5_top  := rtl/traffic_light.sv rtl/pwm.sv ../m3_sequential/rtl/strobe_gen.sv \
                      $(BUTTONS) board/m5_top.sv
BOARD_SRCS_m5_calc := rtl/calc_pkg.sv rtl/divider_nr.sv rtl/calculator.sv $(BUTTONS) \
                      board/m5_calc.sv
XDC_m5_top  := board/m5_top.xdc
XDC_m5_calc := board/m5_calc.xdc
