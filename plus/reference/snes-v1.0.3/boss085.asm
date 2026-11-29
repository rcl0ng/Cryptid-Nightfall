.include "hdr.asm"
.BASE $00
.ramsection "boss085_cache" bank 0 slot 1
bossLastBuffer085 dsb 2
bossLastLeft085 dsb 2
bossLastTop085 dsb 2
.ends
.BASE $80
.section "boss_oam085" superfree priority 200
bossBody085:
 php
 phb
 sep #$20
 lda #$7e
 pha
 plb
 rep #$30
 lda 10,s
 cmp.w bossLastBuffer085
 bne boss085_full_jump
 lda 6,s
 cmp #160
 bcs boss085_full_jump
 lda 8,s
 cmp #160
 bcs boss085_full_jump
 lda.w bossLastLeft085
 cmp #160
 bcs boss085_full_jump
 lda.w bossLastTop085
 cmp #160
 bcs boss085_full_jump
 bra boss085_cached
boss085_full_jump:
 jmp boss085_full
boss085_cached:
 lda 6,s
 sta.w bossLastLeft085
 lda 8,s
 sta.w bossLastTop085
 lda #$0101
 sta.w bodySeen085+0
 sta.w bodySeen085+2
 sta.w bodySeen085+4
 sta.w bodySeen085+6
 sta.w bodySeen085+8
 sta.w bodySeen085+10
 sep #$20
 lda 6,s
 sta.w oamMemory+252
 sta.w oamMemory+268
 sta.w oamMemory+284
 clc
 adc #32
 sta.w oamMemory+256
 sta.w oamMemory+272
 sta.w oamMemory+288
 clc
 adc #32
 sta.w oamMemory+260
 sta.w oamMemory+276
 sta.w oamMemory+292
 clc
 adc #32
 sta.w oamMemory+264
 sta.w oamMemory+280
 sta.w oamMemory+296
 lda 8,s
 sta.w oamMemory+253
 sta.w oamMemory+257
 sta.w oamMemory+261
 sta.w oamMemory+265
 clc
 adc #32
 sta.w oamMemory+269
 sta.w oamMemory+273
 sta.w oamMemory+277
 sta.w oamMemory+281
 clc
 adc #32
 sta.w oamMemory+285
 sta.w oamMemory+289
 sta.w oamMemory+293
 sta.w oamMemory+297
 plb
 plp
 rtl
boss085_full:
 rep #$30
 lda 10,s
 sta.w bossLastBuffer085
 and #1
 ora #32
 sta.b tcc__r2
 lda 6,s
 sta.w bossLastLeft085
 lda 8,s
 sta.w bossLastTop085
 rep #$30
 lda 8,s
 clc
 adc #0
 sta.b tcc__r4
 bmi boss085_negative0
 cmp #224
 bcc boss085_row0
 jmp boss085_nextrow0
boss085_negative0:
 cmp #$ffe1
 bcs boss085_row0
 jmp boss085_nextrow0
boss085_row0:
 rep #$30
 lda 6,s
 clc
 adc #0
 sta.b tcc__r3
 sep #$20
 sta.w oamMemory+252
 lda.b tcc__r4
 sta.w oamMemory+253
 lda #0
 sta.w oamMemory+254
 lda.b tcc__r2
 sta.w oamMemory+255
 lda.w oamMemory+527
 and #63
 ora #128
 sta.b tcc__r0
 lda.b tcc__r3+1
 and #1
 beq +
 lda.b tcc__r0
 ora #64
 sta.b tcc__r0
+ lda.b tcc__r0
 sta.w oamMemory+527
 lda #1
 sta.w bodySeen085+0
 rep #$30
 lda 6,s
 clc
 adc #32
 sta.b tcc__r3
 sep #$20
 sta.w oamMemory+256
 lda.b tcc__r4
 sta.w oamMemory+257
 lda #4
 sta.w oamMemory+258
 lda.b tcc__r2
 sta.w oamMemory+259
 lda.w oamMemory+528
 and #252
 ora #2
 sta.b tcc__r0
 lda.b tcc__r3+1
 and #1
 beq +
 lda.b tcc__r0
 ora #1
 sta.b tcc__r0
