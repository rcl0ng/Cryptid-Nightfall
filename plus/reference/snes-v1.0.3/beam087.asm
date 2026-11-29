.include "hdr.asm"
.section "beam_renderer087" superfree priority 200
beamDraw097:
 php
 phb
 sep #$20
 lda #$7e
 pha
 plb
 rep #$30
 lda.l targetClock097
 cmp #85
 bcc +
 jmp beam087_fallback
+ asl a
 tax
 lda.l beamSweep087,x
 sta.l beamX097
 sec
 sbc.l bx
 sec
 sbc #16
 stz.b tcc__r2
 bpl +
 eor #$ffff
 inc a
 inc.b tcc__r2
+ cmp #321
 bcc +
 jmp beam087_fallback
+ asl a
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r1
 lda #192
 sec
 sbc.l by
 stz.b tcc__r4
 bpl +
 eor #$ffff
 inc a
 inc.b tcc__r4
+ cmp #321
 bcc +
 jmp beam087_fallback
+ asl a
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r3
 lda.l bx
 clc
 adc #8
 sta.b tcc__r5
 lda.l by
 clc
 adc #16
 sta.b tcc__r9
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+0,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w oamMemory+228
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+0,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w oamMemory+229
 rep #$20
 lda #16064
 sta.w oamMemory+230
 sep #$20
 lda #1
 sta.w bodySeen085+48
 lda.w oamMemory+526
 and #243
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #4
 bra ++
+ lda.b tcc__r0
++ sta.w oamMemory+526
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+2,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w oamMemory+232
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+2,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w oamMemory+233
 rep #$20
 lda #32448
 sta.w oamMemory+234
 sep #$20
 lda #1
 sta.w bodySeen085+49
 lda.w oamMemory+526
 and #207
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #16
 bra ++
+ lda.b tcc__r0
++ sta.w oamMemory+526
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+4,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w oamMemory+236
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+4,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w oamMemory+237
 rep #$20
 lda #16064
 sta.w oamMemory+238
 sep #$20
 lda #1
 sta.w bodySeen085+50
 lda.w oamMemory+526
 and #63
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #64
 bra ++
+ lda.b tcc__r0
++ sta.w oamMemory+526
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+6,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w oamMemory+240
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+6,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w oamMemory+241
 rep #$20
 lda #32448
 sta.w oamMemory+242
 sep #$20
 lda #1
 sta.w bodySeen085+51
 lda.w oamMemory+527
 and #252
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #1
 bra ++
+ lda.b tcc__r0
++ sta.w oamMemory+527
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+8,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w oamMemory+244
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+8,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w oamMemory+245
 rep #$20
 lda #16064
 sta.w oamMemory+246
 sep #$20
 lda #1
 sta.w bodySeen085+52
 lda.w oamMemory+527
 and #243
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #4
 bra ++
+ lda.b tcc__r0
++ sta.w oamMemory+527
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+10,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w oamMemory+248
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+10,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w oamMemory+249
 rep #$20
 lda #32448
 sta.w oamMemory+250
 sep #$20
 lda #1
 sta.w bodySeen085+53
 lda.w oamMemory+527
 and #207
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #16
 bra ++
+ lda.b tcc__r0
++ sta.w oamMemory+527
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+12,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w oamMemory+184
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+12,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w oamMemory+185
 rep #$20
 lda #16064
 sta.w oamMemory+186
 sep #$20
 lda #1
 sta.w bodySeen085+26
 lda.w oamMemory+523
 and #207
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #16
 bra ++
+ lda.b tcc__r0
++ sta.w oamMemory+523
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+14,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w oamMemory+188
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+14,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w oamMemory+189
 rep #$20
 lda #32448
 sta.w oamMemory+190
 sep #$20
 lda #1
 sta.w bodySeen085+27
 lda.w oamMemory+523
 and #63
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #64
 bra ++
+ lda.b tcc__r0
++ sta.w oamMemory+523
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+16,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w oamMemory+192
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+16,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w oamMemory+193
 rep #$20
 lda #16064
 sta.w oamMemory+194
 sep #$20
 lda #1
 sta.w bodySeen085+28
 lda.w oamMemory+524
 and #252
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #1
 bra ++
