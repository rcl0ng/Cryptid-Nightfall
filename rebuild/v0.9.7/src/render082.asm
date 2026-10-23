.include "hdr.asm"
.section "atomic_actor082" superfree
; One 64x64 frame, eight 256-byte rows, one vertical blank.
; C ABI: far source at 5,s and target VRAM word address at 9,s after PHP.
uploadActor64:
 php
 rep #$30
 lda 5,s
 sta.l $4302
 lda 9,s
 tax
 sep #$20
 lda 7,s
 sta.l $4304
 lda #$80
 sta.l $2115
 lda #$01
 sta.l $4300
 lda #$18
 sta.l $4301
 rep #$20
 txa
 sta.l $2116
 lda #2048
 sta.l $4305
 sep #$20
 lda #1
 sta.l $420b
 rep #$20
 ; Palette is part of the same transaction, before publishing metadata.
 lda 11,s
 sta.l $4302
 lda #32
 sta.l $4305
 sep #$20
 lda 13,s
 sta.l $4304
 lda 15,s
 sta.l $2121
 lda #0
 sta.l $4300
 lda #$22
 sta.l $4301
 lda #1
 sta.l $420b
 lda.l $4212
 and #$80
 rep #$20
 and #$00ff
 sta.b tcc__r0
 plp
 rtl
.ends

.section "tall_growth085" superfree
; One 64x64 frame, eight 256-byte rows, one vertical blank.
; C ABI: far source at 5,s and target VRAM word address at 9,s after PHP.
uploadTallChunk:
 php
 rep #$30
 lda 5,s
 sta.l $4302
 lda 9,s
 tax
 sep #$20
 lda 7,s
 sta.l $4304
 lda #$80
 sta.l $2115
 lda #$01
 sta.l $4300
 lda #$18
 sta.l $4301
 rep #$30
 ldy #8
tall085row:
 txa
 sta.l $2116
 lda #256
 sta.l $4305
 sep #$20
 lda #1
 sta.l $420b
 rep #$30
 txa
 clc
 adc #256
 tax
 dey
 bne tall085row
 ; Palette is part of the same transaction, before publishing metadata.
 lda 11,s
 sta.l $4302
 lda #32
 sta.l $4305
 sep #$20
 lda 13,s
 sta.l $4304
 lda 15,s
 sta.l $2121
 lda #0
 sta.l $4300
 lda #$22
 sta.l $4301
 lda #1
 sta.l $420b
 lda.l $4212
 and #$80
 rep #$20
 and #$00ff
 sta.b tcc__r0
 plp
 rtl
.ends

.section "road_commit085" superfree
roadCommit:
 php
 rep #$30
 lda.l paused
 beq road063_run
 sep #$20
 lda #0
 sta.l $420c
 sta.l $210d
 sta.l $210d
 sta.l $210e
 sta.l $210e
 sta.l $210f
 sta.l $210f
 sta.l $2110
 sta.l $2110
 lda #1
 sta.l $2105
 lda #$13
 sta.l $212c
 plp
 rtl
road063_run:
 rep #$30
 ; Select a precomputed bend table without arithmetic helpers in VBlank.
 lda.l roadCurveOffset
 clc
 adc.w #roadCurves086
 sta.l roadHPtr
 sep #$20
 lda #:roadCurves086
 sta.l roadHPtr+2
 rep #$20
 sep #$20
 lda.l roadX
 sta.l $210d
 lda.l roadX+1
 sta.l $210d
 rep #$20
 sep #$20
 lda.l roadY
 sta.l $210e
 lda.l roadY+1
 sta.l $210e
 rep #$20
 lda.l roadX
 clc
 adc #128
 sep #$20
 sta.l $211f
 xba
 sta.l $211f
 rep #$20
 lda.l roadY
 clc
 adc #112
 sep #$20
 sta.l $2120
 xba
 sta.l $2120
 rep #$20
 sep #$20
 lda #0
 sta.l $211c
 sta.l $211c
 sta.l $211d
 sta.l $211d
 rep #$20
 lda.l roadX
 sta.l roadH+4
 sta.l roadH+7
 lda.l roadY
 sta.l roadV+4
 lda #$ffff
 sta.l roadV+7
 lda #$0500
 sta.l $4310
 lda.l roadModePtr
 sta.l $4312
 sep #$20
 lda.l roadModePtr+2
 sta.l $4314
 rep #$20
 lda #$1b02
 sta.l $4330
 lda.l roadXPtr
 sta.l $4332
 sep #$20
 lda.l roadXPtr+2
 sta.l $4334
 rep #$20
 lda #$1e02
 sta.l $4340
 lda.l roadYPtr
 sta.l $4342
 sep #$20
 lda.l roadYPtr+2
 sta.l $4344
 rep #$20
 lda #$0d02
 sta.l $4350
 lda.l roadHPtr
 sta.l $4352
 sep #$20
 lda.l roadHPtr+2
 sta.l $4354
 rep #$20
 lda #$0e02
 sta.l $4360
 lda.l roadVPtr
 sta.l $4362
 sep #$20
 lda.l roadVPtr+2
 sta.l $4364
 rep #$20
 sep #$20
 lda #$13
 sta.l $212c
 lda #$7a
 sta.l $420c
 lda.l $4212
 and #$80
 bne road085ok
 rep #$20
 lda.l roadNmiLate
 inc a
 sta.l roadNmiLate
 sep #$20
