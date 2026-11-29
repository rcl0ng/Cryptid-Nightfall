.include "hdr.asm"
; PVSnesLib/tcc ABI: 16-bit arguments begin at 5,s after PHP.
; Char arguments occupy one byte. All routines preserve processor flags.
.section "native_sprite082" superfree priority 200
setObject:
 php
 phb
 sep #$20
 lda #$7e
 pha
 plb
 rep #$30
 lda 6,s
 lsr a
 tax
 lda.l objectOffsets082,x
 tay
 sep #$20
 lda 8,s
 sta.w oamMemory,y
 lda 10,s
 sta.w oamMemory+1,y
 lda 18,s
 sta.w oamMemory+2,y
 lda 20,s
 and #7
 asl a
 sta.b tcc__r0
 lda 19,s
 and #1
 ora.b tcc__r0
 sta.b tcc__r0
 lda 12,s
 and #3
 asl a
 asl a
 asl a
 asl a
 ora.b tcc__r0
 sta.b tcc__r0
 lda 14,s
 beq object082_noh
 lda.b tcc__r0
 ora #64
 sta.b tcc__r0
object082_noh:
 lda 16,s
 beq object082_nov
 lda.b tcc__r0
 ora #128
 sta.b tcc__r0
object082_nov:
 lda.b tcc__r0
 sta.w oamMemory+3,y
 rep #$20
 lda 6,s
 lsr a
 lsr a
 tax
 sep #$20
 lda.l objectHigh082,x
 rep #$20
 and #255
 tay
 sep #$20
 lda.l objectXMask082,x
 eor #255
 and.w oamMemory+512,y
 sta.b tcc__r0
 lda 9,s
 and #1
 beq object082_xlow
 lda.l objectXMask082,x
 ora.b tcc__r0
 bra object082_xwrite
object082_xlow:
 lda.b tcc__r0
object082_xwrite:
 sta.w oamMemory+512,y
 plb
 plp
 rtl

mappedEx:
 php
 phb
 sep #$20
 lda #$7e
 pha
 plb
 rep #$30
 lda 6,s
 lsr a
 lsr a
 tax
 sep #$20
 lda 9,s
 bne +
 lda #1
 sta.l bodySeen085,x
+ lda.l objectHigh082,x
 rep #$20
 and #255
 tay
 sep #$20
 lda.l objectPairClear082,x
 and.w oamMemory+512,y
 sta.b tcc__r0
 lda 8,s
 beq mapped082_small
 lda.l objectSizeMask082,x
 ora.b tcc__r0
 sta.b tcc__r0
mapped082_small:
 lda 9,s
 beq mapped082_show
 lda.l objectXMask082,x
 ora.b tcc__r0
 sta.b tcc__r0
 rep #$20
 txa
 asl a
 tax
 lda.l objectOffsets082,x
 tax
 lda #$f001
 sta.l oamMemory,x
 sep #$20
mapped082_show:
 lda.b tcc__r0
 sta.w oamMemory+512,y
 plb
 plp
 rtl

mappedVisible:
 php
 phb
 sep #$20
 lda #$7e
 pha
 plb
 rep #$30
 lda 6,s
 lsr a
 lsr a
 tax
 sep #$20
 lda.l objectHigh082,x
 rep #$20
 and #255
 tay
 sep #$20
 lda.l objectXMask082,x
 eor #255
 and.w oamMemory+512,y
 sta.b tcc__r0
 lda 8,s
 beq visible082_show
 lda.l objectXMask082,x
 ora.b tcc__r0
 sta.b tcc__r0
 rep #$20
 txa
 asl a
 tax
 lda.l objectOffsets082,x
 tax
 lda #$f001
 sta.l oamMemory,x
 sep #$20
visible082_show:
 lda.b tcc__r0
 sta.w oamMemory+512,y
 plb
 plp
 rtl

