.include "hdr.asm"
; One call publishes roadside position, tile, size, priority and X high bit.
.section "road_sprite087" superfree priority 200
roadSprite087:
 php
 rep #$30
 lda 11,s
 cmp #33
 bcc +
 plp
 jml roadSpriteReference087
+ phb
 sep #$20
 lda #$7e
 pha
 plb
 rep #$30
 lda 6,s
 asl a
 tax
 lda.l objectOffsets082,x
 tay
 sep #$20
 lda 8,s
 sta.w oamMemory,y
 lda 10,s
 sta.w oamMemory+1,y
 lda.l arenaBoss102
 bne +
 lda 14,s
 sec
 sbc #64
 sta.w oamMemory+2,y
 lda #$20
 bra ++
+ lda 14,s
 sta.w oamMemory+2,y
 lda 15,s
 and #1
 ora #$24
++ sta.w oamMemory+3,y
 rep #$20
 lda 6,s
 tax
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
 lda 12,s
 cmp #32
 bne +
 lda.l objectSizeMask082,x
 ora.b tcc__r0
 sta.b tcc__r0
+ lda 9,s
 and #1
 beq +
 lda.l objectXMask082,x
 ora.b tcc__r0
 sta.b tcc__r0
+ lda.b tcc__r0
 sta.w oamMemory+512,y
 plb
 plp
 rtl
.ends
