.include "hdr.asm"
.section "water_sprite087" superfree priority 200
waterWave063:
 php
 phb
 sep #$20
 lda #$7e
 pha
 plb
 rep #$30
 lda 6,s
 cmp #4
 bcc +
 plb
 plp
 jml waterWaveReference087
+ asl a
 tax
 lda.l poolWX101,x
 sec
 sbc.l camera
 sta.b tcc__r1
 lda.l poolWY101,x
 sec
 sbc #10
 sta.b tcc__r2
 lda #1
 sta.l waterDraw087
 rep #$30
 lda 6,s
 clc
 adc #16
 sta.b tcc__r3
 asl a
 tax
 lda.l objectOffsets082,x
 tay
 lda.b tcc__r1
 clc
 adc #65516
 sta.b tcc__r4
 sep #$20
 sta.w oamMemory,y
 rep #$20
 lda.b tcc__r2
 clc
 adc #1
 sep #$20
 sta.w oamMemory+1,y
 lda #198
 sta.w oamMemory+2,y
 lda #63
 sta.w oamMemory+3,y
 rep #$20
 ldx.b tcc__r3
 sep #$20
 lda #1
 sta.l bodySeen085,x
 lda.l objectHigh082,x
 rep #$20
 and #255
 tay
 sep #$20
 lda.l objectPairClear082,x
 and.w oamMemory+512,y
 sta.b tcc__r0
 lda.b tcc__r4+1
 and #1
 beq +
 lda.l objectXMask082,x
 ora.b tcc__r0
 sta.b tcc__r0
+ lda.b tcc__r0
 sta.w oamMemory+512,y
 rep #$30
 lda 6,s
 asl a
 clc
 adc #26
 sta.b tcc__r3
 asl a
 tax
 lda.l objectOffsets082,x
 tay
 lda.b tcc__r1
 clc
 adc #65528
 sta.b tcc__r4
 sep #$20
 sta.w oamMemory,y
 rep #$20
 lda.b tcc__r2
 clc
 adc #65534
 sep #$20
 sta.w oamMemory+1,y
 lda #198
 sta.w oamMemory+2,y
 lda #63
 sta.w oamMemory+3,y
 rep #$20
 ldx.b tcc__r3
 sep #$20
 lda #1
 sta.l bodySeen085,x
 lda.l objectHigh082,x
 rep #$20
 and #255
 tay
 sep #$20
 lda.l objectPairClear082,x
 and.w oamMemory+512,y
 sta.b tcc__r0
 lda.b tcc__r4+1
 and #1
 beq +
 lda.l objectXMask082,x
 ora.b tcc__r0
 sta.b tcc__r0
+ lda.b tcc__r0
 sta.w oamMemory+512,y
 rep #$30
 lda 6,s
 asl a
 clc
 adc #27
 sta.b tcc__r3
 asl a
 tax
 lda.l objectOffsets082,x
 tay
 lda.b tcc__r1
 clc
 adc #4
 sta.b tcc__r4
 sep #$20
 sta.w oamMemory,y
 rep #$20
 lda.b tcc__r2
 clc
 adc #1
 sep #$20
 sta.w oamMemory+1,y
 lda #198
 sta.w oamMemory+2,y
 lda #127
 sta.w oamMemory+3,y
 rep #$20
 ldx.b tcc__r3
 sep #$20
 lda #1
 sta.l bodySeen085,x
 lda.l objectHigh082,x
 rep #$20
 and #255
 tay
 sep #$20
 lda.l objectPairClear082,x
 and.w oamMemory+512,y
 sta.b tcc__r0
 lda.b tcc__r4+1
 and #1
 beq +
 lda.l objectXMask082,x
 ora.b tcc__r0
 sta.b tcc__r0
+ lda.b tcc__r0
 sta.w oamMemory+512,y
 rep #$30
 plb
 plp
 rtl
.ends
