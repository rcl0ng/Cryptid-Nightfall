.include "hdr.asm"
.section "mg_schedule_gate088" superfree priority 200
mgStep088:
 php
 rep #$30
 lda 5,s
 asl a
 tax
 lda.l weapon,x
 cmp #2
 beq mg088_slow
 lda.l burstLeft,x
 ora.l mgQueued088,x
 ora.l mgAudioLeft088,x
 ora.l mgAudioLive088,x
 bne mg088_slow
 plp
 rtl
mg088_slow:
 plp
 jml mgStepReference088
.ends
.section "mg_audio_group088" superfree priority 200
mgBulletSound088:
 php
 rep #$30
 lda.l actingPlayer
 cmp #$ffff
 bne +
 plp
 jml mgBulletSoundReference088
+ cmp #2
 bcs mg088_done
 asl a
 tax
 lda.l sfxOn
 beq mg088_done
 lda #5
 sta.l lastSound
 lda.l soundCounts+10
 inc a
 sta.l soundCounts+10
 lda.l mgAudioLeft088,x
 beq mg088_audio_new
 dec a
 sta.l mgAudioLeft088,x
 lda.l mgSoundMerged088
 inc a
 sta.l mgSoundMerged088
mg088_done:
 plp
 rtl
mg088_audio_new:
 sep #$20
 lda.l spc_fwrite
 sec
 sbc.l spc_fread
 rep #$20
 and #255
 cmp #25
 bcc +
 lda.l soundDropped
 inc a
 sta.l soundDropped
 bra mg088_done
+ lda.l burstLeft,x
 inc a
 cmp #6
 bcc +
 lda #5
+ sta.b tcc__r1
 lda.l rounds,x
 inc a
 cmp.b tcc__r1
 bcs +
 sta.b tcc__r1
+ lda.b tcc__r1
 dec a
 sta.l mgAudioLeft088,x
 lda #1
 sta.l mgAudioLive088,x
 lda.b tcc__r1
 pha
 lda.l actingPlayer
 pha
 jsl spcBurst088
 pla
 pla
 lda.l soundQueued
 inc a
 sta.l soundQueued
 lda.l mgSoundQueued088
 inc a
 sta.l mgSoundQueued088
 plp
 rtl
.ends
