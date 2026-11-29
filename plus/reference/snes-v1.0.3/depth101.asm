.include "hdr.asm"
.section "world_depth101" superfree priority 200
worldDepth101:
 php
 rep #$30
 lda 5,s
 clc
 adc 9,s
 sta.b tcc__r1
 lda 7,s
 clc
 adc 11,s
 sta.b tcc__r2
 lda.l worldCount101
 asl a
 sta.b tcc__r3
 ldx #0
depth101_loop:
 cpx.b tcc__r3
 bcs depth101_front
 lda.l worldB101,x
 cmp 13,s
 bmi depth101_next
 beq depth101_next
 lda.l worldR101,x
 cmp 5,s
 bmi depth101_next
 beq depth101_next
 lda.l worldX101,x
 cmp.b tcc__r1
 bpl depth101_next
 lda.l worldB101,x
 cmp 7,s
 bmi depth101_next
 beq depth101_next
 lda.l worldY101,x
 cmp.b tcc__r2
 bpl depth101_next
 lda #0
 bra depth101_return
depth101_next:
 inx
 inx
 bra depth101_loop
depth101_front:
 lda #2
depth101_return:
 sta.b tcc__r0
 plp
 rtl
applyBossDepth101:
 php
 rep #$30
 lda 5,s
 pha
 pea 96
 pea 32
 lda.l by
 sec
 sbc #40
 clc
 adc #0
 pha
 lda.l bx
 sec
 sbc #48
 clc
 adc #0
 pha
 jsl worldDepth101
 pla
 pla
 pla
 pla
 pla
 lda.b tcc__r0
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r0
 sep #$20
 lda.l oamMemory+255
 and #207
 ora.b tcc__r0
 sta.l oamMemory+255
 lda.l oamMemory+271
 and #207
 ora.b tcc__r0
 sta.l oamMemory+271
 lda.l oamMemory+287
 and #207
 ora.b tcc__r0
 sta.l oamMemory+287
 rep #$30
 lda 5,s
 pha
 pea 96
 pea 32
 lda.l by
 sec
 sbc #40
 clc
 adc #0
 pha
 lda.l bx
 sec
 sbc #48
 clc
 adc #32
 pha
 jsl worldDepth101
 pla
 pla
 pla
 pla
 pla
 lda.b tcc__r0
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r0
 sep #$20
 lda.l oamMemory+259
 and #207
 ora.b tcc__r0
 sta.l oamMemory+259
 lda.l oamMemory+275
 and #207
 ora.b tcc__r0
 sta.l oamMemory+275
 lda.l oamMemory+291
 and #207
 ora.b tcc__r0
 sta.l oamMemory+291
 rep #$30
 lda 5,s
 pha
 pea 96
 pea 32
 lda.l by
 sec
 sbc #40
 clc
 adc #0
 pha
 lda.l bx
 sec
 sbc #48
 clc
 adc #64
 pha
 jsl worldDepth101
 pla
 pla
 pla
 pla
 pla
 lda.b tcc__r0
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r0
 sep #$20
 lda.l oamMemory+263
 and #207
 ora.b tcc__r0
 sta.l oamMemory+263
 lda.l oamMemory+279
 and #207
 ora.b tcc__r0
 sta.l oamMemory+279
 lda.l oamMemory+295
 and #207
 ora.b tcc__r0
 sta.l oamMemory+295
 rep #$30
 lda 5,s
 pha
 pea 96
 pea 32
 lda.l by
 sec
 sbc #40
 clc
 adc #0
 pha
 lda.l bx
 sec
 sbc #48
 clc
 adc #96
 pha
 jsl worldDepth101
 pla
 pla
 pla
 pla
 pla
 lda.b tcc__r0
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r0
 sep #$20
 lda.l oamMemory+267
 and #207
 ora.b tcc__r0
 sta.l oamMemory+267
 lda.l oamMemory+283
 and #207
 ora.b tcc__r0
 sta.l oamMemory+283
 lda.l oamMemory+299
 and #207
 ora.b tcc__r0
 sta.l oamMemory+299
 rep #$30
 plp
 rtl
.ends