putMap:
 php
 rep #$30
 lda 5,s
 cmp #32
 bcs map082_done
 asl a
 sta.b tcc__r0
 lda 7,s
 cmp #28
 bcs map082_done
 asl a
 asl a
 asl a
 asl a
 asl a
 asl a
 clc
 adc.b tcc__r0
 tax
 lda 9,s
 cmp.l scr_txt_font_map,x
 beq map082_done
 sta.l scr_txt_font_map,x
 jsl arenaHudCell102
 sep #$20
 lda #1
 sta.l scr_txt_dirty
map082_done:
 plp
 rtl

budgetOne:
 php
 phb
 sep #$20
 lda #$7e
 pha
 plb
 rep #$30
 lda 6,s
 tax
 sep #$20
 lda.l spriteSeen,x
 beq +
 jmp budget082_done_near
+
 lda #1
 sta.l spriteSeen,x
 rep #$20
 txa
 asl a
 tax
 lda.l objectOffsets082,x
 tay
 sep #$20
 lda.w oamMemory+1,y
 cmp #224
 bcc +
 jmp budget082_done_near
+
 rep #$20
 and #255
 sta.b tcc__r2
 lda 6,s
 tax
 sep #$20
 lda.l objectHigh082,x
 rep #$20
 and #255
 tax
 sep #$20
 lda.l oamMemory+512,x
 sta.b tcc__r0
 rep #$20
 lda 6,s
 tax
 sep #$20
 lda.l objectSizeMask082,x
 and.b tcc__r0
 beq budget082_small
 lda #4
 bra budget082_size
budget082_small:
 lda #2
budget082_size:
 rep #$20
 and #255
 sta.b tcc__r4
 asl a
 asl a
 asl a
 dec a
 clc
 adc.b tcc__r2
 lsr a
 lsr a
 lsr a
 cmp #28
 bcc budget082_bottom
 lda #27
budget082_bottom:
 sta.b tcc__r3
 lda.b tcc__r2
 lsr a
 lsr a
 lsr a
 sta.b tcc__r2
 sep #$20
 lda.l objectXMask082,x
 and.b tcc__r0
 beq budget082_check
 lda.w oamMemory,y
 sta.b tcc__r0
 rep #$20
 lda.b tcc__r4
 asl a
 asl a
 asl a
 eor #$ffff
 inc a
 and #255
 sep #$20
 cmp.b tcc__r0
 bcc +
 jmp budget082_done_near
+
budget082_check:
 rep #$30
 ldx.b tcc__r2
 bra budget082_checkloop
budget082_done_near:
 plb
 plp
 rtl
budget082_checkloop:
 sep #$20
 lda.l tileBudget,x
 clc
 adc.b tcc__r4
 cmp #35
 bcc +
 jmp budget082_cull
+
 lda.l objectBudget,x
 cmp #32
 bcc +
 jmp budget082_cull
+
 rep #$20
 inx
 cpx.b tcc__r3
 bcc budget082_checkloop
 beq budget082_checkloop
 ldx.b tcc__r2
budget082_commit:
 sep #$20
 lda.l tileBudget,x
 clc
 adc.b tcc__r4
 sta.l tileBudget,x
 rep #$20
 and #255
 cmp.l maxLineTiles
 bcc budget082_objects
 sta.l maxLineTiles
budget082_objects:
 sep #$20
 lda.l objectBudget,x
 inc a
 sta.l objectBudget,x
 rep #$20
 and #255
 cmp.l maxLineObjects
 bcc budget082_next
 sta.l maxLineObjects
budget082_next:
 inx
 cpx.b tcc__r3
 bcc budget082_commit
 beq budget082_commit
 plb
 plp
 rtl
budget082_cull:
 rep #$30
 ; Hide the rejected object directly; leave its stale size harmless offscreen.
 lda #$f001
 sta.w oamMemory,y
 lda.l spriteCulled
 inc a
 sta.l spriteCulled
 lda 6,s
 cmp #32
 bcc budget082_done
 cmp #38
 bcs budget082_done
 sec
 sbc #32
 sta.b tcc__r0
 asl a
 asl a
 clc
 adc.b tcc__r0
 asl a
 tax
 lda #0
 sta.l bolts+6,x