+ lda.b tcc__r0
++ sta.w oamMemory+524
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+18,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w oamMemory+196
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+18,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w oamMemory+197
 rep #$20
 lda #32448
 sta.w oamMemory+198
 sep #$20
 lda #1
 sta.w bodySeen085+29
 lda.w oamMemory+524
 and #243
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #4
 bra ++
+ lda.b tcc__r0
++ sta.w oamMemory+524
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+20,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w oamMemory+24
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+20,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w oamMemory+25
 rep #$20
 lda #16064
 sta.w oamMemory+26
 sep #$20
 lda #1
 sta.w bodySeen085+30
 lda.w oamMemory+513
 and #207
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #16
 bra ++
+ lda.b tcc__r0
++ sta.w oamMemory+513
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+22,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w oamMemory+28
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+22,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w oamMemory+29
 rep #$20
 lda #32448
 sta.w oamMemory+30
 sep #$20
 lda #1
 sta.w bodySeen085+31
 lda.w oamMemory+513
 and #63
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #64
 bra ++
+ lda.b tcc__r0
++ sta.w oamMemory+513
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+24,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w oamMemory+480
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+24,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w oamMemory+481
 rep #$20
 lda #16064
 sta.w oamMemory+482
 sep #$20
 lda #1
 sta.w bodySeen085+16
 lda.w oamMemory+542
 and #252
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #1
 bra ++
+ lda.b tcc__r0
++ sta.w oamMemory+542
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+26,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w oamMemory+484
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+26,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w oamMemory+485
 rep #$20
 lda #32448
 sta.w oamMemory+486
 sep #$20
 lda #1
 sta.w bodySeen085+17
 lda.w oamMemory+542
 and #243
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #4
 bra ++
+ lda.b tcc__r0
++ sta.w oamMemory+542
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+28,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w oamMemory+488
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+28,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w oamMemory+489
 rep #$20
 lda #16064
 sta.w oamMemory+490
 sep #$20
 lda #1
 sta.w bodySeen085+18
 lda.w oamMemory+542
 and #207
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #16
 bra ++
+ lda.b tcc__r0
++ sta.w oamMemory+542
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+30,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w oamMemory+492
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+30,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w oamMemory+493
 rep #$20
 lda #32448
 sta.w oamMemory+494
 sep #$20
 lda #1
 sta.w bodySeen085+19
 lda.w oamMemory+542
 and #63
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #64
 bra ++
+ lda.b tcc__r0
++ sta.w oamMemory+542
 rep #$30
 plb
 plp
 rtl
beam087_fallback:
 plb
 plp
 jml beamDrawReference087
beamSweep087:
 .dw -16,-13,-10,-6,-3,1,4,8,11,14,18,21,25,28,32,35,38,42,45,49,52,56,59,62,66,69,73,76,80,83,86,90,93,97,100,104,107,110,114,117,121,124,128,131,134,138,141,145,148,152,155,158,162,165,169,172,176,179,182,186,189,193,196,200,203,206,210,213,217,220,224,227,230,234,237,241,244,248,251,254,258,261,265,268,272
.ends
.section "beam_project087" superfree priority 200
beamProject087: .incbin "assets/beamProject087.bin"
.ends

.section "beam_shadow087" superfree priority 200
beamShadowDraw087:
 php
 phb
 sep #$20
 lda #$7e
 pha
 plb
 rep #$30
 lda.l beamVisualClock087
 cmp #85
 bcc +
 jmp beamShadowFallback087
+ asl a
 tax
 lda.l beamSweep087,x
 sta.l beamVisualX087
 sec
 sbc.l bx
 sec
 sbc #16
 stz.b tcc__r2
 bpl +
 eor #$ffff
 inc a
 inc.b tcc__r2
+ cmp #321
 bcc +
 jmp beamShadowFallback087
+ asl a
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r1
 lda #192
 sec
 sbc.l by
 stz.b tcc__r4
 bpl +
 eor #$ffff
 inc a
 inc.b tcc__r4
+ cmp #321
 bcc +
 jmp beamShadowFallback087
