.include "hdr.asm"
.section "rle_fast085" superfree priority 200
unpackEntry098:
 php
 phb
 rep #$30
 lda 6,s
 sta.b tcc__r1
 lda 8,s
 sta.b tcc__r1h
 ldx #entryStage098
 lda #entryStage098+2048
 sta.b tcc__r3
 sep #$20
 lda #:entryStage098
 pha
 plb
 ldy #0
 jmp unpack105_dispatch
unpackGrowth100:
 php
 phb
 rep #$30
 lda 6,s
 sta.b tcc__r1
 lda 8,s
 sta.b tcc__r1h
 lda 10,s
 tax
 clc
 adc #4096
 sta.b tcc__r3

 sep #$20
 lda 12,s
 pha
 plb
 rep #$10
 ldy #0
 jmp unpack105_dispatch
unpackBoss096:
 php
 phb
 rep #$30
 lda 6,s
 sta.b tcc__r1
 lda 8,s
 sta.b tcc__r1h
 lda 10,s
 tax
 clc
 adc #6144
 sta.b tcc__r3

 sep #$20
 lda 12,s
 pha
 plb
 rep #$10
 ldy #0
unpack105_dispatch:
 lda.l perfNative105
 beq unpack096_control
 jmp unpack105_control
unpack096_control:
 cpx.b tcc__r3
 bne +
 jmp unpack096_done
+
 lda [tcc__r1],y
 iny
 cmp #128
 bcs unpack096_repeat
 rep #$20
 and #$00ff
 inc a
 sta.b tcc__r4
 sep #$20
unpack096_literal:
 lda [tcc__r1],y
 iny
 sta.w $0000,x
 inx
 dec.b tcc__r4
 bne unpack096_literal
 bra unpack096_control
unpack096_repeat:
 rep #$20
 and #$007f
 clc
 adc #3
 sta.b tcc__r4
 sep #$20
 lda [tcc__r1],y
 iny
sty.b tcc__r5
 ldy.b tcc__r4
unpack096_fill:
 sta.w $0000,x
 inx
 dey
 bne unpack096_fill
 ldy.b tcc__r5
 bra unpack096_control
; Pair copies halve the byte-loop work without changing the RLE stream.
unpack105_control:
 cpx.b tcc__r3
 bne +
 jmp unpack096_done
+
 sep #$20
 lda [tcc__r1],y
 iny
 cmp #128
 bcs unpack105_repeat
 rep #$20
 and #255
 inc a
 sta.b tcc__r4
unpack105_literals:
 lda.b tcc__r4
 cmp #2
 bcc unpack105_last_literal
 lda [tcc__r1],y
 sta.w $0000,x
 iny
 iny
 inx
 inx
 dec.b tcc__r4
 dec.b tcc__r4
 bne unpack105_literals
 bra unpack105_control
unpack105_last_literal:
 sep #$20
 lda [tcc__r1],y
 sta.w $0000,x
 iny
 inx
 bra unpack105_control
unpack105_repeat:
 rep #$20
 and #127
 clc
 adc #3
 sta.b tcc__r4
 and #1
 sta.b tcc__r10
 sep #$20
 lda [tcc__r1],y
 iny
 rep #$20
 and #255
 sta.b tcc__r5
 xba
 ora.b tcc__r5
 sty.b tcc__r9
 pha
 lda.b tcc__r4
 lsr a
 tay
 pla
unpack105_fill_pairs:
 sta.w $0000,x
 inx
 inx
 dey
 bne unpack105_fill_pairs
 lda.b tcc__r10
 beq +
 sep #$20
 lda.b tcc__r5
 sta.w $0000,x
 inx
+ rep #$20
 ldy.b tcc__r9
 sep #$20
 bra unpack105_control
unpack096_done:
 rep #$30
 plb
 plp
 rtl
.ends

.BASE $00
.ramsection "budget085_lowram" bank 0 slot 1
tileBudget dsb 28
objectBudget dsb 28
.ends
.BASE $80
.section "budget_tables085" superfree priority 200
budgetOffsets085:
 .dw 0,4,8,12,16,40,44,48,52,56,60,152,156,160,164,168,172,176,180,496,500,504,508,184,188,192,196,24,28,148,204,208,212,216,220,224,480,484,488,492,136,140,144,20,316,320,32,36,200,340,344,352,356,360,364,368,372,376,380,384,408,432,388,392,396,400,404,412,416,420,424,428,436,440,444,448,452,64,68,72,76,80,84,88,92,96,100,104,108,112,116,120,124,128,132,456,460,464,468,472,476,228,232,236,240,244,248
budgetHigh085:
 .dw 512,512,512,512,513,514,514,515,515,515,515,521,521,522,522,522,522,523,523,543,543,543,543,523,523,524,524,513,513,521,524,525,525,525,525,526,542,542,542,542,520,520,521,513,531,532,514,514,524,533,533,534,534,534,534,535,535,535,535,536,537,539,536,536,536,537,537,537,538,538,538,538,539,539,539,540,540,516,516,516,516,517,517,517,517,518,518,518,518,519,519,519,519,520,520,540,540,541,541,541,541,526,526,526,527,527,527