+ lda.b tcc__r0
 sta.w oamMemory+528
 lda #1
 sta.w bodySeen085+1
 rep #$30
 lda 6,s
 clc
 adc #64
 sta.b tcc__r3
 sep #$20
 sta.w oamMemory+260
 lda.b tcc__r4
 sta.w oamMemory+261
 lda #8
 sta.w oamMemory+262
 lda.b tcc__r2
 sta.w oamMemory+263
 lda.w oamMemory+528
 and #243
 ora #8
 sta.b tcc__r0
 lda.b tcc__r3+1
 and #1
 beq +
 lda.b tcc__r0
 ora #4
 sta.b tcc__r0
+ lda.b tcc__r0
 sta.w oamMemory+528
 lda #1
 sta.w bodySeen085+2
 rep #$30
 lda 6,s
 clc
 adc #96
 sta.b tcc__r3
 sep #$20
 sta.w oamMemory+264
 lda.b tcc__r4
 sta.w oamMemory+265
 lda #12
 sta.w oamMemory+266
 lda.b tcc__r2
 sta.w oamMemory+267
 lda.w oamMemory+528
 and #207
 ora #32
 sta.b tcc__r0
 lda.b tcc__r3+1
 and #1
 beq +
 lda.b tcc__r0
 ora #16
 sta.b tcc__r0
+ lda.b tcc__r0
 sta.w oamMemory+528
 lda #1
 sta.w bodySeen085+3
boss085_nextrow0:
 rep #$30
 lda 8,s
 clc
 adc #32
 sta.b tcc__r4
 bmi boss085_negative1
 cmp #224
 bcc boss085_row1
 jmp boss085_nextrow1
boss085_negative1:
 cmp #$ffe1
 bcs boss085_row1
 jmp boss085_nextrow1
boss085_row1:
 rep #$30
 lda 6,s
 clc
 adc #0
 sta.b tcc__r3
 sep #$20
 sta.w oamMemory+268
 lda.b tcc__r4
 sta.w oamMemory+269
 lda #64
 sta.w oamMemory+270
 lda.b tcc__r2
 sta.w oamMemory+271
 lda.w oamMemory+528
 and #63
 ora #128
 sta.b tcc__r0
 lda.b tcc__r3+1
 and #1
 beq +
 lda.b tcc__r0
 ora #64
 sta.b tcc__r0
+ lda.b tcc__r0
 sta.w oamMemory+528
 lda #1
 sta.w bodySeen085+4
 rep #$30
 lda 6,s
 clc
 adc #32
 sta.b tcc__r3
 sep #$20
 sta.w oamMemory+272
 lda.b tcc__r4
 sta.w oamMemory+273
 lda #68
 sta.w oamMemory+274
 lda.b tcc__r2
 sta.w oamMemory+275
 lda.w oamMemory+529
 and #252
 ora #2
 sta.b tcc__r0
 lda.b tcc__r3+1
 and #1
 beq +
 lda.b tcc__r0
 ora #1
 sta.b tcc__r0
+ lda.b tcc__r0
 sta.w oamMemory+529
 lda #1
 sta.w bodySeen085+5
 rep #$30
 lda 6,s
 clc
 adc #64
 sta.b tcc__r3
 sep #$20
 sta.w oamMemory+276
 lda.b tcc__r4
 sta.w oamMemory+277
 lda #72
 sta.w oamMemory+278
 lda.b tcc__r2
 sta.w oamMemory+279
 lda.w oamMemory+529
 and #243
 ora #8
 sta.b tcc__r0
 lda.b tcc__r3+1
 and #1
 beq +
 lda.b tcc__r0
 ora #4
 sta.b tcc__r0
