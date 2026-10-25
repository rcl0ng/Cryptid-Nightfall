ifeq ($(strip $(PVSNESLIB_HOME)),)
$(error Set PVSNESLIB_HOME to PVSnesLib 4.6.0)
endif
AUTOHDR := 0
export ROMNAME := Cryptid_Nightfall_v0.9.8
export ROMTITLE := CRYPTID NIGHTFALL
export ROMBANKS := 128
export ROMSIZE := 0C
export CARTRIDGETYPE := 02
export SRAMSIZE := 03
AUDIOFILES := assets/forest.it assets/bridge.it assets/swamp.it assets/desert.it assets/conspiracy.it assets/chase.it assets/lab.it assets/boss.it assets/clear.it assets/gameover.it assets/finalboss.it
export SOUNDBANK := assets/soundbank
include ${PVSNESLIB_HOME}/devkitsnes/snes_rules
SMCONVFLAGS := -s -o $(SOUNDBANK) -V -b 9
.PHONY: all
all: $(SOUNDBANK).obj $(ROMNAME).sfc

src/data.obj: $(wildcard assets/*.pic) $(wildcard assets/*.pal) $(wildcard assets/*.map) $(wildcard assets/*.pc7) $(wildcard assets/*.mp7) $(wildcard assets/*.bin) $(wildcard assets/*.rle)

# The SDK scans generated .asm files too. Link the C translation unit once,
# even when an interrupted build has left its intermediate assembler output.
export OFILES := src/nightfall.obj src/render082.obj assets/soundbank.obj hdr.obj src/data.obj
.PHONY: clean
clean: cleanBuildRes cleanRom
	rm -f src/nightfall.ps src/nightfall.asm
$(ROMNAME).sfc: $(OFILES)
# hdr.asm is generated while the SDK rules are read; give its object an
# explicit recipe so a clean first invocation does not depend on wildcard cache.
hdr.obj: Makefile
	$(AS) $(ASFLAGS) -o $@ hdr.asm

src/nightfall.obj: src/v085.inc

src/sfx_map.inc: assets/soundbank.asm
	python3 tools/sfx_map.py
src/nightfall.obj: src/sfx_map.inc

src/nightfall.ps: src/v085.inc src/sfx_map.inc

assets/soundbank.obj: src/sfx_map.inc

src/nightfall.obj src/nightfall.ps: src/v097.h src/v097.inc

src/nightfall.obj src/nightfall.ps: src/v098.h src/v098.inc
