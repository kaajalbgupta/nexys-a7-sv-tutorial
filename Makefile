# sv-tutorial: one Makefile for every module.
#
#   make help                      list targets
#   make lint   M=m2               verilator --lint-only -Wall on rtl/ and board/
#   make test   M=m2 [T=adder]     cocotb tests (pytest); T filters by name
#   make waves  M=m2 [T=adder]     open the newest waveform in Surfer (or GTKWave)
#   make svtb   M=m1               run the plain-SystemVerilog testbench (m1)
#   make xsim   M=m1 [GUI=1]       same testbench in the Vivado simulator
#   make bit    M=m2 [B=adder]     Vivado batch: synth, place, route, reports, bitstream
#   make program M=m2 [B=adder]    program the board with that bitstream
#   make ila    M=m4 B=top         program it and open Vivado's ILA (GUI)
#   make remote M=m2 [TARGET=test] from the Mac: rsync this repo, run make over ssh
#
# M can be a prefix (m2) or a full directory name (m2_combinational) or an
# example name (gray -> examples/gray). B picks one of a module's board tops
# when it has several (BOARD_TOPS in its module.mk): B=adder means m2_adder.

SHELL       := bash
.SHELLFLAGS := -eu -o pipefail -c
.DEFAULT_GOAL := help

ROOT            := $(abspath $(dir $(lastword $(MAKEFILE_LIST))))
TOOLS           ?= $(HOME)/tools
OSS_CAD_SUITE   ?= $(TOOLS)/oss-cad-suite
VIVADO_SETTINGS ?= $(TOOLS)/Xilinx/2026.2/Vivado/settings64.sh
PART            ?= xc7a100tcsg324-1
VENV            := $(ROOT)/.venv
PY              := $(VENV)/bin/python
OS              := $(shell uname -s)

# Make works without sourcing anything (important for `ssh ... bash -lc make`).
# Only OSS CAD Suite's bin/ is added -- never its `environment` script, which
# would replace Python with its own.
export PATH := $(VENV)/bin:$(TOOLS)/bin:$(OSS_CAD_SUITE)/bin:$(PATH)
ifeq ($(OS),Darwin)
# macOS tools come from the native (arm64) Homebrew. It goes first because an x86_64
# Homebrew in /usr/local can't be mixed with it: linking against cocotb would fail.
export PATH := $(VENV)/bin:/opt/homebrew/bin:$(PATH)
LZ4_PREFIX ?= /opt/homebrew/opt/lz4
LZ4_LIB    := $(LZ4_PREFIX)/lib
# Shell settings meant for other projects must not leak into the simulator build.
unexport VERILATOR_ROOT CFLAGS CXXFLAGS CPPFLAGS LDFLAGS CC CXX
else
# Verilator's FST writer #includes <lz4.h>; scripts/install_tools.sh unpacks the
# header into ~/tools/lz4 (Ubuntu only ships the runtime library by default).
LZ4_PREFIX ?= $(TOOLS)/lz4/usr
LZ4_LIB    := $(LZ4_PREFIX)/lib/x86_64-linux-gnu
endif
export CPATH        := $(LZ4_PREFIX)/include$(if $(CPATH),:$(CPATH))
export LIBRARY_PATH := $(LZ4_LIB)$(if $(LIBRARY_PATH),:$(LIBRARY_PATH))

# --------------------------------------------------------------------------
# Module resolution: M=m2 -> /…/m2_combinational, M=gray -> /…/examples/gray
# --------------------------------------------------------------------------
ifdef M
MDIR := $(patsubst %/,%,$(firstword $(wildcard $(ROOT)/$(M)/ $(ROOT)/$(M)_*/ $(ROOT)/examples/$(M)/)))
ifeq ($(MDIR),)
$(error No module matches M=$(M). Try one of: $(notdir $(wildcard $(ROOT)/m[0-9]*_*)) or an example in examples/)
endif
MNAME := $(notdir $(MDIR))
BUILD := $(ROOT)/build/$(MNAME)
RTL :=
LINT_TOPS :=
BOARD_TOP :=
BOARD_TOPS :=
BOARD_SRCS :=
XDC :=
SVTB :=
SVTB_TOP :=
include $(MDIR)/module.mk
abs = $(abspath $(addprefix $(MDIR)/,$(1)))
# A module with several board tops lists them in BOARD_TOPS and gives each one
# BOARD_SRCS_<top> and XDC_<top>; B=<top> (or its suffix) chooses one.
ifneq ($(BOARD_TOPS),)
ifdef B
BOARD_TOP := $(firstword $(filter $(B) %_$(B),$(BOARD_TOPS)))
ifeq ($(BOARD_TOP),)
$(error No board top in $(MNAME) matches B=$(B). Try one of: $(BOARD_TOPS))
endif
BOARD_SRCS := $(BOARD_SRCS_$(BOARD_TOP))
XDC        := $(XDC_$(BOARD_TOP))
endif
endif
ALL_BOARD_TOPS  := $(or $(BOARD_TOPS),$(BOARD_TOP))
# For lint: only the HDL sources (a board's .tcl files are IP scripts for Vivado).
board_srcs       = $(call abs,$(filter %.sv %.v,$(if $(BOARD_TOPS),$(BOARD_SRCS_$(1)),$(BOARD_SRCS))))
# Several board tops each get their own Vivado directory.
VIVADO_DIR      := $(BUILD)/vivado$(if $(BOARD_TOPS),/$(BOARD_TOP))
RTL_ABS        := $(call abs,$(RTL))
BOARD_SRCS_ABS := $(call abs,$(BOARD_SRCS))
XDC_ABS        := $(call abs,$(XDC))
SVTB_ABS       := $(call abs,$(SVTB))
endif

