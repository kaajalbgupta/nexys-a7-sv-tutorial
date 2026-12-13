# Open Vivado's hardware manager (GUI), program the board, and show the ILA.
# Usage: vivado -mode gui -source ila.tcl -tclargs <file.bit> <file.ltx>
lassign $argv bit ltx
open_hw_manager
connect_hw_server -allow_non_jtag
open_hw_target
set dev [lindex [get_hw_devices xc7a100t*] 0]
if {$dev eq ""} { puts "ERROR: no xc7a100t found on the JTAG chain"; return }
current_hw_device $dev
set_property PROGRAM.FILE $bit $dev
set_property PROBES.FILE $ltx $dev
set_property FULL_PROBES.FILE $ltx $dev
program_hw_devices $dev
refresh_hw_device $dev
puts "ILA ready: set a trigger in the hw_ila_1 dashboard and press Run Trigger."