+ lda.b tcc__r0
 sta.w oamMemory+529
 lda #1
 sta.w bodySeen085+6
 rep #$30
 lda 6,s
 clc
 adc #96
 sta.b tcc__r3
 sep #$20
 sta.w oamMemory+280
 lda.b tcc__r4
 sta.w oamMemory+281
 lda #76
 sta.w oamMemory+282
 lda.b tcc__r2
 sta.w oamMemory+283
 lda.w oamMemory+529
 and #207
 ora #32
 sta.b tcc__r0
 lda.b tcc__r3+1
 and #1
 beq +
 lda.b tcc__r0
 ora #16
 sta.b tcc__r0
+ lda.b tcc__r0
 sta.w oamMemory+529
 lda #1
 sta.w bodySeen085+7
boss085_nextrow1:
 rep #$30
 lda 8,s
 clc
 adc #64
 sta.b tcc__r4
 bmi boss085_negative2
 cmp #224
 bcc boss085_row2
 jmp boss085_nextrow2
boss085_negative2:
 cmp #$ffe1
 bcs boss085_row2
 jmp boss085_nextrow2
boss085_row2:
 rep #$30
 lda 6,s
 clc
 adc #0
 sta.b tcc__r3
 sep #$20
 sta.w oamMemory+284
 lda.b tcc__r4
 sta.w oamMemory+285
 lda #128
 sta.w oamMemory+286
 lda.b tcc__r2
 sta.w oamMemory+287
 lda.w oamMemory+529
 and #63
 ora #128
 sta.b tcc__r0
 lda.b tcc__r3+1
 and #1
 beq +
 lda.b tcc__r0
 ora #64
 sta.b tcc__r0
+ lda.b tcc__r0
 sta.w oamMemory+529
 lda #1
 sta.w bodySeen085+8
 rep #$30
 lda 6,s
 clc
 adc #32
 sta.b tcc__r3
 sep #$20
 sta.w oamMemory+288
 lda.b tcc__r4
 sta.w oamMemory+289
 lda #132
 sta.w oamMemory+290
 lda.b tcc__r2
 sta.w oamMemory+291
 lda.w oamMemory+530
 and #252
 ora #2
 sta.b tcc__r0
 lda.b tcc__r3+1
 and #1
 beq +
 lda.b tcc__r0
 ora #1
 sta.b tcc__r0
+ lda.b tcc__r0
 sta.w oamMemory+530
 lda #1
 sta.w bodySeen085+9
 rep #$30
 lda 6,s
 clc
 adc #64
 sta.b tcc__r3
 sep #$20
 sta.w oamMemory+292
 lda.b tcc__r4
 sta.w oamMemory+293
 lda #136
 sta.w oamMemory+294
 lda.b tcc__r2
 sta.w oamMemory+295
 lda.w oamMemory+530
 and #243
 ora #8
 sta.b tcc__r0
 lda.b tcc__r3+1
 and #1
 beq +
 lda.b tcc__r0
 ora #4
 sta.b tcc__r0
+ lda.b tcc__r0
 sta.w oamMemory+530
 lda #1
 sta.w bodySeen085+10
 rep #$30
 lda 6,s
 clc
 adc #96
 sta.b tcc__r3
 sep #$20
 sta.w oamMemory+296
 lda.b tcc__r4
 sta.w oamMemory+297
 lda #140
 sta.w oamMemory+298
 lda.b tcc__r2
 sta.w oamMemory+299
 lda.w oamMemory+530
 and #207
 ora #32
 sta.b tcc__r0
 lda.b tcc__r3+1
 and #1
 beq +
 lda.b tcc__r0
 ora #16
 sta.b tcc__r0
+ lda.b tcc__r0
 sta.w oamMemory+530
 lda #1
 sta.w bodySeen085+11
boss085_nextrow2:
 rep #$30
 plb
 plp
 rtl
.ends
