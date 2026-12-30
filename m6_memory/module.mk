# Module manifest for m6_memory (read by the root Makefile).
# Reuses strobe_gen and counter (m3), and the button pipeline (m4).
RTL        := rtl/ram_sdp.sv rtl/rom_sync.sv rtl/regfile.sv rtl/fifo.sv
LINT_TOPS  := ram_sdp rom_sync regfile fifo
BUTTONS    := ../m4_inputs/rtl/sync2.sv ../m4_inputs/rtl/debounce.sv \
              ../m4_inputs/rtl/rise_detect.sv ../m4_inputs/rtl/button_pipeline.sv
# Two bitstreams: make bit M=m6 B=ram (switches and LEDs) or B=show (ROM light show).
BOARD_TOPS := m6_ram m6_show
BOARD_SRCS_m6_ram  := rtl/ram_sdp.sv $(BUTTONS) board/m6_ram.sv
BOARD_SRCS_m6_show := rtl/rom_sync.sv ../m3_sequential/rtl/strobe_gen.sv \
                       ../m3_sequential/rtl/counter.sv board/show.mem board/m6_show.sv
XDC_m6_ram  := board/m6_ram.xdc
XDC_m6_show := board/m6_show.xdc