budget082_done:
 plb
 plp
 rtl
.ends

.section "sprite_tables082" superfree priority 200
objectOffsets082:
 .dw 252,256,260,264,268,272,276,280,284,288,292,296,300,304,308,312,480,484,488,492,496,500,504,508,0,4,184,188,192,196,24,28,40,44,48,52,56,60,324,328,136,140,144,20,316,320,32,36,228,232,236,240,244,248,8,12,16,148,332,336,200,340,344,348,352,356,360,364,368,372,376,380,384,388,392,396,400,404,408,412,416,420,424,428,432,436,440,444,448,452,204,208,212,216,220,224,64,68,72,76,80,84,88,92,96,100,104,108,112,116,120,124,128,132,456,460,464,468,472,476,152,156,160,164,168,172,176,180
objectHigh082:
 .db 15,16,16,16,16,17,17,17,17,18,18,18,18,19,19,19,30,30,30,30,31,31,31,31,0,0,11,11,12,12,1,1,2,2,3,3,3,3,20,20,8,8,9,1,19,20,2,2,14,14,14,15,15,15,0,0,1,9,20,21,12,21,21,21,22,22,22,22,23,23,23,23,24,24,24,24,25,25,25,25,26,26,26,26,27,27,27,27,28,28,12,13,13,13,13,14,4,4,4,4,5,5,5,5,6,6,6,6,7,7,7,7,8,8,28,28,29,29,29,29,9,9,10,10,10,10,11,11
objectXMask082:
 .db 64,1,4,16,64,1,4,16,64,1,4,16,64,1,4,16,1,4,16,64,1,4,16,64,1,4,16,64,1,4,16,64,16,64,1,4,16,64,4,16,16,64,1,4,64,1,1,4,4,16,64,1,4,16,16,64,1,4,64,1,16,4,16,64,1,4,16,64,1,4,16,64,1,4,16,64,1,4,16,64,1,4,16,64,1,4,16,64,1,4,64,1,4,16,64,1,1,4,16,64,1,4,16,64,1,4,16,64,1,4,16,64,1,4,16,64,1,4,16,64,16,64,1,4,16,64,1,4
objectSizeMask082:
 .db 128,2,8,32,128,2,8,32,128,2,8,32,128,2,8,32,2,8,32,128,2,8,32,128,2,8,32,128,2,8,32,128,32,128,2,8,32,128,8,32,32,128,2,8,128,2,2,8,8,32,128,2,8,32,32,128,2,8,128,2,32,8,32,128,2,8,32,128,2,8,32,128,2,8,32,128,2,8,32,128,2,8,32,128,2,8,32,128,2,8,128,2,8,32,128,2,2,8,32,128,2,8,32,128,2,8,32,128,2,8,32,128,2,8,32,128,2,8,32,128,32,128,2,8,32,128,2,8
objectPairClear082:
 .db 63,252,243,207,63,252,243,207,63,252,243,207,63,252,243,207,252,243,207,63,252,243,207,63,252,243,207,63,252,243,207,63,207,63,252,243,207,63,243,207,207,63,252,243,63,252,252,243,243,207,63,252,243,207,207,63,252,243,63,252,207,243,207,63,252,243,207,63,252,243,207,63,252,243,207,63,252,243,207,63,252,243,207,63,252,243,207,63,252,243,63,252,243,207,63,252,252,243,207,63,252,243,207,63,252,243,207,63,252,243,207,63,252,243,207,63,252,243,207,63,207,63,252,243,207,63,252,243
.ends

.BASE $00
.ramsection "math082_lock" bank $7f slot 3
mathBusy082 dsb 2
.ends
.BASE $80
.section "math_helpers082" superfree priority 200
; Hardware division for the frequent 16/8 case. A reentrancy guard makes an
; interrupt fall back to the SDK's software helper while a transaction is live.
fast__udiv082:
 cmp #256
 bcs fast082_divsoft
 cmp #0
 beq fast082_divsoft
 sta.b tcc__r5
 lda.l mathBusy082
 bne fast082_divrestore
 lda #1
 sta.l mathBusy082
 txa
 sta.l $4204
 sep #$20
 lda.b tcc__r5
 sta.l $4206
 .repeat 8
 nop
 .endr
 rep #$20
 lda.l $4214
 sta.b tcc__r9
 lda.l $4216
 tax
 lda #0
 sta.l mathBusy082
 rtl