budgetMasks085:
 .dw 513,2052,8208,32832,513,8208,32832,513,2052,8208,32832,8208,32832,513,2052,8208,32832,513,2052,513,2052,8208,32832,8208,32832,513,2052,8208,32832,2052,32832,513,2052,8208,32832,513,513,2052,8208,32832,8208,32832,513,2052,32832,513,513,2052,8208,2052,8208,513,2052,8208,32832,513,2052,8208,32832,513,8208,513,2052,8208,32832,513,2052,32832,513,2052,8208,32832,2052,8208,32832,513,2052,513,2052,8208,32832,513,2052,8208,32832,513,2052,8208,32832,513,2052,8208,32832,513,2052,8208,32832,513,2052,8208,32832,2052,8208,32832,513,2052,8208
budgetLogical085:
 .dw 24,25,54,55,56,32,33,34,35,36,37,120,121,122,123,124,125,126,127,20,21,22,23,26,27,28,29,30,31,57,90,91,92,93,94,95,16,17,18,19,40,41,42,43,44,45,46,47,60,61,62,64,65,66,67,68,69,70,71,72,78,84,73,74,75,76,77,79,80,81,82,83,85,86,87,88,89,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,48,49,50,51,52,53
.define BUDGET_BYTES085 214
.ends
.section "budget_fast085" superfree priority 200
budgetClear085:
 php
 phb
 sep #$20
 lda #$7e
 pha
 plb
 rep #$30
 ldx #26
 lda #0
budget085_clear:
 sta.w tileBudget,x
 sta.w objectBudget,x
 dex
 dex
 bpl budget085_clear
 plb
 plp
 rtl
budgetReference105:
 php
 phb
 sep #$20
 lda #$7e
 pha
 plb
 rep #$30
 ldx #0
budget085_object:
 stx.b tcc__r9
 cpx #202
 bcc +
 lda.l boss
 bne +
 jmp budget085_next
+ lda.l budgetOffsets085,x
 sta.b tcc__r1
 tay
 sep #$20
 lda.w oamMemory+1,y
 cmp #224
 bcc +
 jmp budget085_next
+ rep #$20
 and #255
 sta.b tcc__r0
 lda.l budgetMasks085,x
 sta.b tcc__r5
 lda.l budgetHigh085,x
 tay
 sep #$20
 lda.w oamMemory,y
 sta.b tcc__r10
 and.b tcc__r5+1
 beq +
 lda #4
 bra ++
+ lda #2
++ rep #$20
 and #255
 sta.b tcc__r4
 sep #$20
 lda.b tcc__r10
 and.b tcc__r5
 beq budget085_xok
 rep #$20
 ldy.b tcc__r1
 sep #$20
 lda.b tcc__r4
 asl a
 asl a
 asl a
 eor #255
 inc a
 cmp.w oamMemory,y
 bcc budget085_xok
 jmp budget085_next
budget085_xok:
 rep #$20
 lda.b tcc__r0
 lsr a
 lsr a
 lsr a
 sta.b tcc__r2
 lda.b tcc__r4
 asl a
 asl a
 asl a
 dec a
 clc
 adc.b tcc__r0
 lsr a
 lsr a
 lsr a
 cmp #28
 bcc +
 lda #27
+ sta.b tcc__r3
 ldx.b tcc__r2
budget085_check:
 sep #$20
 lda.w tileBudget,x
 clc
 adc.b tcc__r4
 cmp #35
 bcs budget085_cull
 lda.w objectBudget,x
 cmp #32
 bcs budget085_cull
 rep #$20
 inx
 cpx.b tcc__r3
 bcc budget085_check
 beq budget085_check
 ldx.b tcc__r2
budget085_commit:
 sep #$20
 lda.w tileBudget,x
 clc
 adc.b tcc__r4
 sta.w tileBudget,x
 inc.w objectBudget,x
 rep #$20
 inx
 cpx.b tcc__r3
 bcc budget085_commit
 beq budget085_commit
 bra budget085_next
budget085_cull:
 rep #$30
 ldx.b tcc__r1
 lda #$e001
 sta.w oamMemory,x
 lda.l spriteCulled
 inc a
 sta.l spriteCulled
 ldx.b tcc__r9
 lda.l budgetLogical085,x
 cmp #32
 bcc budget085_next
 cmp #38
 bcs budget085_next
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
budget085_next:
 rep #$30
 ldx.b tcc__r9
 inx
 inx
 cpx #BUDGET_BYTES085
 bcs +
 jmp budget085_object
+ ldx #0
budget085_peaks:
 sep #$20
 lda.w tileBudget,x
 rep #$20
 and #255
 cmp.l maxLineTiles
 bcc +
 sta.l maxLineTiles
+ sep #$20
 lda.w objectBudget,x
 rep #$20
 and #255
 cmp.l maxLineObjects
 bcc +
 sta.l maxLineObjects
+ inx
 cpx #28
 bcc budget085_peaks
 plb
 plp
 rtl
.ends

.BASE $00
.ramsection "retained085_ram" bank 0 slot 1
bodySeen085 dsb 128
actorLastFlip085 dsb 8
actorLastPriority085 dsb 8
actorLastX085 dsb 8
.ends
.BASE $80
.section "retained085" superfree priority 200
frameReset085:
 php
 rep #$30
 lda #$ffff
 sta.l bossLastBuffer085
 ldx #6
reset085_loop:
 sta.l actorLastFlip085,x
 dex
 dex
 bpl reset085_loop
 plp
 rtl
frameBegin085:
 php
 phb
 sep #$20
 lda #$7e
 pha
 plb
 rep #$30
 lda #0
 ldx #126