define need_m
	@if [ -z "$(M)" ]; then echo "error: pass a module, e.g. make $@ M=m2"; exit 2; fi
endef

define need_board
	@if [ -z "$(BOARD_TOP)" ] && [ -n "$(BOARD_TOPS)" ]; then \
	  echo "error: $(MNAME) has several board tops; pass B=, one of: $(BOARD_TOPS)"; exit 2; fi
	@if [ -z "$(BOARD_TOP)" ]; then echo "$(MNAME) has no board top"; exit 2; fi
endef

define need_vivado
	@if [ ! -f "$(VIVADO_SETTINGS)" ]; then \
	  echo "error: '$@' needs Vivado, which isn't at $(VIVADO_SETTINGS)."; \
	  if [ "$(OS)" = Darwin ]; then echo "Vivado doesn't run on macOS. Use the PC: make remote M=$(or $(M),m1) TARGET=$@"; fi; \
	  exit 2; fi
endef

VERILATOR_LINT := verilator --lint-only -Wall --timing --quiet

.PHONY: help
help:
	@sed -n '3,15p' $(ROOT)/Makefile | sed 's/^# \{0,1\}//'
	@echo
	@echo "Also: make setup | doctor | lint-all | test-all | term | hw-detect | remote-waves | clean"
	@echo "Modules: $(notdir $(wildcard $(ROOT)/m[0-9]*_*))   examples: $(notdir $(wildcard $(ROOT)/examples/*))"

# --------------------------------------------------------------------------
# Setup and sanity checks
# --------------------------------------------------------------------------
.PHONY: setup doctor
setup:
	$(ROOT)/scripts/setup.sh

doctor:
	@echo "verilator : $$(verilator --version 2>&1 | head -1)"
	@echo "python    : $$($(PY) --version 2>&1) ($(PY))"
	@echo "cocotb    : $$($(PY) -c 'import cocotb; print(cocotb.__version__)' 2>&1)"
	@echo "pytest    : $$($(PY) -m pytest --version 2>&1 | head -1)"
	@echo "surfer    : $$(command -v surfer >/dev/null && surfer --version 2>&1 | head -1 || echo missing)"
	@echo "gtkwave   : $$(command -v gtkwave || echo missing)"
	@f=$$(ls $(LZ4_PREFIX)/include/lz4.h /usr/include/lz4.h 2>/dev/null | head -1 || true); echo "lz4.h     : $${f:-missing}"
	@echo "vivado    : $$(source $(VIVADO_SETTINGS) >/dev/null 2>&1 && vivado -version 2>&1 | head -1 || echo missing)"
	@echo "uart      : $$(ls /dev/serial/by-id/*Digilent*if01* 2>/dev/null || echo 'not found (board unplugged?)')"

# --------------------------------------------------------------------------
# Lint
# --------------------------------------------------------------------------
.PHONY: lint
lint:
	$(need_m)
	@set -e; for t in $(LINT_TOPS); do \
	  echo "== lint $(MNAME): $$t"; \
	  $(VERILATOR_LINT) --top-module $$t $(RTL_ABS); \
	done
	@set -e; $(foreach t,$(ALL_BOARD_TOPS), \
	  echo "== lint $(MNAME): board/$(t)"; \
	  $(VERILATOR_LINT) --top-module $(t) $(call board_srcs,$(t));) true
	@if [ -n "$(SVTB)" ]; then \
	  echo "== lint $(MNAME): testbench $(SVTB_TOP)"; \
	  $(VERILATOR_LINT) -Wno-UNUSEDSIGNAL --top-module $(SVTB_TOP) $(SVTB_ABS) $(RTL_ABS); \
	fi
	@echo "lint clean: $(MNAME)"

# --------------------------------------------------------------------------
# Simulation
# --------------------------------------------------------------------------
.PHONY: test svtb
test:
	$(need_m)
	@test -x $(PY) || { echo "no venv: run 'make setup' first"; exit 2; }
	cd $(ROOT) && $(PY) -m pytest $(MDIR)/tb $(if $(T),-k '$(T)') $(PYTEST_ARGS)