+ asl a
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r3
 lda.l bx
 clc
 adc #8
 sta.b tcc__r5
 lda.l by
 clc
 adc #16
 sta.b tcc__r9
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+0,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w beamShadow087+228
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+0,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w beamShadow087+229
 rep #$20
 lda #16064
 sta.w beamShadow087+230
 sep #$20
 lda.w beamShadow087+526
 and #243
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #4
 bra ++
+ lda.b tcc__r0
++ sta.w beamShadow087+526
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+2,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w beamShadow087+232
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+2,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w beamShadow087+233
 rep #$20
 lda #32448
 sta.w beamShadow087+234
 sep #$20
 lda.w beamShadow087+526
 and #207
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #16
 bra ++
+ lda.b tcc__r0
++ sta.w beamShadow087+526
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+4,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w beamShadow087+236
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+4,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w beamShadow087+237
 rep #$20
 lda #16064
 sta.w beamShadow087+238
 sep #$20
 lda.w beamShadow087+526
 and #63
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #64
 bra ++
+ lda.b tcc__r0
++ sta.w beamShadow087+526
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+6,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w beamShadow087+240
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+6,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w beamShadow087+241
 rep #$20
 lda #32448
 sta.w beamShadow087+242
 sep #$20
 lda.w beamShadow087+527
 and #252
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #1
 bra ++
+ lda.b tcc__r0
++ sta.w beamShadow087+527
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+8,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w beamShadow087+244
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+8,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w beamShadow087+245
 rep #$20
 lda #16064
 sta.w beamShadow087+246
 sep #$20
 lda.w beamShadow087+527
 and #243
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #4
 bra ++
+ lda.b tcc__r0
++ sta.w beamShadow087+527
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+10,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w beamShadow087+248
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+10,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w beamShadow087+249
 rep #$20
 lda #32448
 sta.w beamShadow087+250
 sep #$20
 lda.w beamShadow087+527
 and #207
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #16
 bra ++
+ lda.b tcc__r0
++ sta.w beamShadow087+527
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+12,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w beamShadow087+184
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+12,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w beamShadow087+185
 rep #$20
 lda #16064
 sta.w beamShadow087+186
 sep #$20
 lda.w beamShadow087+523
 and #207
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #16
 bra ++
+ lda.b tcc__r0
++ sta.w beamShadow087+523
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+14,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w beamShadow087+188
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+14,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w beamShadow087+189
 rep #$20
 lda #32448
 sta.w beamShadow087+190
 sep #$20
 lda.w beamShadow087+523
 and #63
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #64
 bra ++
+ lda.b tcc__r0
++ sta.w beamShadow087+523
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+16,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w beamShadow087+192
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+16,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w beamShadow087+193
 rep #$20
 lda #16064
 sta.w beamShadow087+194
 sep #$20
 lda.w beamShadow087+524
 and #252
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #1
 bra ++
+ lda.b tcc__r0
++ sta.w beamShadow087+524
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+18,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w beamShadow087+196
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+18,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w beamShadow087+197
 rep #$20
 lda #32448
 sta.w beamShadow087+198
 sep #$20
 lda.w beamShadow087+524
 and #243
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #4
 bra ++
+ lda.b tcc__r0
++ sta.w beamShadow087+524
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+20,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w beamShadow087+24
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+20,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w beamShadow087+25
 rep #$20
 lda #16064
 sta.w beamShadow087+26
 sep #$20
 lda.w beamShadow087+513
 and #207
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #16
 bra ++
+ lda.b tcc__r0
++ sta.w beamShadow087+513
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+22,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w beamShadow087+28
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+22,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w beamShadow087+29
 rep #$20
 lda #32448
 sta.w beamShadow087+30
 sep #$20
 lda.w beamShadow087+513
 and #63
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #64
 bra ++
+ lda.b tcc__r0
++ sta.w beamShadow087+513
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+24,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w beamShadow087+480
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+24,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w beamShadow087+481
 rep #$20
 lda #16064
 sta.w beamShadow087+482
 sep #$20
 lda.w beamShadow087+542
 and #252
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #1
 bra ++