begin085_seen:
 sta.w bodySeen085,x
 dex
 dex
 bpl begin085_seen
 sep #$20
 lda #224
 sta.w oamMemory+9
 sta.w oamMemory+13
 sta.w oamMemory+17
 sta.w oamMemory+21
 sta.w oamMemory+25
 sta.w oamMemory+29
 sta.w oamMemory+33
 sta.w oamMemory+37
 sta.w oamMemory+41
 sta.w oamMemory+45
 sta.w oamMemory+49
 sta.w oamMemory+53
 sta.w oamMemory+57
 sta.w oamMemory+61
 sta.w oamMemory+65
 sta.w oamMemory+69
 sta.w oamMemory+73
 sta.w oamMemory+77
 sta.w oamMemory+81
 sta.w oamMemory+85
 sta.w oamMemory+89
 sta.w oamMemory+93
 sta.w oamMemory+97
 sta.w oamMemory+101
 sta.w oamMemory+105
 sta.w oamMemory+109
 sta.w oamMemory+113
 sta.w oamMemory+117
 sta.w oamMemory+121
 sta.w oamMemory+125
 sta.w oamMemory+129
 sta.w oamMemory+133
 sta.w oamMemory+137
 sta.w oamMemory+141
 sta.w oamMemory+145
 sta.w oamMemory+149
 sta.w oamMemory+153
 sta.w oamMemory+157
 sta.w oamMemory+161
 sta.w oamMemory+165
 sta.w oamMemory+169
 sta.w oamMemory+173
 sta.w oamMemory+177
 sta.w oamMemory+181
 sta.w oamMemory+185
 sta.w oamMemory+189
 sta.w oamMemory+193
 sta.w oamMemory+197
 sta.w oamMemory+201
 sta.w oamMemory+205
 sta.w oamMemory+209
 sta.w oamMemory+213
 sta.w oamMemory+217
 sta.w oamMemory+221
 sta.w oamMemory+225
 sta.w oamMemory+317
 sta.w oamMemory+321
 sta.w oamMemory+325
 sta.w oamMemory+329
 sta.w oamMemory+333
 sta.w oamMemory+337
 sta.w oamMemory+341
 sta.w oamMemory+345
 sta.w oamMemory+349
 sta.w oamMemory+353
 sta.w oamMemory+357
 sta.w oamMemory+361
 sta.w oamMemory+365
 sta.w oamMemory+369
 sta.w oamMemory+373
 sta.w oamMemory+377
 sta.w oamMemory+381
 sta.w oamMemory+385
 sta.w oamMemory+389
 sta.w oamMemory+393
 sta.w oamMemory+397
 sta.w oamMemory+401
 sta.w oamMemory+405
 sta.w oamMemory+409
 sta.w oamMemory+413
 sta.w oamMemory+417
 sta.w oamMemory+421
 sta.w oamMemory+425
 sta.w oamMemory+429
 sta.w oamMemory+433
 sta.w oamMemory+437
 sta.w oamMemory+441
 sta.w oamMemory+445
 sta.w oamMemory+449
 sta.w oamMemory+453
 sta.w oamMemory+457
 sta.w oamMemory+461
 sta.w oamMemory+465
 sta.w oamMemory+469
 sta.w oamMemory+473
 sta.w oamMemory+477
 sta.w oamMemory+481
 sta.w oamMemory+485
 sta.w oamMemory+489
 sta.w oamMemory+493
 sta.w oamMemory+497
 sta.w oamMemory+501
 sta.w oamMemory+505
 sta.w oamMemory+509
 plb
 plp
 rtl
frameEnd085:
 php
 phb
 sep #$20
 lda #$7e
 pha
 plb
 lda.w bodySeen085+0
 bne +
 lda #224
 sta.w oamMemory+253
+
 lda.w bodySeen085+1
 bne +
 lda #224
 sta.w oamMemory+257
+
 lda.w bodySeen085+2
 bne +
 lda #224
 sta.w oamMemory+261
+
 lda.w bodySeen085+3
 bne +
 lda #224
 sta.w oamMemory+265
+
 lda.w bodySeen085+4
 bne +
 lda #224
 sta.w oamMemory+269
+
 lda.w bodySeen085+5
 bne +
 lda #224
 sta.w oamMemory+273
+
 lda.w bodySeen085+6
 bne +
 lda #224
 sta.w oamMemory+277
+
 lda.w bodySeen085+7
 bne +
 lda #224
 sta.w oamMemory+281
+
 lda.w bodySeen085+8
 bne +
 lda #224
 sta.w oamMemory+285
+
 lda.w bodySeen085+9
 bne +
 lda #224
 sta.w oamMemory+289
+
 lda.w bodySeen085+10
 bne +
 lda #224
 sta.w oamMemory+293
+
 lda.w bodySeen085+11
 bne +
 lda #224
 sta.w oamMemory+297
+
 lda.w bodySeen085+12
 bne +
 lda #224
 sta.w oamMemory+301
+
 lda.w bodySeen085+13
 bne +
 lda #224
 sta.w oamMemory+305
+
 lda.w bodySeen085+14
 bne +
 lda #224
 sta.w oamMemory+309
+
 lda.w bodySeen085+15
 bne +
 lda #224
 sta.w oamMemory+313
+
 lda.w bodySeen085+24
 bne +
 lda #224
 sta.w oamMemory+1
+
 lda.w bodySeen085+25
 bne +
 lda #224
 sta.w oamMemory+5
+
 lda.w bodySeen085+48
 bne +
 lda #224
 sta.w oamMemory+229
+
 lda.w bodySeen085+49
 bne +
 lda #224
 sta.w oamMemory+233
+
 lda.w bodySeen085+50
 bne +
 lda #224
 sta.w oamMemory+237