fast082_divrestore:
 lda.b tcc__r5
fast082_divsoft:
 jml tcc__udiv
fast__div082:
 pha
 ldy #0
 stz.b tcc__r10
 txa
 bpl +
 eor #$ffff
 inc a
 iny
 inc.b tcc__r10
 tax
+ pla
 bpl +
 eor #$ffff
 inc a
 iny
+ phy
 jsl fast__udiv082
 lda.b tcc__r9
 ply
 cpy #1
 bne +
 eor #$ffff
 inc a
 sta.b tcc__r9
+ lda.b tcc__r10
 beq +
 txa
 eor #$ffff
 inc a
 tax
+ rtl
.ends
.section "sprite_budget_batch082" superfree priority 200
reserveBody:
 php
 rep #$30
 lda 5,s
 cmp #256
 bmi +
 jmp reserve082_done
+
 clc
 adc 9,s
 bne +
 jmp reserve082_done
+
 bpl +
 jmp reserve082_done
+
 lda 7,s
 cmp #224
 bmi +
 jmp reserve082_done
+
 clc
 adc 11,s
 bne +
 jmp reserve082_done
+
 bpl +
 jmp reserve082_done
+
 dec a
 lsr a
 lsr a
 lsr a
 cmp #28
 bcc +
 lda #27
+ sta.b tcc__r3
 lda 7,s
 bpl +
 lda #0
+ lsr a
 lsr a
 lsr a
 tax
 lda 9,s
 lsr a
 lsr a
 lsr a
 sta.b tcc__r0
 lsr a
 lsr a
 sta.b tcc__r1
reserve082_loop:
 sep #$20
 lda.l tileBudget,x
 clc
 adc.b tcc__r0
 sta.l tileBudget,x
 rep #$20
 and #255
 cmp.l maxLineTiles
 bcc +
 sta.l maxLineTiles
+ sep #$20
 lda.l objectBudget,x
 clc
 adc.b tcc__r1
 sta.l objectBudget,x
 rep #$20
 and #255
 cmp.l maxLineObjects
 bcc +
 sta.l maxLineObjects
+ inx
 cpx.b tcc__r3
 bcc reserve082_loop
 beq reserve082_loop
reserve082_done:
 plp
 rtl
budgetBatch082:
 php
 rep #$30
 ldx #0
batch082_loop:
 sep #$20
 lda.l budgetOrder082,x
 rep #$20
 and #255
 phx
 pha
 jsl budgetOne
 pla
 plx
 inx
 cpx #budgetOrderEnd082-budgetOrder082
 bcc batch082_loop
 plp
 rtl
budgetOrder082:
 .db 24,25,54,55,56,32,33,34,35,36,37,120,121,122,123,124,125,126,127
 .db 20,21,22,23,26,27,28,29,30,31,57,90,91,92,93,94,95,16,17,18,19
 .db 40,41,42,43,44,45,46,47,60,61,62
 .db 64,65,66,67,68,69,70,71,72,78,84,73,74,75,76,77,79,80,81,82,83
 .db 85,86,87,88,89,96,97,98,99,100,101,102,103,104,105,106,107,108,109
 .db 110,111,112,113,114,115,116,117,118,119
budgetOrderEnd082:
.ends

.section "gun_serial082" superfree priority 200
gunSerial082:
 php
 rep #$30
 ldx #16
 stz.b tcc__r0
serial082_bit:
 sep #$20
 lda.l $4017
 and #1
 lsr a
 rep #$20
 rol.b tcc__r0
 dex
 bne serial082_bit
 plp
 rtl
