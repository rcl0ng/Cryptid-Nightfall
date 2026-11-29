.include "hdr.asm"
.section "pickup_distance087" superfree priority 200
pickupDistance087:
 php
 rep #$30
 lda 7,s
 cmp #2
 bcc +
 plp
 jml pickupDistanceReference087
+ lda 9,s
 pha
 lda 9,s
 pha
 jsl itemPosition
 pla
 pla
 lda.l itemSize
 beq pickup087_earlymiss
 lda.l itemX
 cmp #$ffe1
 bmi pickup087_earlymiss
 cmp #256
 bpl pickup087_earlymiss
 bra pickup087_valid
pickup087_earlymiss:
 jmp pickup087_miss
pickup087_valid:
 ; Default center is the center of the 32px source art.
 clc
 adc #16
 sta.b tcc__r1
 lda.l itemY
 clc
 adc #16
 sta.b tcc__r2
 lda #26
 sta.b tcc__r3
 lda.l chaseActive
 beq pickup087_field
 lda.l itemSize
 lsr a
 clc
 adc #4
 sta.b tcc__r3
 bra pickup087_badgeradius
pickup087_field:
 lda 7,s
 beq pickup087_badgeradius
 lda 9,s
 asl a
 tax
 lda.l crate,x
 beq pickup087_badgeradius
 lda.l itemX
 clc
 adc #8
 bpl +
 clc
 adc #7
+ and #$fff8
 clc
 adc #8
 sta.b tcc__r1
 lda.l itemY
 clc
 adc #8
 bpl +
 clc
 adc #7
+ and #$fff8
 clc
 adc #8
 sta.b tcc__r2
pickup087_badgeradius:
 lda 7,s
 bne pickup087_distance
 lda 9,s
 asl a
 tax
 lda.l badgeOpen,x
 beq pickup087_distance
 lda #9
 sta.b tcc__r3
pickup087_distance:
 lda 5,s
 asl a
 tax
 lda.l ax,x
 sec
 sbc.b tcc__r1
 bpl +
 eor #$ffff
 inc a
+ cmp.b tcc__r3
 bcc +
 beq +
 bra pickup087_miss
+ sta.b tcc__r1
 lda.l ay,x
 sec
 sbc.b tcc__r2
 bpl +
 eor #$ffff
 inc a
+ cmp.b tcc__r3
 bcc +
 beq +
 bra pickup087_miss
+ clc
 adc.b tcc__r1
 bra pickup087_return
pickup087_miss:
 lda #999
pickup087_return:
 sta.b tcc__r0
 plp
 rtl
.ends

.section "enemy_candidates087" superfree priority 200
; Conservative broad phase only. Existing pixel masks and cover tests decide hits.
enemyCandidates087:
 php
 rep #$30
 lda 5,s
 asl a
 tax
 lda.l ax,x
 sta.b tcc__r1
 lda.l ay,x
 sta.b tcc__r2
 lda #1
 sta.b tcc__r3
 stz.b tcc__r4
 stz.b tcc__r5
 ldx #0
enemy087_loop:
 lda.l foes+10,x
 cmp #1
 bne enemy087_next
 phx
 lda.b tcc__r5
 asl a
 tax
 lda.l waterEntry,x
 beq +
 lda.l entryAge,x
 cmp #60
 bcs +
 plx
 bra enemy087_next
+ lda.b tcc__r5
 cmp.l giantSlot
 beq enemy087_giant
 lda.l actorShown,x
 cmp #$ffff
 bne +
 plx
 bra enemy087_next
+ plx
 lda.b tcc__r2
 cmp #48
 bmi enemy087_next
 lda.b tcc__r1
 sec
 sbc.l foes,x
 cmp #64
 bcs enemy087_next
 lda.b tcc__r2
 sec
 sbc.l foes+2,x
 cmp #64
 bcs enemy087_next
 bra enemy087_mark
enemy087_giant:
 plx
enemy087_mark:
 lda.b tcc__r4
 ora.b tcc__r3
 sta.b tcc__r4
enemy087_next:
 txa
 clc
 adc #32
 tax
 asl.b tcc__r3
 inc.b tcc__r5
 cpx #128
 bcc enemy087_loop
 lda.b tcc__r4
 sta.b tcc__r0
 plp
 rtl
.ends
