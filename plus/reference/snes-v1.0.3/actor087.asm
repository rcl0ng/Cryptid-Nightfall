.include "hdr.asm"
.section "actor_dispatch087" superfree priority 200
; Native dispatcher includes horizon/side entries and water visibility gates.
drawActor:
 php
 rep #$30
 lda 5,s
 cmp #4
 bcc +
 plp
 jml drawActorReference087
+ lda 5,s
 pha
 asl a
 asl a
 asl a
 asl a
 asl a
 pha
 tax
 lda.l foes+8,x
 asl a
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r1
 lda.l foes+24,x
 cmp #40
 beq +
 lda.b tcc__r1
 clc
 adc #16
 sta.b tcc__r1
+ lda.l foes+26,x
 clc
 adc.b tcc__r1
 sta.b tcc__r2
 lda.l foes+26,x
 cmp #8
 bcc +
 lda 3,s
 asl a
 tax
 lda.l entryActive098,x
 bne +
 lda 1,s
 tax
 lda #1
 sta.l foes+28,x
+ lda 3,s
 asl a
 tax
 lda.l actorSlotMask087,x
 sta.b tcc__r3
 and.l actorPending
 bne actor087_scheduled
 lda.l actorShown,x
 cmp.b tcc__r2
 beq actor087_scheduled
 lda.b tcc__r2
 sta.l actorWanted,x
 lda.l actorPending
 ora.b tcc__r3
 sta.l actorPending
actor087_scheduled:
 lda 3,s
 asl a
 tax
 lda.l actorShown,x
 cmp #$ffff
 bne +
 jmp actor087_done
+ lda.l waterEntry,x
 beq actor087_ready
 lda.l entryAge,x
 cmp #40
 bcs actor087_ready
 jmp actor087_done
actor087_ready:
 lda #1
 sta.l actorRendered062,x
 lda 3,s
 pha
 jsl depthPriority
 pla
 lda.b tcc__r0
 pha
 lda 3,s
 tax
 lda.l foes+28,x
 bmi +
 lda #0
 bra ++
+ lda #1
++ pha
 lda.l foes+2,x
 pha
 lda.l foes,x
 pha
 lda 11,s
 pha
 jsl actorQuad082
 pla
 pla
 pla
 pla
 pla
 lda 3,s
 pha
 jsl actorVisibility085
 pla
 lda.b tcc__r0
 beq actor087_done
 lda 3,s
 asl a
 tax
 lda.l entryActive098,x
 beq actor104_normal_bar
 lda 3,s
 pha
 jsl healthBarEntry104
 pla
 bra actor087_done
actor104_normal_bar:
 lda 1,s
 tax
 lda.l foes+8,x
 pha
 jsl enemyMaxHP
 pla
 lda.b tcc__r0
 pha
 lda 3,s
 tax
 lda.l foes+4,x
 pha
 pea 3
 lda.l actorBarY085
 pha
 lda 9,s
 tax
 lda.l foes,x
 clc
 adc #20
 pha
 lda 13,s
 pha
 jsl healthBar
 pla
 pla
 pla
 pla
 pla
 pla
actor087_done:
 pla
 pla
 plp
 rtl
actorSlotMask087:
 .dw 1,2,4,8
.ends