.ends
.section "actor_quad082" superfree priority 200
actorQuad082:
 php
 phb
 sep #$20
 lda #$7e
 pha
 plb
 rep #$30
 lda 6,s
 asl a
 tax
 lda 12,s
 cmp.l actorLastFlip085,x
 bne quad085_full
 lda 14,s
 cmp.l actorLastPriority085,x
 bne quad085_full
 lda 8,s
 cmp #224
 bcs quad085_full
 lda.l actorLastX085,x
 cmp #224
 bcs quad085_full
 lda 8,s
 sta.l actorLastX085,x
 lda 6,s
 asl a
 asl a
 tax
 lda #$0101
 sta.l bodySeen085,x
 sta.l bodySeen085+2,x
 lda 6,s
 asl a
 asl a
 asl a
 asl a
 clc
 adc #252
 tax
 sep #$20
 lda 8,s
 sta.w oamMemory,x
 sta.w oamMemory+8,x
 clc
 adc #32
 sta.w oamMemory+4,x
 sta.w oamMemory+12,x
 lda 10,s
 sta.w oamMemory+1,x
 sta.w oamMemory+5,x
 clc
 adc #32
 sta.w oamMemory+9,x
 sta.w oamMemory+13,x
 plb
 plp
 rtl
quad085_full:
 rep #$30
 lda 12,s
 sta.l actorLastFlip085,x
 lda 14,s
 sta.l actorLastPriority085,x
 lda 8,s
 sta.l actorLastX085,x
 lda 6,s
 asl a
 asl a
 tax
 lda #$0101
 sta.l bodySeen085,x
 sta.l bodySeen085+2,x
 lda 6,s
 asl a
 asl a
 sta.b tcc__r9
 lda 14,s
 and #3
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r1
 lda 6,s
 asl a
 clc
 adc #9
 ora.b tcc__r1
 sta.b tcc__r1
 lda 12,s
 beq +
 lda.b tcc__r1
 ora #64
 sta.b tcc__r1
+ lda 6,s
 asl a
 asl a
 asl a
 asl a
 asl a
 asl a
 clc
 adc #256
 sta.b tcc__r5
 stz.b tcc__r4
quad082_loop:
 lda.b tcc__r9
 clc
 adc.b tcc__r4
 asl a
 tax
 lda.l objectOffsets082,x
 tay
 lda 8,s
 sta.b tcc__r2
 lda.b tcc__r4
 and #1
 beq +
 lda.b tcc__r2
 clc
 adc #32
 sta.b tcc__r2
+ lda 10,s
 sta.b tcc__r3
 lda.b tcc__r4
 and #2
 beq +
 lda.b tcc__r3
 clc
 adc #32
 sta.b tcc__r3
+ sep #$20
 lda.b tcc__r2
 sta.w oamMemory,y
 lda.b tcc__r3
 sta.w oamMemory+1,y
 lda.b tcc__r1
 sta.w oamMemory+3,y
 rep #$20
 lda.b tcc__r4
 asl a
 asl a
 sta.b tcc__r0
 lda 12,s
 beq +
 lda.b tcc__r0
 eor #4
 sta.b tcc__r0
+ lda.b tcc__r0
 clc
 adc.b tcc__r5
 sep #$20
 sta.w oamMemory+2,y
 rep #$20
 lda.b tcc__r9
 clc
 adc.b tcc__r4
 tax
 sep #$20
 lda.l objectHigh082,x
 rep #$20
 and #255
 tay
 sep #$20
 lda.l objectPairClear082,x
 and.w oamMemory+512,y
 ora.l objectSizeMask082,x
 sta.b tcc__r0
 lda.b tcc__r2+1
 and #1
 beq +
 lda.l objectXMask082,x
 ora.b tcc__r0
 sta.b tcc__r0
+ lda.b tcc__r0
 sta.w oamMemory+512,y
 rep #$20
 inc.b tcc__r4
 lda.b tcc__r4
 cmp #4
 bcs +
 jmp quad082_loop
+ plb
 plp
 rtl
.ends
