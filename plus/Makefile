PYTHON ?= python3
CC ?= cc
CFLAGS ?= -O3 -fwrapv -fno-strict-aliasing
PORT_FLAGS = -std=c99 -fPIC -shared $(CFLAGS) -Wno-implicit-function-declaration -Wno-incompatible-pointer-types -Wno-pointer-to-int-cast -Wno-int-conversion
.PHONY: all assets test clean windows package
all: build/cryptid_nightfall_plus_libretro.so
build/game.c: tools/port.py $(wildcard src/*.inc) src/platform.h src/version.h $(wildcard reference/snes-v1.0.3/*.c reference/snes-v1.0.3/*.inc reference/snes-v1.0.3/*.h)
	$(PYTHON) tools/port.py
build/cryptid_nightfall_plus_libretro.so: build/game.c src/stb_image.h src/stb_vorbis.c
	$(CC) $(PORT_FLAGS) $< -lm -Wl,--no-undefined -o $@
build/cryptid_nightfall_plus_qa.so: build/game.c
	$(CC) $(PORT_FLAGS) -DCN_TEST -g $< -lm -Wl,--no-undefined -o $@
assets:
	$(PYTHON) tools/equipment_icons.py
	$(PYTHON) tools/assets.py
test: build/cryptid_nightfall_plus_qa.so
	CN_QA_CORE=$(CURDIR)/build/cryptid_nightfall_plus_qa.so $(PYTHON) qa/regression.py
	CN_QA_CORE=$(CURDIR)/build/cryptid_nightfall_plus_qa.so $(PYTHON) qa/bosses.py
	CN_QA_CORE=$(CURDIR)/build/cryptid_nightfall_plus_qa.so $(PYTHON) qa/v04.py
	CN_QA_CORE=$(CURDIR)/build/cryptid_nightfall_plus_qa.so $(PYTHON) qa/v04_join.py
	CN_QA_CORE=$(CURDIR)/build/cryptid_nightfall_plus_qa.so $(PYTHON) qa/v04_attack.py
windows: build/game.c
	$(PYTHON) tools/windows_build.py
package: all windows
	$(PYTHON) tools/package.py
clean:
	rm -rf build
