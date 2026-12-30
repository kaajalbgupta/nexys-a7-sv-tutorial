# Vivado non-project batch flow.
# Usage: vivado -mode batch -source build.tcl -tclargs <part> <top> <outdir> <xdc> <src.sv>...
#
# Steps: synth -> opt -> place -> route -> reports -> bitstream.
# Reports land next to the bitstream in <outdir>:
#   utilization_synth.rpt  after synthesis (what your RTL turned into)
#   utilization.rpt        after place & route
#   timing_summary.rpt     after route: look at WNS (worst negative slack)
#   drc.rpt, methodology.rpt
#   <top>.ltx              only if the design contains an ILA (below)
#
# IP cores: a source ending in .tcl is an IP script. It runs with $ip_dir
# set, and calls create_ip/set_property (e.g. board/ila_m4.tcl for an ILA,
# Vivado's on-chip logic analyzer). The IP is generated and synthesized
# before the design, and the RTL instantiates it like any module. (Vivado's
# BASIC license allows the ILA IP, but not mark_debug/create_debug_core.)
#
# Memory contents: a source ending in .mem is a $readmemh file. Vivado then
# finds it by name alone, e.g. $readmemh("show.mem", mem).

if {[llength $argv] < 5} {
    puts "usage: build.tcl <part> <top> <outdir> <xdc> <src.sv>..."
    exit 2
}
lassign $argv part top outdir xdc
set srcs {}
set ip_scripts {}
set mem_files {}
foreach f [lrange $argv 4 end] {
    switch -glob $f {
        *.tcl   { lappend ip_scripts $f }
        *.mem   { lappend mem_files $f }
        default { lappend srcs $f }
    }
}
file mkdir $outdir

create_project -in_memory -part $part
if {[llength $ip_scripts]} {
    set ip_dir $outdir/ip
    file delete -force $ip_dir
    file mkdir $ip_dir
    foreach f $ip_scripts { source $f }
    generate_target all [get_ips]
    synth_ip [get_ips]
}
read_verilog -sv $srcs
if {[llength $mem_files]} { read_mem $mem_files }
read_xdc $xdc

# --- Synthesis ---------------------------------------------------------------
synth_design -top $top -part $part
report_utilization    -file $outdir/utilization_synth.rpt
write_checkpoint -force $outdir/post_synth.dcp

# --- Implementation ----------------------------------------------------------
opt_design
place_design
route_design
write_checkpoint -force $outdir/post_route.dcp

report_timing_summary -max_paths 10 -file $outdir/timing_summary.rpt
report_utilization    -file $outdir/utilization.rpt
report_drc            -file $outdir/drc.rpt
report_methodology    -file $outdir/methodology.rpt
# Designs with more than one clock: which paths cross between clocks, and
# does Vivado recognise each crossing as safely synchronized?
if {[llength [get_clocks -quiet]] > 1} {
    report_clock_interaction -file $outdir/clock_interaction.rpt
    report_cdc -details      -file $outdir/cdc.rpt
}

# --- Summary -----------------------------------------------------------------
set worst [get_timing_paths -max_paths 1 -nworst 1 -setup]
set wns [expr {[llength $worst] ? [get_property SLACK $worst] : ""}]
set luts [llength [get_cells -hier -filter {PRIMITIVE_GROUP == LUT}]]
set ffs  [llength [get_cells -hier -filter {PRIMITIVE_GROUP == FLOP_LATCH && PRIMITIVE_SUBGROUP == flop}]]
set latches [llength [get_cells -hier -filter {PRIMITIVE_SUBGROUP == latch}]]
puts "================================================================"
puts " top=$top  part=$part"
puts " LUTs=$luts  flip-flops=$ffs  latches=$latches"
if {$wns eq ""} {
    puts " timing: no constrained paths (purely combinational design?)"
} elseif {$wns < 0} {
    puts " timing: FAILED, WNS = $wns ns -- see timing_summary.rpt"
} else {
    puts " timing: met, WNS = $wns ns"
}
if {$latches > 0} { puts " WARNING: $latches latch(es) inferred -- see module 2 on why that is usually a bug" }
puts "================================================================"

# --- Bitstream ---------------------------------------------------------------
write_bitstream -force $outdir/$top.bit
puts "bitstream: $outdir/$top.bit"
file delete -force $outdir/$top.ltx
if {[llength [get_debug_cores -quiet]]} {
    write_debug_probes -force $outdir/$top.ltx
    puts "ILA probes: $outdir/$top.ltx (open with: make ila)"
}
