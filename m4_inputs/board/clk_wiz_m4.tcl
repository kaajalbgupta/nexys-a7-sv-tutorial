# Clocking Wizard IP for m4_cdc (task 7): one MMCM, two unrelated-looking
# clocks from the board's 100 MHz oscillator.
#   clk_out1 = 100 MHz  (the "src" domain: button, counter)
#   clk_out2 =  65 MHz  (the "dst" domain: LEDs)
# 100 and 65 MHz line up only once every 200 ns (20 and 13 cycles), so their
# edges slide past each other at every possible offset: exactly the situation
# a clock-domain crossing has to survive.
# build.tcl sources this with $ip_dir set.
create_ip -name clk_wiz -vendor xilinx.com -library ip -module_name clk_wiz_m4 -dir $ip_dir
set_property -dict [list \
    CONFIG.PRIM_IN_FREQ                100.000 \
    CONFIG.CLKOUT1_REQUESTED_OUT_FREQ  100.000 \
    CONFIG.CLKOUT2_USED                true \
    CONFIG.CLKOUT2_REQUESTED_OUT_FREQ  65.000 \
    CONFIG.USE_RESET                   false \
    CONFIG.USE_LOCKED                  true \
] [get_ips clk_wiz_m4]