road085ok:
 plp
 rtl
.ends

; v0.9.0: NMI-safe ownership checks against the OAM shadow just DMA-published
; by the SDK. Explicit assembly avoids expensive C indexing in the blank window.
.section "buffer_ownership090" superfree
bossBufferFree:
 php
 rep #$30
 sep #$20
 lda.l vblank_flag
 bne boss096_active
 jmp.w buffer090_busy
boss096_active:
 rep #$30
 ldx #252
boss090_scan:
 sep #$20
 lda.l oamMemory+1,x
 cmp #224
 bcs boss090_next
 lda.l oamMemory+3,x
 and #12
 bne boss090_next
 lda.l oamMemory+3,x
 and #1
 rep #$20
 and #$00ff
 cmp 5,s
 bne boss090_next
 jmp.w boss096_busy
boss090_next:
 rep #$30
 txa
 clc
 adc #4
 tax
 cpx #300
 bne boss090_scan
 ldx #136
boss096_debris:
 sep #$20
 lda.l oamMemory+1,x
 cmp #224
 bcs boss096_next
 lda.l oamMemory+3,x
 and #12
 bne boss096_next
 lda.l oamMemory+3,x
 and #1
 rep #$20
 and #$00ff
 cmp 5,s
 bne boss096_next
 jmp.w boss096_busy
boss096_next:
 rep #$30
 inx
 inx
 inx
 inx
 cpx #152
 bne boss096_debris
 ; Require two video frames after first observing this bank unreferenced.
 rep #$30
 lda.l bossChunk
 bne buffer090_free
 lda.l bossUploadReady096
 beq boss096_arm
 lda.l videoFrames
 sec
 sbc.l bossUploadReady096
 bmi buffer090_busy
 bra buffer090_free
boss096_arm:
 lda.l videoFrames
 clc
 adc #2
 bne boss096_store
 inc a
boss096_store:
 sta.l bossUploadReady096
 bra buffer090_busy
boss096_busy:
 rep #$30
 lda #0
 sta.l bossUploadReady096
 bra buffer090_busy
buffer090_free:
 rep #$30
 lda #1
 sta.b tcc__r0
 plp
 rtl
buffer090_busy:
 rep #$30
 lda #0
 sta.b tcc__r0
 plp
 rtl

growthBufferFree:
 php
 rep #$30
 lda 5,s
 beq growth090_tall
 sep #$20
 lda.l oamMemory+229
 cmp #224
 bcs buffer090_free
 lda.l oamMemory+230
 and #128
 bra growth090_bank
growth090_tall:
 sep #$20
 lda.l oamMemory+229
 cmp #224
 bcs buffer090_free
 lda.l oamMemory+230
 and #8
growth090_bank:
 beq growth090_zero
 rep #$20
 lda #1
 bra growth090_compare
growth090_zero:
 rep #$20
 lda #0
growth090_compare:
 cmp 7,s
 beq buffer090_busy
 bra buffer090_free
.ends