+
 lda.w bodySeen085+51
 bne +
 lda #224
 sta.w oamMemory+241
+
 lda.w bodySeen085+52
 bne +
 lda #224
 sta.w oamMemory+245
+
 lda.w bodySeen085+53
 bne +
 lda #224
 sta.w oamMemory+249
+
 jsl clipBodyEdges108
 plb
 plp
 rtl
retainedLogical085:
 .db 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,24,25,48,49,50,51,52,53
.ends
.section "walking_fast085" superfree priority 200
; Ordinary walking advances every refresh. Attack/water/growth transitions retain
; the full gameplay path; no AI time or movement is dropped by this fast path.
moveEnemyFast085:
 php
 rep #$30
 lda 5,s
 asl a
 sta.b tcc__r2
 tax
 lda.l entryActive098,x
 beq +
 jmp walk085_slow
+ txa
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r1
 tax
 lda 5,s
 cmp.l giantSlot
 bne +
 jmp walk085_slow
+ ldx.b tcc__r2
 lda.l waterEntry,x
 beq +
 lda.l entryAge,x
 cmp #60
 bcs +
 jmp walk085_slow
+ ldx.b tcc__r1
 lda.l foes+6,x
 clc
 adc.l logicStep
 ldx.b tcc__r2
 cmp.l attackAt,x
 bcc +
 jmp walk085_slow
+ lda.l walkAge062,x
 clc
 adc.l logicStep
 sta.l walkAge062,x
 lda.l actorShown,x
 cmp #$ffff
 beq walk085_invisible
 lda.l actorRendered062,x
 beq walk085_invisible
 ldx.b tcc__r1
 lda.l foes+16,x
 sec
 sbc.l camera
 cmp #32
 bmi walk085_invisible
 cmp #225
 bpl walk085_invisible
 lda.l foes+6,x
 clc
 adc.l logicStep
 sta.l foes+6,x
 ldx.b tcc__r2
 lda.l visibleAge062,x
 clc
 adc.l logicStep
 sta.l visibleAge062,x
walk085_invisible:
 lda.l logicStep
 asl a
 asl a
 sta.b tcc__r0
 lda.l difficulty
 beq +
 asl.b tcc__r0
+ ldx.b tcc__r2
 lda.l travelRemainder098,x
 clc
 adc.b tcc__r0
 tax
 lda.l walkStep085,x
 and #255
 sta.b tcc__r5
 lda.l walkRemainder085,x
 and #255
 ldx.b tcc__r2
 sta.l travelRemainder098,x
 lda.l chaseActive
 beq +
 jmp highwayWalk087
+ ldx.b tcc__r1
 lda.l foes+28,x
 beq walk085_motion_done
 bmi walk085_left
 lda.l foes+16,x
 clc
 adc.b tcc__r5
 bra walk085_storex
walk085_left:
 lda.l foes+16,x
 sec
 sbc.b tcc__r5
walk085_storex:
 sta.l foes+16,x
walk085_motion_done:
 lda.l foes+16,x
 sec
 sbc.l camera
 cmp #32
 bpl +
 lda #1
 sta.l foes+28,x
 bra ++
+ cmp #225
 bmi ++
 lda #$ffff
 sta.l foes+28,x
++ lda.l foes+6,x
 ldx.b tcc__r2
 clc
 adc.l walkPhase085,x
 tax
 lda #120
 jsl fast__udiv082
 txa
 cmp #60
 bcc +
 eor #$ffff
 inc a
 clc
 adc #120
+ sta.b tcc__r3
 ; Flying flag, matching flying(kind), including the highway guard kind.
 ldx.b tcc__r1
 lda.l foes+8,x
 cmp #1
 beq walk085_flying
 cmp #3
 beq walk085_flying
 cmp #14
 bcs walk085_flying
 cmp #9
 bne walk085_ground
 lda.l stage
 cmp #5
 beq walk085_flying
walk085_ground:
 stz.b tcc__r4
 ldx.b tcc__r2
 lda.l pathMode,x
 cmp #1
 bne +
 lda.b tcc__r3
 lsr a
 lsr a
 bra walk085_ground_add
+ lda #0
 bra walk085_ground_add
walk085_flying:
 lda #1
 sta.b tcc__r4
 ldx.b tcc__r3
 lda.l walkWaveFive085,x
 and #255
 ldx.b tcc__r2
walk085_ground_add:
 clc
 adc.l pathBase,x
 cmp #197
 bcc +
 lda #196
+ ldx.b tcc__r1
 sta.l foes+18,x
 cmp #148
 bcc walk085_small
 lda.b tcc__r4
 bne walk085_small
 lda #56
 bra walk085_size
walk085_small:
 lda #40
walk085_size:
 sta.l foes+24,x
walk085_pose:
 ldx.b tcc__r2
 lda.l actorVisible098,x
 cmp #$ffff
 beq walk085_pose_done
 and #15
 cmp.l walkWanted097,x
 bne walk085_pose_done
 lda.l actorVisible098,x
 cmp.l walkSeen097,x
 beq walk085_pose_clock
 sta.l walkSeen097,x
 lda.l actorVisibleSince098,x
 sta.l walkStamp097,x
 bra walk085_pose_done
walk085_pose_clock:
 lda.l videoFrames
 sec
 sbc.l walkStamp097,x
 cmp #8
 bcc walk085_pose_done
 lda.l walkWanted097,x
 inc a
 cmp #8
 bcc walk085_pose_store
 lda.l walkLoops098,x
 inc a
 sta.l walkLoops098,x
 lda.l completedWalks098
 inc a
 sta.l completedWalks098
 lda #0
