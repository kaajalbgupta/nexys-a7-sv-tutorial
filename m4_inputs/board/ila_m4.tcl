# IP script: the ILA (on-chip logic analyzer) in m4_top. scripts/build.tcl
# runs this and generates the core; m4_top instantiates it as ila_m4.
# One probe per signal; widths must match the instance in m4_top.sv.
create_ip -name ila -vendor xilinx.com -library ip -module_name ila_m4 -dir $ip_dir
set_property -dict [list \
    CONFIG.C_NUM_OF_PROBES       4 \
    CONFIG.C_PROBE0_WIDTH        1 \
    CONFIG.C_PROBE1_WIDTH        1 \
    CONFIG.C_PROBE2_WIDTH        1 \
    CONFIG.C_PROBE3_WIDTH        16 \
    CONFIG.C_DATA_DEPTH          4096 \
    CONFIG.C_EN_STRG_QUAL        1 \
    CONFIG.C_ADV_TRIGGER         true \
    CONFIG.ALL_PROBE_SAME_MU_CNT 4 \
] [get_ips ila_m4]
