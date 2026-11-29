.include "hdr.asm"
.section "sound_requests088" superfree priority 200
sound:
 php
 rep #$30
 lda.l sfxOn
 bne +
 jmp sound088_done
+ lda 5,s
 cmp #$ffff
 bne +
 plp
 jml soundReference088
+ cmp #5
 bne +
 plp
 jml mgBulletSound088
+ cmp #17
 bcc +
 lda #3
+ sta.b tcc__r2
 sep #$20
 lda.l spc_fwrite
 sec
 sbc.l spc_fread
 rep #$20
 and #255
 sta.b tcc__r1
 lda.b tcc__r2
 cmp #4
 bne sound088_count
 lda.b tcc__r1
 cmp #7
 bcc sound088_count
 jmp sound088_drop
sound088_count:
 lda.b tcc__r2
 sta.l lastSound
 asl a
 tax
 lda.l soundCounts,x
 inc a
 sta.l soundCounts,x
 lda.b tcc__r1
 cmp #25
 bcc +
 jmp sound088_drop
+ bra sound088_queue
sound088_queue:
 ; Preserve exactly the library's (u16 pitch,u16 index,u8 volume/pan) ABI.
 sep #$20
 lda #$b8
 pha
 rep #$20
 lda.b tcc__r2
 pha
 pea 2
 jsl spcEffect088
 pla
 pla
 sep #$20
 pla
 rep #$30
 lda.l soundQueued
 inc a
 sta.l soundQueued
 bra sound088_done
sound088_drop:
 lda.l soundDropped
 inc a
 sta.l soundDropped
sound088_done:
 plp
 rtl
.ends
