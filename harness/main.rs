// Desktop entry point (Windows, macOS, Linux). Mobile builds start from `cutsweep_lib::run` directly.
#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

fn main() {
    cutsweep_lib::run()
}