walk085_pose_store:
 sta.l walkWanted097,x
 lda #$ffff
 sta.l walkSeen097,x
walk085_pose_done:
 lda.l walkWanted097,x
 ldx.b tcc__r1
 sta.l foes+26,x
 lda.l foes+16,x
 sec
 sbc.l camera
 sec
 sbc #32
 sta.l foes,x
 lda.l foes+18,x
 sec
 sbc #64
 sta.l foes+2,x
 lda.l foes+12,x
 beq +
 dec a
 sta.l foes+12,x
+ lda #1
 sta.b tcc__r0
 plp
 rtl
highwayWalk087:
 ldx.b tcc__r2
 lda.l entryAge,x
 clc
 adc.l logicStep
 sta.l entryAge,x
 asl a
 asl a
 tax
 lda #5
 jsl fast__udiv082
 lda.b tcc__r9
 ldx.b tcc__r2
 clc
 adc.l highwayPhase087,x
 tax
 lda #120
 jsl fast__udiv082
 txa
 cmp #60
 bcc +
 eor #$ffff
 inc a
 clc
 adc #120
+ sta.b tcc__r3
 lsr a
 lsr a
 lsr a
 ldx.b tcc__r2
 clc
 adc.l pathBase,x
 ldx.b tcc__r1
 sta.l foes+18,x
 ldx.b tcc__r3
 lda #3
 jsl fast__udiv082
 lda.b tcc__r9
 sta.b tcc__r3
 ldx.b tcc__r2
 lda.l pathMode,x
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r4
 asl a
 asl a
 clc
 adc.b tcc__r4
 clc
 adc.b tcc__r3
 clc
 adc #48
 clc
 adc.l camera
 ldx.b tcc__r1
 sta.l foes+16,x
 lda #1
 sta.l foes+28,x
 ldx.b tcc__r2
 lda.l attackAt,x
 lsr a
 sta.b tcc__r3
 ldx.b tcc__r1
 lda.l foes+6,x
 cmp.b tcc__r3
 bcc +
 lda #56
 bra ++
+ lda #40
++ sta.l foes+24,x
 jmp walk085_pose
highwayPhase087:
 .dw 0,29,58,87
walk085_slow:
 lda #0
 sta.b tcc__r0
 plp
 rtl
walkPhase085:
 .dw 0,19,38,57
walkStep085:
 .db 0,0,0,0,0,1,1,1,1,1,2,2,2,2,2,3,3,3,3,3,4,4,4,4,4,5,5,5,5,5,6,6,6,6,6,7,7,7,7,7,8,8,8,8,8,9,9,9,9,9,10,10,10,10,10,11,11,11,11,11,12,12,12,12,12,13,13,13,13,13,14,14,14,14,14,15,15,15,15,15,16,16,16,16,16,17,17,17,17,17,18,18,18,18,18,19,19,19,19,19,20,20
walkRemainder085:
 .db 0,1,2,3,4,0,1,2,3,4,0,1,2,3,4,0,1,2,3,4,0,1,2,3,4,0,1,2,3,4,0,1,2,3,4,0,1,2,3,4,0,1,2,3,4,0,1,2,3,4,0,1,2,3,4,0,1,2,3,4,0,1,2,3,4,0,1,2,3,4,0,1,2,3,4,0,1,2,3,4,0,1,2,3,4,0,1,2,3,4,0,1,2,3,4,0,1,2,3,4,0,1
walkWaveFive085:
 .db 0,0,0,0,0,1,1,1,1,1,2,2,2,2,2,3,3,3,3,3,4,4,4,4,4,5,5,5,5,5,6,6,6,6,6,7,7,7,7,7,8,8,8,8,8,9,9,9,9,9,10,10,10,10,10,11,11,11,11,11,12,12
.ends
.section "depth_fast085" superfree priority 200
depthPriority:
 jml actorDepth101
.ends
.section "health_cache085" superfree priority 200
; Tail-call the complete implementation when a bar actually needs rebuilding.
healthBar:
 php
 rep #$30
 lda 5,s
 cmp #5
 bcs health085_slow
 asl a
 tax
 lda #1
 sta.l barSeen,x
 lda 7,s
 bmi health085_slow
 lsr a
 lsr a
 lsr a
 cmp.l barX,x
 bne health085_slow
 lda 9,s
 cmp #48
 bmi health085_slow
 cmp #185
 bpl health085_slow
 lsr a
 lsr a
 lsr a
 cmp.l barY,x
 bne health085_slow
 lda 11,s
 cmp.l barW,x
 bne health085_slow
 lda 13,s
 cmp.l barValue082,x
 bne health085_slow
 lda 15,s
 cmp.l barMaximum082,x
 bne health085_slow
 plp
 rtl
health085_slow:
 plp
 jml healthBarSlow085
.ends

; Shared exact item projection, called by drawing, supply timers and gun tests.
.section "item_projection085" superfree priority 200
itemPositionNative106:
 php
 rep #$30
 lda.l section
 beq +
 lda.l camera
 cmp #256
 bcc +
 lda #0
 sta.l itemSize
 lda #$fe00
 sta.l itemX
 plp
 rtl
+
 lda 5,s
 cmp #2
 bcc +
 plp
 jml itemPositionReference085
+
 lda #32
 sta.l itemSize
 lda #3
 sta.l itemDepth
 lda 7,s
 asl a
 tax
 lda.l chaseActive
 bne item085_road
 lda 5,s
 beq item085_badge
 lda.l supplyWY,x
 sta.l itemY
 lda.l supplyWX,x
 bra item085_fieldx
