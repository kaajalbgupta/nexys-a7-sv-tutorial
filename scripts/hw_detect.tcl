# List JTAG targets and devices. Read-only: does not program anything.
open_hw_manager
connect_hw_server -allow_non_jtag
foreach t [get_hw_targets] {
    puts "target: $t"
    open_hw_target $t
    foreach d [get_hw_devices] { puts "  device: $d  part=[get_property PART $d]" }
    close_hw_target
}
disconnect_hw_server
close_hw_manager