svtb:
	$(need_m)
	@if [ -z "$(SVTB)" ]; then echo "$(MNAME) has no plain SystemVerilog testbench"; exit 2; fi
	mkdir -p $(BUILD)/svtb
	verilator --binary --timing --trace-fst -Wno-fatal --timescale 1ns/1ps \
	  -Mdir $(BUILD)/svtb --top-module $(SVTB_TOP) -o $(SVTB_TOP) \
	  $(SVTB_ABS) $(RTL_ABS) >$(BUILD)/svtb/build.log 2>&1 || { cat $(BUILD)/svtb/build.log; exit 1; }
	cd $(BUILD)/svtb && ./$(SVTB_TOP)
	@echo "waves: $(BUILD)/svtb/$(SVTB_TOP).fst"

# Same plain-SV testbench in the Vivado simulator (xsim). GUI=1 opens the
# Vivado waveform viewer with the testbench's signals added (needs a display).
.PHONY: xsim
xsim:
	$(need_m)
	$(need_vivado)
	@if [ -z "$(SVTB)" ]; then echo "$(MNAME) has no plain SystemVerilog testbench"; exit 2; fi
	mkdir -p $(BUILD)/xsim
	source $(VIVADO_SETTINGS) >/dev/null && cd $(BUILD)/xsim && \
	  xvlog -sv $(SVTB_ABS) $(RTL_ABS) >xvlog.log 2>&1 || { cat $(BUILD)/xsim/xvlog.log; exit 1; }
	source $(VIVADO_SETTINGS) >/dev/null && cd $(BUILD)/xsim && \
	  xelab -debug typical --timescale 1ns/1ps $(SVTB_TOP) -s $(SVTB_TOP)_sim >xelab.log 2>&1 || { cat $(BUILD)/xsim/xelab.log; exit 1; }
ifeq ($(GUI),1)
	@if [ -z "$$DISPLAY" ]; then echo "no DISPLAY: run this from the PC's desktop session, or use make svtb + make waves"; exit 2; fi
	printf 'add_wave {{/$(SVTB_TOP)}}\nrun all\n' >$(BUILD)/xsim/gui.tcl
	source $(VIVADO_SETTINGS) >/dev/null && cd $(BUILD)/xsim && \
	  nohup xsim $(SVTB_TOP)_sim -gui -tclbatch gui.tcl >xsim_gui.log 2>&1 &
	@echo "xsim GUI starting (log: $(BUILD)/xsim/xsim_gui.log)"
else
	source $(VIVADO_SETTINGS) >/dev/null && cd $(BUILD)/xsim && xsim $(SVTB_TOP)_sim -R | grep -Ev '^(#|INFO|source|Vivado|run |exit|Time resolution|[[:space:]]*[*]|$$)'
endif

# --------------------------------------------------------------------------
# Waveforms
# --------------------------------------------------------------------------
.PHONY: waves wavepath
wavepath:
	$(need_m)
	@$(ROOT)/scripts/find_waves.sh $(BUILD) "$(T)"

waves:
	$(need_m)
	@$(ROOT)/scripts/open_waves.sh "$$($(ROOT)/scripts/find_waves.sh $(BUILD) '$(T)')"

# --------------------------------------------------------------------------
# Vivado (non-project batch flow)
# --------------------------------------------------------------------------
.PHONY: bit program ila hw-detect
bit:
	$(need_m)
	$(need_board)
	$(need_vivado)
	mkdir -p $(VIVADO_DIR)
	source $(VIVADO_SETTINGS) >/dev/null && cd $(VIVADO_DIR) && \
	  vivado -mode batch -nojournal -log vivado.log -notrace \
	    -source $(ROOT)/scripts/build.tcl \
	    -tclargs $(PART) $(BOARD_TOP) $(VIVADO_DIR) $(XDC_ABS) $(BOARD_SRCS_ABS)

# BIT=path overrides the bitstream; otherwise use the module's.
program:
	$(if $(BIT),,$(need_board))
	$(need_vivado)
	$(eval BITFILE := $(or $(BIT),$(if $(M),$(VIVADO_DIR)/$(BOARD_TOP).bit)))
	@if [ -z "$(BITFILE)" ] || [ ! -f "$(BITFILE)" ]; then echo "no bitstream '$(BITFILE)': run make bit M=... first (or pass BIT=...)"; exit 2; fi
	$(eval LTXFILE := $(wildcard $(basename $(BITFILE)).ltx))
	source $(VIVADO_SETTINGS) >/dev/null && cd $(ROOT)/build && \
	  vivado -mode batch -nojournal -nolog -notrace -source $(ROOT)/scripts/program.tcl -tclargs $(BITFILE) $(LTXFILE)