item085_badge:
 lda.l badgeWY,x
 sta.l itemY
 lda.l badgeWX,x
item085_fieldx:
 sta.b tcc__r1
 lda.l camera
 and #$fff8
 sta.b tcc__r2
 lda.b tcc__r1
 sec
 sbc.b tcc__r2
 sta.l itemX
 plp
 rtl
item085_road:
 lda 7,s
 sta.b tcc__r1
 lda 5,s
 beq item085_badgestart
 ; supply start = i * 28
 lda.b tcc__r1
 asl a
 asl a
 sta.b tcc__r2
 asl a
 asl a
 asl a
 sec
 sbc.b tcc__r2
 bra item085_start
item085_badgestart:
 lda.b tcc__r1
 beq item085_start
 cmp #1
 beq item085_start88
 lda #184
 bra item085_start
item085_start88:
 lda #72
item085_start:
 sta.b tcc__r2
 lda.l camera
 sec
 sbc.b tcc__r2
 bcc item085_outnear
 cmp #65
 bcc item085_in
item085_outnear:
 jmp item085_out
item085_in:
 tax
 lda.l itemSize085,x
 and #255
 sta.l itemSize
 sec
 sbc #8
 lsr a
 lsr a
 lsr a
 sta.l itemDepth
 lda.l itemY085,x
 and #255
 sta.l itemY
 lda.l itemOff085,x
 and #255
 sta.b tcc__r3
 lda 7,s
 clc
 adc 5,s
 and #1
 bne item085_positive
 lda #0
 sec
 sbc.b tcc__r3
 sta.b tcc__r3
item085_positive:
 stx.b tcc__r2
 lda.l roadBend
 clc
 adc #24
 sta.b tcc__r1
 ; curve row = (bend+24) * 65
 asl a
 asl a
 asl a
 asl a
 asl a
 asl a
 clc
 adc.b tcc__r1
 clc
 adc.b tcc__r2
 tax
 lda.l itemCurve085,x
 and #255
 cmp #128
 bcc item085_curvepositive
 ora #$ff00
item085_curvepositive:
 clc
 adc.b tcc__r3
 clc
 adc #112
 sta.l itemX
 lda 5,s
 beq item085_done
 lda 7,s
 asl a
 tax
 lda.l supplyType,x
 bne item085_done
 lda.l itemSize
 cmp #24
 bcs item085_done
 lda #24
 sta.l itemSize
item085_done:
 plp
 rtl
item085_out:
 lda #0
 sta.l itemSize
 plp
 rtl
.ends

.section "actor_visibility085" superfree priority 200
; Normal actor bounds: no far-pointer C arithmetic or duplicate clipping tests.
; Horizon growth keeps its complete C path and per-frame bounds.
actorVisibility085:
 php
 rep #$30
 lda 5,s
 asl a
 sta.b tcc__r5
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r4
 ldx.b tcc__r5
 lda.l entryActive098,x
 beq actorvis087_normal
 lda.l entryStyle098,x
 cmp #2
 bne actorvis087_normal
 ldx.b tcc__r4
 lda.l foes+8,x
 cmp #1
 beq actorvis087_kind1
 cmp #3
 beq actorvis087_kind3
 cmp #14
 beq actorvis087_kind14
 lda #entryBounds098_16
 sta.b tcc__r1
 lda #:entryBounds098_16
 bra actorvis087_entrybank
actorvis087_kind1:
 lda #entryBounds098_1
 sta.b tcc__r1
 lda #:entryBounds098_1
 bra actorvis087_entrybank
actorvis087_kind3:
 lda #entryBounds098_3
 sta.b tcc__r1
 lda #:entryBounds098_3
 bra actorvis087_entrybank
actorvis087_kind14:
 lda #entryBounds098_14
 sta.b tcc__r1
 lda #:entryBounds098_14
actorvis087_entrybank:
 sta.b tcc__r1h
 ldx.b tcc__r5
 lda.l entryFrame098,x
 asl a
 asl a
 sta.b tcc__r2
 jmp actorvis085_pointer
actorvis087_normal:
 lda.l actorShown,x
 asl a
 asl a
 sta.b tcc__r2
 lda #actorBounds
 sta.b tcc__r1
 lda #:actorBounds
 sta.b tcc__r1h
 lda.l stage
 cmp #5
 bne actorvis085_pointer
 lda.l actorShown,x
 and #$ffe0
 cmp #32
 beq actorvis085_moth
 cmp #448
 bne actorvis085_pointer
 lda #highwaySaucerBounds
 sta.b tcc__r1
 lda #:highwaySaucerBounds
 sta.b tcc__r1h
 bra actorvis085_special
actorvis085_moth:
 lda #highwayMothBounds
 sta.b tcc__r1
 lda #:highwayMothBounds
 sta.b tcc__r1h
actorvis085_special:
 lda.b tcc__r2
 and #127
 sta.b tcc__r2
actorvis085_pointer:
 lda.b tcc__r1
 clc
 adc.b tcc__r2
 sta.b tcc__r1
 ldy #0
 lda [tcc__r1],y
 and #255
 sta.b tcc__r2
 ldy #2
 lda [tcc__r1],y
 and #255
 sta.b tcc__r3
 ldx.b tcc__r4
 lda.l foes+28,x
 bpl actorvis085_noflip
 lda #63
 sec
 sbc.b tcc__r2
 pha
 lda #63
 sec
 sbc.b tcc__r3
 sta.b tcc__r2
 pla
 sta.b tcc__r3