+ lda.b tcc__r0
++ sta.w beamShadow087+542
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+26,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w beamShadow087+484
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+26,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w beamShadow087+485
 rep #$20
 lda #32448
 sta.w beamShadow087+486
 sep #$20
 lda.w beamShadow087+542
 and #243
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #4
 bra ++
+ lda.b tcc__r0
++ sta.w beamShadow087+542
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+28,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w beamShadow087+488
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+28,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w beamShadow087+489
 rep #$20
 lda #16064
 sta.w beamShadow087+490
 sep #$20
 lda.w beamShadow087+542
 and #207
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #16
 bra ++
+ lda.b tcc__r0
++ sta.w beamShadow087+542
 rep #$30
 ldx.b tcc__r1
 lda.l beamProject087+30,x
 sta.b tcc__r10
 lda.b tcc__r2
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r5
 sta.b tcc__r10
 sep #$20
 sta.w beamShadow087+492
 lda.b tcc__r10+1
 sta.b tcc__r0+1
 rep #$30
 ldx.b tcc__r3
 lda.l beamProject087+30,x
 sta.b tcc__r10
 lda.b tcc__r4
 beq +
 lda.b tcc__r10
 eor #$ffff
 inc a
 bra ++
+ lda.b tcc__r10
++ clc
 adc.b tcc__r9
 sep #$20
 sta.w beamShadow087+493
 rep #$20
 lda #32448
 sta.w beamShadow087+494
 sep #$20
 lda.w beamShadow087+542
 and #63
 sta.b tcc__r0
 lda.b tcc__r0+1
 and #1
 beq +
 lda.b tcc__r0
 ora #64
 bra ++
+ lda.b tcc__r0
++ sta.w beamShadow087+542
 rep #$30
 plb
 plp
 rtl
beamShadowFallback087:
 plb
 plp
 rtl
.ends

.section "beam_oam_commit087" superfree priority 200
beamShadowLatch087:
 php
 rep #$30
 lda.l oamMemory+512
 sta.l beamShadow087+512
 lda.l oamMemory+514
 sta.l beamShadow087+514
 lda.l oamMemory+516
 sta.l beamShadow087+516
 lda.l oamMemory+518
 sta.l beamShadow087+518
 lda.l oamMemory+520
 sta.l beamShadow087+520
 lda.l oamMemory+522
 sta.l beamShadow087+522
 lda.l oamMemory+524
 sta.l beamShadow087+524
 lda.l oamMemory+526
 sta.l beamShadow087+526
 lda.l oamMemory+528
 sta.l beamShadow087+528
 lda.l oamMemory+530
 sta.l beamShadow087+530
 lda.l oamMemory+532
 sta.l beamShadow087+532
 lda.l oamMemory+534
 sta.l beamShadow087+534
 lda.l oamMemory+536
 sta.l beamShadow087+536
 lda.l oamMemory+538
 sta.l beamShadow087+538
 lda.l oamMemory+540
 sta.l beamShadow087+540
 lda.l oamMemory+542
 sta.l beamShadow087+542
 plp
 rtl
beamOamCommit087:
 php
 rep #$30
 lda #$0400
 sta.l $4370
 sep #$20
 lda #:beamShadow087
 sta.l $4374
 rep #$20
 lda #12
 sta.l $2102
 lda #beamShadow087+24
 sta.l $4372
 lda #8
 sta.l $4375
 sep #$20
 lda #$80
 sta.l $420b
 rep #$20
 lda #92
 sta.l $2102
 lda #beamShadow087+184
 sta.l $4372
 lda #16
 sta.l $4375
 sep #$20
 lda #$80
 sta.l $420b
 rep #$20
 lda #114
 sta.l $2102
 lda #beamShadow087+228
 sta.l $4372
 lda #24
 sta.l $4375
 sep #$20
 lda #$80
 sta.l $420b
 rep #$20
 lda #240
 sta.l $2102
 lda #beamShadow087+480
 sta.l $4372
 lda #16
 sta.l $4375
 sep #$20
 lda #$80
 sta.l $420b
 rep #$20
 lda #256
 sta.l $2102
 lda #beamShadow087+512
 sta.l $4372
 lda #32
 sta.l $4375
 sep #$20
 lda #$80
 sta.l $420b
 rep #$20
 plp
 rtl
.ends