; WRAM-only clock work follows all PPU uploads; never consumes their blanking budget.
.section "road_tick092" superfree
roadTick092:
 php
 rep #$30
 lda.l roadStopped
 bne road092_motion_done
 lda.l paused
 bne road092_motion_done
 lda.l roadY
 sec
 sbc #4
 and #1023
 sta.l roadY
 lda.l roadFrames
 inc a
 sta.l roadFrames
 and #15
 bne road092_motion_done
 lda.l roadFrames
 lsr a
 lsr a
 lsr a
 lsr a
 and #63
 tax
 sep #$20
 lda.l roadBends086,x
 rep #$20
 and #$00ff
 bit #$0080
 beq road092_positive
 ora #$ff00
road092_positive:
 sta.l roadBend
 txa
 asl a
 tax
 lda.l roadOffsets092,x
 sta.l roadCurveOffset
road092_motion_done:
 plp
 rtl
.ends

.section "boss_unpack096" superfree
unpackBoss096:
 php
 phb
 rep #$30
 lda 6,s
 sta.b tcc__r1
 lda 8,s
 sta.b tcc__r1h
 lda 10,s
 tax
 clc
 adc #6144
 sta.b tcc__r3

 sep #$20
 lda 12,s
 pha
 plb
 rep #$10
 ldy #0
unpack096_control:
 cpx.b tcc__r3
 beq unpack096_done
 lda [tcc__r1],y
 iny
 cmp #128
 bcs unpack096_repeat
 rep #$20
 and #$00ff
 inc a
 sta.b tcc__r4
 sep #$20
unpack096_literal:
 lda [tcc__r1],y
 iny
 sta.w $0000,x
 inx
 rep #$20
 dec.b tcc__r4
 sep #$20
 bne unpack096_literal
 bra unpack096_control
unpack096_repeat:
 rep #$20
 and #$007f
 clc
 adc #3
 sta.b tcc__r4
 sep #$20
 lda [tcc__r1],y
 iny
unpack096_fill:
 sta.w $0000,x
 inx
 rep #$20
 dec.b tcc__r4
 sep #$20
 bne unpack096_fill
 bra unpack096_control
unpack096_done:
 rep #$30
 plb
 plp
 rtl
.ends

.section "flash097" superfree
flashPublish097:
 php
 rep #$30
 lda.l boss
 bne flash097far0_6778
 jmp flash097exit
flash097far0_6778:
 lda.l state
 cmp #3
 beq flash097active
 cmp #4
 beq flash097far1_6887
 jmp flash097exit
flash097far1_6887:
flash097active:
 lda.l vblank_flag
 bne flash097far2_6982
 jmp flash097cached
flash097far2_6982:
 lda.l oamMemory+254
 and #$f1ff
 sta.l flashCache097+0
 lda.l oamMemory+258
 and #$f1ff
 sta.l flashCache097+2
 lda.l oamMemory+262
 and #$f1ff
 sta.l flashCache097+4
 lda.l oamMemory+266
 and #$f1ff
 sta.l flashCache097+6
 lda.l oamMemory+270
 and #$f1ff
 sta.l flashCache097+8
 lda.l oamMemory+274
 and #$f1ff
 sta.l flashCache097+10
 lda.l oamMemory+278
 and #$f1ff
 sta.l flashCache097+12
 lda.l oamMemory+282
 and #$f1ff
 sta.l flashCache097+14
 lda.l oamMemory+286
 and #$f1ff
 sta.l flashCache097+16
 lda.l oamMemory+290
 and #$f1ff
 sta.l flashCache097+18
 lda.l oamMemory+294
 and #$f1ff
 sta.l flashCache097+20
 lda.l oamMemory+298
 and #$f1ff
 sta.l flashCache097+22
 lda #1
 sta.l flashValid097
flash097cached:
 lda.l flashValid097
 bne flash097far0_7705
 jmp flash097exit
flash097far0_7705:
 lda #127
 sta.l flashAddress097
 ldx #0
flash097write:
 lda.l flashAddress097
 sta.l $2102
 lda.l flashCache097,x
 ora.l flashPalette097
 sep #$20
 sta.l $2104
 xba
 sta.l $2104
 rep #$20
 lda.l flashAddress097
 inc a
 inc a
 sta.l flashAddress097
 inx
 inx
 cpx #24
 bne flash097write
flash097exit:
 plp
 rtl
.ends