actorvis085_noflip:
 lda.l foes,x
 clc
 adc.b tcc__r3
 bmi actorvis085_no
 lda.l foes,x
 clc
 adc.b tcc__r2
 cmp #256
 bpl actorvis085_no
 ldy #3
 lda [tcc__r1],y
 and #255
 clc
 adc.l foes+2,x
 cmp #48
 bmi actorvis085_no
 ldy #1
 lda [tcc__r1],y
 and #255
 clc
 adc.l foes+2,x
 cmp #224
 bpl actorvis085_no
 sec
 sbc #6
 sta.l actorBarY085
 ldx.b tcc__r5
 lda #1
 sta.l actorDraw098,x
 lda.l actorShown,x
 sta.l actorDrawFrame098,x
 lda #1
 bra actorvis085_return
actorvis085_no:
 lda #0
actorvis085_return:
 sta.b tcc__r0
 plp
 rtl
.ends

.section "hud_text085" superfree priority 200
text062:
 php
 rep #$30
 lda 5,s
 cmp #32
 bcs text085_done
 sta.b tcc__r0
 lda #32
 sec
 sbc.b tcc__r0
 cmp 13,s
 bcc text085_width
 lda 13,s
text085_width:
 sta.b tcc__r2
 beq text085_done
 lda 7,s
 cmp #28
 bcs text085_done
 asl a
 asl a
 asl a
 asl a
 asl a
 clc
 adc.b tcc__r0
 asl a
 tax
 lda 9,s
 sta.b tcc__r1
 lda 11,s
 sta.b tcc__r1h
 ldy #0
text085_letters:
 lda [tcc__r1],y
 and #255
 beq text085_padding
 clc
 adc #$3be0
 cmp.l scr_txt_font_map,x
 beq +
 sta.l scr_txt_font_map,x
 jsl arenaHudCell102
 sep #$20
 lda #1
 sta.l scr_txt_dirty
 rep #$20
+ inx
 inx
 iny
 dec.b tcc__r2
 bne text085_letters
 bra text085_done
text085_padding:
 lda #$3c00
 cmp.l scr_txt_font_map,x
 beq +
 sta.l scr_txt_font_map,x
 jsl arenaHudCell102
 sep #$20
 lda #1
 sta.l scr_txt_dirty
 rep #$20
+ inx
 inx
 dec.b tcc__r2
 bne text085_padding
text085_done:
 plp
 rtl
.ends
.section "projectile_hit085" superfree priority 200
boltHit085:
 php
 rep #$30
 lda 5,s
 asl a
 tax
 lda.l ax,x
 sta.b tcc__r1
 lda.l ay,x
 sta.b tcc__r2
 lda #0
 sta.b tcc__r3
 tax
boltHit085_loop:
 lda.l bolts+6,x
 beq boltHit085_next
 ; Delay is indexed by slot, while Bolt records are twenty bytes.
 phx
 lda.b tcc__r3
 asl a
 tax
 lda.l boltDelay,x
 sta.b tcc__r0
 plx
 lda.b tcc__r0
 bne boltHit085_next
 lda.b tcc__r1
 sec
 sbc.l bolts,x
 sec
 sbc #16
 bpl +
 eor #$ffff
 inc a
+ cmp #20
 bcs boltHit085_next
 lda.b tcc__r2
 sec
 sbc.l bolts+2,x
 sec
 sbc #16
 bpl +
 eor #$ffff
 inc a
+ cmp #20
 bcc boltHit085_found
boltHit085_next:
 txa
 clc
 adc #20
 tax
 inc.b tcc__r3
 lda.b tcc__r3
 cmp #6
 bcc boltHit085_loop
 lda #0
 bra boltHit085_return
boltHit085_found:
 lda.b tcc__r3
 inc a
boltHit085_return:
 sta.b tcc__r0
 plp
 rtl
.ends

.section "loot_hit085" superfree priority 200
lootHit085:
 php
 rep #$30
 lda 5,s
 asl a
 tax
 lda.l ax,x
 sta.b tcc__r1
 lda.l ay,x
 sta.b tcc__r2
 ldx #0
lootHit085_loop:
 lda.l lootActive096,x
 beq lootHit085_next
 lda.l lootAge096,x
 cmp #24
 bcc lootHit085_next
 lda.l lootWX096,x
 sec
 sbc.l camera
 sta.b tcc__r0
 lda.b tcc__r1
 sec
 sbc.b tcc__r0
 bpl +
 eor #$ffff
 inc a
+ cmp #13
 bcs lootHit085_next
 lda.l lootAge096,x
 cmp #60
 bcc lootHit085_young
 lda #12
 bra lootHit085_offset
lootHit085_young:
 phx
 tax
 lda.l lootFall085,x
 plx
 and #255
lootHit085_offset:
 clc
 adc.l lootY096,x
 sta.b tcc__r0
 lda.b tcc__r2
 sec
 sbc.b tcc__r0
 bpl +
 eor #$ffff
 inc a
+ cmp #13
 bcc lootHit085_found
lootHit085_next:
 inx
 inx
 cpx #8
 bcc lootHit085_loop
 lda #0
 bra lootHit085_return
lootHit085_found:
 txa
 lsr a
 inc a
lootHit085_return:
 sta.b tcc__r0
 plp
 rtl
lootFall085:
 .db 0,0,0,0,0,1,1,1,1,1,2,2,2,2,2,3,3,3,3,3,4,4,4,4,4,5,5,5,5,5,6,6,6,6,6,7,7,7,7,7,8,8,8,8,8,9,9,9,9,9,10,10,10,10,10,11,11,11,11,11
