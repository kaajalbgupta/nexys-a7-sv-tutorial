# Vivado non-project batch flow.
# Usage: vivado -mode batch -source build.tcl -tclargs <part> <top> <outdir> <xdc> <src.sv>...
#
# Steps: synth -> opt -> place -> route -> reports -> bitstream.
# Reports land next to the bitstream in <outdir>:
#   utilization_synth.rpt  after synthesis (what your RTL turned into)
#   utilization.rpt        after place & route
#   timing_summary.rpt     after route: look at WNS (worst negative slack)
#   drc.rpt, methodology.rpt

if {[llength $argv] < 5} {
    puts "usage: build.tcl <part> <top> <outdir> <xdc> <src.sv>..."
    exit 2
}
lassign $argv part top outdir xdc
set srcs [lrange $argv 4 end]
file mkdir $outdir

set_part $part
read_verilog -sv $srcs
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
