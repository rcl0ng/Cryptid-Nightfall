.include "hdr.asm"
.section "shot_prepare088" superfree priority 200
shotBegin088:
 php
 rep #$30
 lda 5,s
 asl a
 pha
 tax
 lda.l hp,x
 beq shot088_early
 lda.l respawnTimer,x
 ora.l continueWait,x
 bne shot088_early
 lda 7,s
 sta.l actingPlayer
 lda.l fire,x
 cmp #2
 bne +
 lda 7,s
 pha
 jsl doReload
 pla
 bra shot088_early
+ lda.l ay,x
 cmp #48
 bmi shot088_early
 lda.l off,x
 bne shot088_early
 lda.l reloadUntil,x
 beq +
 sec
 sbc.l videoFrames
 beq +
 bmi +
 bra shot088_early
+ lda.l cool,x
 beq +
shot088_early:
 jmp shot088_none
+ lda.l weapon,x
 cmp #5
 bcc +
 pla
 plp
 jml shotBeginReference088
+ lda.l weapon,x
 beq shot088_checkammo
 lda.l rounds,x
 bne shot088_checkammo
 lda #0
 sta.l weapon,x
 sta.l laserFlash,x
 lda #12
 sta.l ammo,x
shot088_checkammo:
 lda.l weapon,x
 sta.b tcc__r2
 bne shot088_rounds
 lda.l ammo,x
 bne shot088_pistol
 lda #0
 sta.l flashshot,x
 pea 8
 jsl sound
 pla
 jmp shot088_none
shot088_pistol:
 dec a
 sta.l ammo,x
 bra shot088_burst
shot088_rounds:
 lda.l rounds,x
 beq +
 dec a
 sta.l rounds,x
+ lda.l rounds,x
 bne shot088_burst
 lda #0
 sta.l weapon,x
 lda #12
 sta.l ammo,x
shot088_burst:
 lda.b tcc__r2
 cmp #2
 bne shot088_stats
 lda.l burstLeft,x
 beq +
 dec a
 sta.l burstLeft,x
+ lda.l rounds,x
 bne shot088_stats
 lda #0
 sta.l burstLeft,x
shot088_stats:
 lda.l ax,x
 sta.l shotX,x
 lda.l ay,x
 sta.l shotY,x
 lda #4
 sta.l flashshot,x
 lda.l shots,x
 inc a
 sta.l shots,x
 lda.b tcc__r2
 cmp #4
 bne +
 lda.l laserEvents,x
 inc a
 sta.l laserEvents,x
+ lda.b tcc__r2
 asl a
 tax
 lda.l shotCooldown088,x
 sta.b tcc__r1
 lda.l shotDamage088,x
 sta.b tcc__r3
 lda.l shotSound088,x
 sta.b tcc__r4
 lda 1,s
 tax
 lda.b tcc__r1
 sta.l cool,x
 lda.b tcc__r2
 cmp #1
 bne +
 lda.l stage
 cmp #3
 bcc +
 lda #16
 sta.b tcc__r4
+ lda.b tcc__r2
 xba
 ora.b tcc__r3
 pha
 lda.b tcc__r4
 pha
 jsl sound
 pla
 ; The return word on the stack identifies the weapon actually fired.
 lda 1,s
 and #$ff00
 cmp #$0200
 bne +
 lda 3,s
 tax
 lda.l burstLeft,x
 bne ++
+ lda #1
 sta.l textdirty
++ pla
 sta.b tcc__r0
 pla
 plp
 rtl
shot088_none:
 lda #0
 sta.b tcc__r0
 pla
 plp
 rtl
shotCooldown088:
 .dw 3,15,4,22,6
shotDamage088:
 .dw 1,3,1,6,2
shotSound088:
 .dw 0,4,5,6,4
.ends