.ends

.section "feedback_tiles085" superfree priority 200
tag:
 php
 rep #$30
 lda 5,s
 cmp #25
 bcs tag085_fallback
 lda 7,s
 cmp #25
 bcc tag085_valid
tag085_fallback:
 plp
 jml tagReference085
tag085_valid:
 lda #6
 sta.b tcc__r2
 lda #3
 sta.b tcc__r3
 lda #$3c60
 sta.b tcc__r4
 lda 9,s
 beq +
 lda #8
 sta.b tcc__r2
 lda #1
 sta.b tcc__r3
 lda #$3c78
 sta.b tcc__r4
+ lda.b tcc__r2
 asl a
 sta.b tcc__r9
 lda #64
 sec
 sbc.b tcc__r9
 sta.b tcc__r9
 lda 7,s
 asl a
 asl a
 asl a
 asl a
 asl a
 clc
 adc 5,s
 asl a
 tax
tag085_row:
 lda.b tcc__r2
 sta.b tcc__r5
 lda.b tcc__r4
 sta.b tcc__r10
tag085_cell:
 lda 11,s
 bne tag085_show
 lda.l coverMap,x
 bne tag085_write
 lda #$3c00
 bra tag085_write
tag085_show:
 lda.b tcc__r10
tag085_write:
 cmp.l scr_txt_font_map,x
 beq +
 sta.l scr_txt_font_map,x
 jsl arenaHudCell102
 sep #$20
 lda #1
 sta.l scr_txt_dirty
 rep #$20
+ inx
 inx
 inc.b tcc__r10
 dec.b tcc__r5
 bne tag085_cell
 txa
 clc
 adc.b tcc__r9
 tax
 lda.b tcc__r4
 clc
 adc #8
 sta.b tcc__r4
 dec.b tcc__r3
 bne tag085_row
 plp
 rtl
.ends

.section "body_edges108" superfree priority 200
clipBodyEdges108:
 php
 sep #$20
 lda.l oamMemory+228
 bne +
 lda.l oamMemory+526
 and #4
 beq +
 lda #224
 sta.l oamMemory+229
+
 lda.l oamMemory+232
 bne +
 lda.l oamMemory+526
 and #16
 beq +
 lda #224
 sta.l oamMemory+233
+
 lda.l oamMemory+236
 bne +
 lda.l oamMemory+526
 and #64
 beq +
 lda #224
 sta.l oamMemory+237
+
 lda.l oamMemory+240
 bne +
 lda.l oamMemory+527
 and #1
 beq +
 lda #224
 sta.l oamMemory+241
+
 lda.l oamMemory+244
 bne +
 lda.l oamMemory+527
 and #4
 beq +
 lda #224
 sta.l oamMemory+245
+
 lda.l oamMemory+248
 bne +
 lda.l oamMemory+527
 and #16
 beq +
 lda #224
 sta.l oamMemory+249
+
 lda.l oamMemory+252
 bne +
 lda.l oamMemory+527
 and #64
 beq +
 lda #224
 sta.l oamMemory+253
+
 lda.l oamMemory+256
 bne +
 lda.l oamMemory+528
 and #1
 beq +
 lda #224
 sta.l oamMemory+257
+
 lda.l oamMemory+260
 bne +
 lda.l oamMemory+528
 and #4
 beq +
 lda #224
 sta.l oamMemory+261
+
 lda.l oamMemory+264
 bne +
 lda.l oamMemory+528
 and #16
 beq +
 lda #224
 sta.l oamMemory+265
+
 lda.l oamMemory+268
 bne +
 lda.l oamMemory+528
 and #64
 beq +
 lda #224
 sta.l oamMemory+269
+
 lda.l oamMemory+272
 bne +
 lda.l oamMemory+529
 and #1
 beq +
 lda #224
 sta.l oamMemory+273
+
 lda.l oamMemory+276
 bne +
 lda.l oamMemory+529
 and #4
 beq +
 lda #224
 sta.l oamMemory+277
+
 lda.l oamMemory+280
 bne +
 lda.l oamMemory+529
 and #16
 beq +
 lda #224
 sta.l oamMemory+281
+
 lda.l oamMemory+284
 bne +
 lda.l oamMemory+529
 and #64
 beq +
 lda #224
 sta.l oamMemory+285
+
 lda.l oamMemory+288
 bne +
 lda.l oamMemory+530
 and #1
 beq +
 lda #224
 sta.l oamMemory+289
+
 lda.l oamMemory+292
 bne +
 lda.l oamMemory+530
 and #4
 beq +
 lda #224
 sta.l oamMemory+293
+
 lda.l oamMemory+296
 bne +
 lda.l oamMemory+530
 and #16
 beq +
 lda #224
 sta.l oamMemory+297
+
 lda.l oamMemory+300
 bne +
 lda.l oamMemory+530
 and #64
 beq +
 lda #224
 sta.l oamMemory+301
+
 lda.l oamMemory+304
 bne +
 lda.l oamMemory+531
 and #1
 beq +
 lda #224
 sta.l oamMemory+305
+
 lda.l oamMemory+308
 bne +
 lda.l oamMemory+531
 and #4
 beq +
 lda #224
 sta.l oamMemory+309
+
 lda.l oamMemory+312
 bne +
 lda.l oamMemory+531
 and #16
 beq +
 lda #224
 sta.l oamMemory+313
+
 plp
 rtl
.ends