# Program the board and open the hardware manager GUI on the design's ILA.
# Needs a design that instantiates an ILA IP (see scripts/build.tcl), and a display.
ila:
	$(need_m)
	$(need_board)
	$(need_vivado)
	@if [ -z "$$DISPLAY" ]; then echo "no DISPLAY: run this from the PC's desktop session"; exit 2; fi
	@if [ ! -f "$(VIVADO_DIR)/$(BOARD_TOP).ltx" ]; then \
	  echo "no $(VIVADO_DIR)/$(BOARD_TOP).ltx: this design has no ILA, or make bit hasn't run"; exit 2; fi
	source $(VIVADO_SETTINGS) >/dev/null && cd $(VIVADO_DIR) && \
	  nohup vivado -mode gui -nojournal -log ila.log -source $(ROOT)/scripts/ila.tcl \
	    -tclargs $(VIVADO_DIR)/$(BOARD_TOP).bit $(VIVADO_DIR)/$(BOARD_TOP).ltx >/dev/null 2>&1 &
	@echo "Vivado hardware manager starting (log: $(VIVADO_DIR)/ila.log)"

hw-detect:
	$(need_vivado)
	mkdir -p $(ROOT)/build
	source $(VIVADO_SETTINGS) >/dev/null && cd $(ROOT)/build && \
	  vivado -mode batch -nojournal -nolog -notrace -source $(ROOT)/scripts/hw_detect.tcl

# --------------------------------------------------------------------------
# UART terminal (m8): the FT2232's second interface is the USB-UART bridge.
# --------------------------------------------------------------------------
UART_DEV ?= $(firstword $(wildcard /dev/serial/by-id/*Digilent*if01-port0))
BAUD     ?= 115200
.PHONY: term
term:
	@if [ -z "$(UART_DEV)" ]; then echo "board UART not found; pass UART_DEV=/dev/ttyUSBn"; exit 2; fi
	@echo "Ctrl-] to quit"
	$(PY) -m serial.tools.miniterm --raw $(UART_DEV) $(BAUD)

# --------------------------------------------------------------------------
# Remote use from the Mac (run these on the Mac, from its copy of the repo)
# --------------------------------------------------------------------------
# Put your PC's ssh host name in local.mk (untracked), e.g.
#   REMOTE_HOST := my-pc
-include $(ROOT)/local.mk
REMOTE_HOST ?=
REMOTE_DIR  ?= projects/sv-tutorial
TARGET      ?= test
RSYNC_EXCLUDES := --exclude .git/ --exclude /build --exclude /.venv --exclude __pycache__/ --exclude .pytest_cache/
.PHONY: remote remote-sync remote-waves
remote-sync:
	@if [ -z "$(REMOTE_HOST)" ]; then echo "set REMOTE_HOST in local.mk or on the command line"; exit 2; fi
	rsync -az $(RSYNC_EXCLUDES) $(ROOT)/ $(REMOTE_HOST):$(REMOTE_DIR)/

remote: remote-sync
	ssh -t $(REMOTE_HOST) "bash -lc 'cd $(REMOTE_DIR) && make $(TARGET) $(if $(M),M=$(M)) $(if $(B),B=$(B)) $(if $(T),T=$(T))'"

# Copy the newest waveform back and open it locally (Surfer runs on macOS too).
remote-waves:
	$(need_m)
	@mkdir -p $(ROOT)/build/remote-waves
	@f=$$(ssh $(REMOTE_HOST) "bash -lc 'cd $(REMOTE_DIR) && make -s --no-print-directory wavepath M=$(M) $(if $(T),T=$(T))'"); \
	  echo "fetching $$f"; \
	  dest=$(ROOT)/build/remote-waves/$(MNAME)-$$(basename $$(dirname $$f)).fst; \
	  rsync -az "$(REMOTE_HOST):$$f" "$$dest"; \
	  $(ROOT)/scripts/open_waves.sh "$$dest"

# --------------------------------------------------------------------------
# All modules at once
# --------------------------------------------------------------------------
MODULES := $(notdir $(wildcard $(ROOT)/m[0-9]*_*))
.PHONY: lint-all test-all clean
lint-all:
	@for m in $(MODULES); do $(MAKE) --no-print-directory lint M=$$m || exit 1; done

# Tests are expected to FAIL until you finish the RTL; this just runs them all.
test-all:
	@for m in $(MODULES); do echo "######## $$m"; $(MAKE) --no-print-directory test M=$$m PYTEST_ARGS=-q || true; done

# On a Mac build/ is a link to a folder outside the repo (see scripts/setup.sh): keep the link.
clean:
	@if [ -d $(ROOT)/build ]; then find $(ROOT)/build/ -mindepth 1 -maxdepth 1 -exec rm -rf {} +; fi
