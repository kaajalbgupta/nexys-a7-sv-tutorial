# Program the FPGA over JTAG (volatile: lost at power-off).
# Usage: vivado -mode batch -source program.tcl -tclargs <file.bit> [<file.ltx>]
set bit [lindex $argv 0]
set ltx [lindex $argv 1]
open_hw_manager
connect_hw_server -allow_non_jtag
open_hw_target
set dev [lindex [get_hw_devices xc7a100t*] 0]
if {$dev eq ""} { puts "ERROR: no xc7a100t found on the JTAG chain"; exit 1 }
current_hw_device $dev
set_property PROGRAM.FILE $bit $dev
if {$ltx ne ""} {
    set_property PROBES.FILE $ltx $dev
    set_property FULL_PROBES.FILE $ltx $dev
}
program_hw_devices $dev
puts "programmed $dev with $bit"
close_hw_target
disconnect_hw_server
close_hw_manager
