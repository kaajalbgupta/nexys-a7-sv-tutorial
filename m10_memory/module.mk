# Module manifest for m10_memory (read by the root Makefile).
# Reuses strobe_gen and counter (m3), and the button pipeline (m4).
RTL        := rtl/ram_sdp.sv rtl/rom_sync.sv rtl/regfile.sv rtl/fifo.sv
LINT_TOPS  := ram_sdp rom_sync regfile fifo
BUTTONS    := ../m4_inputs/rtl/sync2.sv ../m4_inputs/rtl/debounce.sv \
              ../m4_inputs/rtl/rise_detect.sv ../m4_inputs/rtl/button_pipeline.sv
# Two bitstreams: make bit M=m10 B=ram (switches and LEDs) or B=show (ROM light show).
BOARD_TOPS := m10_ram m10_show
BOARD_SRCS_m10_ram  := rtl/ram_sdp.sv $(BUTTONS) board/m10_ram.sv
BOARD_SRCS_m10_show := rtl/rom_sync.sv ../m3_sequential/rtl/strobe_gen.sv \
                       ../m3_sequential/rtl/counter.sv board/show.mem board/m10_show.sv
XDC_m10_ram  := board/m10_ram.xdc
XDC_m10_show := board/m10_show.xdc
