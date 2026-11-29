.include "hdr.asm"
.BASE $00
.ramsection "boss_cache105_a" bank 127 slot 3
bossCache105A dsb 43008
.ends
.ramsection "boss_cache105_b" bank 126 slot 0
bossCache105B dsb 6144
.ends
.ramsection "budget_list105" bank 0 slot 1
budgetList105 dsb 214
budgetCount105 dsb 2
budgetAt105 dsb 2
.ends
.BASE $80
.section "active_budget105" superfree priority 200
budgetBatch085:
 php
 rep #$30
 lda.l perfBudget105
 bne +
 plp
 jml budgetReference105
+ phb
 sep #$20
 lda #$7e
 pha
 plb
 rep #$30
 ldx #0
 sep #$20
 lda.w oamMemory+1
 cmp #224
 bcs +
 rep #$20
 lda #0
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+5
 cmp #224
 bcs +
 rep #$20
 lda #2
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+9
 cmp #224
 bcs +
 rep #$20
 lda #4
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+13
 cmp #224
 bcs +
 rep #$20
 lda #6
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+17
 cmp #224
 bcs +
 rep #$20
 lda #8
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+41
 cmp #224
 bcs +
 rep #$20
 lda #10
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+45
 cmp #224
 bcs +
 rep #$20
 lda #12
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+49
 cmp #224
 bcs +
 rep #$20
 lda #14
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+53
 cmp #224
 bcs +
 rep #$20
 lda #16
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+57
 cmp #224
 bcs +
 rep #$20
 lda #18
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+61
 cmp #224
 bcs +
 rep #$20
 lda #20
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+153
 cmp #224
 bcs +
 rep #$20
 lda #22
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+157
 cmp #224
 bcs +
 rep #$20
 lda #24
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+161
 cmp #224
 bcs +
 rep #$20
 lda #26
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+165
 cmp #224
 bcs +
 rep #$20
 lda #28
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+169
 cmp #224
 bcs +
 rep #$20
 lda #30
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+173
 cmp #224
 bcs +
 rep #$20
 lda #32
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+177
 cmp #224
 bcs +
 rep #$20
 lda #34
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+181
 cmp #224
 bcs +
 rep #$20
 lda #36
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+497
 cmp #224
 bcs +
 rep #$20
 lda #38
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+501
 cmp #224
 bcs +
 rep #$20
 lda #40
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+505
 cmp #224
 bcs +
 rep #$20
 lda #42
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+509
 cmp #224
 bcs +
 rep #$20
 lda #44
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+185
 cmp #224
 bcs +
 rep #$20
 lda #46
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+189
 cmp #224
 bcs +
 rep #$20
 lda #48
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+193
 cmp #224
 bcs +
 rep #$20
 lda #50
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+197
 cmp #224
 bcs +
 rep #$20
 lda #52
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+25
 cmp #224
 bcs +
 rep #$20
 lda #54
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+29
 cmp #224
 bcs +
 rep #$20
 lda #56
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+149
 cmp #224
 bcs +
 rep #$20
 lda #58
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+205
 cmp #224
 bcs +
 rep #$20
 lda #60
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+209
 cmp #224
 bcs +
 rep #$20
 lda #62
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+213
 cmp #224
 bcs +
 rep #$20
 lda #64
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+217
 cmp #224
 bcs +
 rep #$20
 lda #66
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+221
 cmp #224
 bcs +
 rep #$20
 lda #68
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+225
 cmp #224
 bcs +
 rep #$20
 lda #70
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+481
 cmp #224
 bcs +
 rep #$20
 lda #72
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+485
 cmp #224
 bcs +
 rep #$20
 lda #74
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+489
 cmp #224
 bcs +
 rep #$20
 lda #76
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+493
 cmp #224
 bcs +
 rep #$20
 lda #78
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+137
 cmp #224
 bcs +
 rep #$20
 lda #80
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+141
 cmp #224
 bcs +
 rep #$20
 lda #82
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+145
 cmp #224
 bcs +
 rep #$20
 lda #84
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+21
 cmp #224
 bcs +
 rep #$20
 lda #86
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+317
 cmp #224
 bcs +
 rep #$20
 lda #88
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+321
 cmp #224
 bcs +
 rep #$20
 lda #90
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+33
 cmp #224
 bcs +
 rep #$20
 lda #92
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+37
 cmp #224
 bcs +
 rep #$20
 lda #94
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+201
 cmp #224
 bcs +
 rep #$20
 lda #96
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+341
 cmp #224
 bcs +
 rep #$20
 lda #98
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+345
 cmp #224
 bcs +
 rep #$20
 lda #100
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+353
 cmp #224
 bcs +
 rep #$20
 lda #102
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+357
 cmp #224
 bcs +
 rep #$20
 lda #104
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+361
 cmp #224
 bcs +
 rep #$20
 lda #106
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+365
 cmp #224
 bcs +
 rep #$20
 lda #108
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+369
 cmp #224
 bcs +
 rep #$20
 lda #110
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+373
 cmp #224
 bcs +
 rep #$20
 lda #112
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+377
 cmp #224
 bcs +
 rep #$20
 lda #114
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+381
 cmp #224
 bcs +
 rep #$20
 lda #116
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+385
 cmp #224
 bcs +
 rep #$20
 lda #118
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+409
 cmp #224
 bcs +
 rep #$20
 lda #120
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+433
 cmp #224
 bcs +
 rep #$20
 lda #122
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+389
 cmp #224
 bcs +
 rep #$20
 lda #124
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+393
 cmp #224
 bcs +
 rep #$20
 lda #126
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+397
 cmp #224
 bcs +
 rep #$20
 lda #128
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+401
 cmp #224
 bcs +
 rep #$20
 lda #130
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+405
 cmp #224
 bcs +
 rep #$20
 lda #132
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+413
 cmp #224
 bcs +
 rep #$20
 lda #134
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+417
 cmp #224
 bcs +
 rep #$20
 lda #136
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+421
 cmp #224
 bcs +
 rep #$20
 lda #138
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+425
 cmp #224
 bcs +
 rep #$20
 lda #140
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+429
 cmp #224
 bcs +
 rep #$20
 lda #142
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+437
 cmp #224
 bcs +
 rep #$20
 lda #144
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+441
 cmp #224
 bcs +
 rep #$20
 lda #146
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+445
 cmp #224
 bcs +
 rep #$20
 lda #148
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+449
 cmp #224
 bcs +
 rep #$20
 lda #150
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+453
 cmp #224
 bcs +
 rep #$20
 lda #152
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+65
 cmp #224
 bcs +
 rep #$20
 lda #154
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+69
 cmp #224
 bcs +
 rep #$20
 lda #156
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+73
 cmp #224
 bcs +
 rep #$20
 lda #158
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+77
 cmp #224
 bcs +
 rep #$20
 lda #160
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+81
 cmp #224
 bcs +
 rep #$20
 lda #162
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+85
 cmp #224
 bcs +
 rep #$20
 lda #164
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+89
 cmp #224
 bcs +
 rep #$20
 lda #166
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+93
 cmp #224
 bcs +
 rep #$20
 lda #168
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+97
 cmp #224
 bcs +
 rep #$20
 lda #170
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+101
 cmp #224
 bcs +
 rep #$20
 lda #172
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+105
 cmp #224
 bcs +
 rep #$20
 lda #174
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+109
 cmp #224
 bcs +
 rep #$20
 lda #176
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+113
 cmp #224
 bcs +
 rep #$20
 lda #178
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+117
 cmp #224
 bcs +
 rep #$20
 lda #180
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+121
 cmp #224
 bcs +
 rep #$20
 lda #182
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+125
 cmp #224
 bcs +
 rep #$20
 lda #184
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+129
 cmp #224
 bcs +
 rep #$20
 lda #186
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+133
 cmp #224
 bcs +
 rep #$20
 lda #188
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+457
 cmp #224
 bcs +
 rep #$20
 lda #190
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+461
 cmp #224
 bcs +
 rep #$20
 lda #192
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+465
 cmp #224
 bcs +
 rep #$20
 lda #194
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+469
 cmp #224
 bcs +
 rep #$20
 lda #196
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+473
 cmp #224
 bcs +
 rep #$20
 lda #198
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 lda.w oamMemory+477
 cmp #224
 bcs +
 rep #$20
 lda #200
 sta.w budgetList105,x
 inx
 inx
 sep #$20
+
 rep #$30
 lda.l boss
 beq budget108_ready
 sep #$20
 lda.w oamMemory+229
 cmp #224
 bcs +
 rep #$20
 lda #202
 sta.w budgetList105,x
 inx
 inx
+
 sep #$20
 lda.w oamMemory+233
 cmp #224
 bcs +
 rep #$20
 lda #204
 sta.w budgetList105,x
 inx
 inx
+
 sep #$20
 lda.w oamMemory+237
 cmp #224
 bcs +
 rep #$20
 lda #206
 sta.w budgetList105,x
 inx
 inx
+
 sep #$20
 lda.w oamMemory+241
 cmp #224
 bcs +
 rep #$20
 lda #208
 sta.w budgetList105,x
 inx
 inx
+
 sep #$20
 lda.w oamMemory+245
 cmp #224
 bcs +
 rep #$20
 lda #210
 sta.w budgetList105,x
 inx
 inx
+
 sep #$20
 lda.w oamMemory+249
 cmp #224
 bcs +
 rep #$20
 lda #212
 sta.w budgetList105,x
 inx
 inx
+
budget108_ready:
 rep #$30
 stx.w budgetCount105
 stz.w budgetAt105
budget105_object:
 ldx.w budgetAt105
 cpx.w budgetCount105
 bcc +
 jmp budget105_peaks
+ lda.w budgetList105,x
 tax
 stx.b tcc__r9
 lda.l budgetOffsets085,x
 sta.b tcc__r1
 tay
 sep #$20
 lda.w oamMemory+1,y
 cmp #224
 bcc +
 jmp budget105_next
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
 beq budget105_xok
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
 bcc budget105_xok
 jmp budget105_next
budget105_xok:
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
budget105_check:
 sep #$20
 lda.w tileBudget,x
 clc
 adc.b tcc__r4
 cmp #35
 bcs budget105_cull
 lda.w objectBudget,x
 cmp #32
 bcs budget105_cull
 rep #$20
 inx
 cpx.b tcc__r3
 bcc budget105_check
 beq budget105_check
 ldx.b tcc__r2
budget105_commit:
 sep #$20
 lda.w tileBudget,x
 clc
 adc.b tcc__r4
 sta.w tileBudget,x
 inc.w objectBudget,x
 rep #$20
 inx
 cpx.b tcc__r3
 bcc budget105_commit
 beq budget105_commit
 bra budget105_next
budget105_cull:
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
 bcc budget105_next
 cmp #38
 bcs budget105_next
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
budget105_next:
 rep #$30
 ldx.w budgetAt105
 inx
 inx
 stx.w budgetAt105
 jmp budget105_object
budget105_peaks:
 ldx #0
budget105_peaks_loop:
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
 bcc budget105_peaks_loop
 plb
 plp
 rtl
.ends

.section "scalar_native105" superfree priority 200
flying:
 php
 rep #$30
 lda.l perfNative105
 bne +
 plp
 jml flyingReference105
+ lda 5,s
 cmp #1
 beq scalar105_yes
 cmp #3
 beq scalar105_yes
 cmp #14
 bcs scalar105_yes
 cmp #9
 bne scalar105_no
 lda.l stage
 cmp #5
 beq scalar105_yes
scalar105_no:
 lda #0
 bra scalar105_return
scalar105_yes:
 lda #1
scalar105_return:
 sta.b tcc__r0
 plp
 rtl
enemyMaxHP:
 php
 rep #$30
 lda.l perfNative105
 bne +
 plp
 jml enemyMaxHPReference105
+ lda 5,s
 pha
 jsl flying
 pla
 lda.b tcc__r0
 bne scalar105_yes
 lda #2
 sta.b tcc__r0
 lda.l difficulty
 cmp #2
 bne +
 inc.b tcc__r0
+ lda 5,s
 beq scalar105_more
 cmp #11
 beq scalar105_more
 lda.l difficulty
 beq scalar105_done
 lda 5,s
 cmp #8
 beq scalar105_more
 cmp #10
 beq scalar105_more
 cmp #13
 bne scalar105_done
scalar105_more:
 inc.b tcc__r0
scalar105_done:
 plp
 rtl
floorDepth103:
 php
 rep #$30
 lda 5,s
 cmp.l giantSlot
 bne +
 pha
 jsl lungeDepth106
 pla
 plp
 rtl
+ plp
 php
 rep #$30
 lda.l perfNative105
 bne +
 plp
 jml floorDepthReference105
+ lda 5,s
 cmp.l giantSlot
 beq floor105_ground
 asl a
 tax
 lda.l entryActive098,x
 bne floor105_ground
 lda 5,s
 asl a
 asl a
 asl a
 asl a
 asl a
 tax
 lda.l foes+8,x
 pha
 jsl flying
 pla
 lda.b tcc__r0
 beq floor105_ground
 lda 5,s
 asl a
 tax
 lda.l pathBase,x
 bra floor105_return
floor105_ground:
 lda 5,s
 asl a
 asl a
 asl a
 asl a
 asl a
 tax
 lda.l foes+18,x
floor105_return:
 sta.b tcc__r0
 plp
 rtl
prepareFloor103:
 php
 rep #$30
 pea 0
 jsl floorDepth103
 pla
 lda.b tcc__r0
 sta.l floorY103+0
 pea 1
 jsl floorDepth103
 pla
 lda.b tcc__r0
 sta.l floorY103+2
 pea 2
 jsl floorDepth103
 pla
 lda.b tcc__r0
 sta.l floorY103+4
 pea 3
 jsl floorDepth103
 pla
 lda.b tcc__r0
 sta.l floorY103+6
 plp
 rtl
.ends

.section "geometry_cache105" superfree priority 200
actorDepth101:
 php
 rep #$30
 lda.l perfDepth105
 bne +
 plp
 jml actorDepthReference105
+ lda.l worldCount101
 bne +
 lda #2
 sta.b tcc__r0
 plp
 rtl
+ lda 5,s
 pha
 jsl floorDepth103
 pla
 lda.b tcc__r0
 sta.b tcc__r4
 lda 5,s
 asl a
 sta.b tcc__r9
 asl a
 asl a
 asl a
 asl a
 tax
 lda.l foes,x
 sta.b tcc__r1
 lda.l foes+2,x
 sta.b tcc__r2
 ldx.b tcc__r9
 lda.l depthValid105,x
 beq depth105_miss
 lda.l worldVersion105
 cmp.l depthWorld105,x
 bne depth105_miss
 lda.l worldCount101
 cmp.l depthCount105,x
 bne depth105_miss
 lda.b tcc__r1
 cmp.l depthX105,x
 bne depth105_miss
 lda.b tcc__r2
 cmp.l depthY105,x
 bne depth105_miss
 lda.b tcc__r4
 cmp.l depthFloor105,x
 bne depth105_miss
 lda.l depthHits105
 inc a
 sta.l depthHits105
 lda.l depthValue105,x
 sta.b tcc__r0
 plp
 rtl
depth105_miss:
 lda.b tcc__r1
 sta.l depthX105,x
 lda.b tcc__r2
 sta.l depthY105,x
 lda.b tcc__r4
 sta.l depthFloor105,x
 lda.l worldVersion105
 sta.l depthWorld105,x
 lda.l worldCount101
 sta.l depthCount105,x
 lda #1
 sta.l depthValid105,x
 lda.b tcc__r4
 pha
 pea 64
 pea 64
 lda.b tcc__r2
 pha
 lda.b tcc__r1
 pha
 jsl worldDepth101
 pla
 pla
 pla
 pla
 pla
 ldx.b tcc__r9
 lda.b tcc__r0
 sta.l depthValue105,x
 lda.l depthMisses105
 inc a
 sta.l depthMisses105
 plp
 rtl
occluded:
 php
 rep #$30
 lda.l perfDepth105
 bne +
 plp
 jml occludedReference105
+ lda.l chaseActive
 ora.l boss
 bne occlusion105_zero
 lda 5,s
 cmp.l giantSlot
 beq occlusion105_zero
 asl a
 asl a
 asl a
 asl a
 asl a
 tax
 lda.l foes+8,x
 pha
 jsl flying
 pla
 lda.b tcc__r0
 beq +
occlusion105_zero:
 lda #0
 sta.b tcc__r0
 plp
 rtl
+ lda 5,s
 asl a
 sta.b tcc__r9
 asl a
 asl a
 asl a
 asl a
 tax
 lda.l foes+18,x
 sta.b tcc__r1
 lda.l camera
 lsr a
 lsr a
 lsr a
 sta.b tcc__r2
 ldx.b tcc__r9
 lda.l occlusionValid105,x
 beq occlusion105_miss
 lda.l worldVersion105
 cmp.l occlusionWorld105,x
 bne occlusion105_miss
 lda.b tcc__r2
 cmp.l occlusionCamera105,x
 bne occlusion105_miss
 lda.b tcc__r1
 cmp.l occlusionGround105,x
 bne occlusion105_miss
 lda 7,s
 cmp.l occlusionX105,x
 bne occlusion105_miss
 lda 9,s
 cmp.l occlusionY105,x
 bne occlusion105_miss
 lda.l occlusionHits105
 inc a
 sta.l occlusionHits105
 lda.l occlusionValue105,x
 sta.b tcc__r0
 plp
 rtl
occlusion105_miss:
 lda.l worldVersion105
 sta.l occlusionWorld105,x
 lda.b tcc__r2
 sta.l occlusionCamera105,x
 lda.b tcc__r1
 sta.l occlusionGround105,x
 lda 7,s
 sta.l occlusionX105,x
 lda 9,s
 sta.l occlusionY105,x
 lda #1
 sta.l occlusionValid105,x
 phx
 lda 11,s
 pha
 lda 11,s
 pha
 lda 11,s
 pha
 jsl occludedReference105
 pla
 pla
 pla
 plx
 lda.b tcc__r0
 sta.l occlusionValue105,x
 lda.l occlusionMisses105
 inc a
 sta.l occlusionMisses105
 plp
 rtl
.ends
.section "cover_pixel105" superfree priority 200
coverPixel:
 php
 rep #$30
 lda.l perfNative105
 bne +
cover105_reference:
 plp
 jml coverPixelReference105
+ lda 5,s
 cmp #8
 bcs cover105_reference
 asl a
 tax
 lda.l coverWX,x
 bmi cover105_reference
 cmp #24
 bcc cover105_reference
 sec
 sbc #24
 lsr a
 lsr a
 lsr a
 sta.b tcc__r3
 lda.l camera
 lsr a
 lsr a
 lsr a
 sta.b tcc__r4
 lda.b tcc__r3
 sec
 sbc.b tcc__r4
 asl a
 asl a
 asl a
 sta.b tcc__r3
 lda 7,s
 sec
 sbc.b tcc__r3
 bmi cover105_zero_jump
 cmp #48
 bcs cover105_zero_jump
 sta.b tcc__r2
 lda.l coverY,x
 bmi cover105_reference
 and #$fff8
 sec
 sbc #24
 sta.b tcc__r3
 lda 9,s
 sec
 sbc.b tcc__r3
 bmi cover105_zero_jump
 cmp #24
 bcs cover105_zero_jump
 sta.b tcc__r3
 bra cover105_inside
cover105_zero_jump:
 jmp cover105_zero
cover105_inside:
 lda.b tcc__r3
 lsr a
 lsr a
 lsr a
 asl a
 asl a
 asl a
 sta.b tcc__r4
 asl a
 clc
 adc.b tcc__r4
 sta.b tcc__r4
 lda.l coverKind,x
 asl a
 sta.b tcc__r5
 asl a
 clc
 adc.b tcc__r5
 clc
 adc.b tcc__r4
 sta.b tcc__r4
 lda.b tcc__r2
 lsr a
 lsr a
 lsr a
 clc
 adc.b tcc__r4
 asl a
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r4
 lda.l stage
 cmp #7
 bcc +
 lda #6
+ asl a
 tax
 lda.l cover105_addresses,x
 clc
 adc.b tcc__r4
 sta.b tcc__r1
 lda.l cover105_banks,x
 sta.b tcc__r1h
 lda.b tcc__r2
 and #7
 tax
 lda.l cover105_masks,x
 and #255
 sta.b tcc__r5
 lda.b tcc__r3
 and #7
 asl a
 tay
 stz.b tcc__r0
 sep #$20
 lda [tcc__r1],y
 and.b tcc__r5
 beq +
 lda #1
 sta.b tcc__r0
+ iny
 lda [tcc__r1],y
 and.b tcc__r5
 beq +
 lda.b tcc__r0
 ora #2
 sta.b tcc__r0
+ rep #$20
 tya
 clc
 adc #15
 tay
 sep #$20
 lda [tcc__r1],y
 and.b tcc__r5
 beq +
 lda.b tcc__r0
 ora #4
 sta.b tcc__r0
+ iny
 lda [tcc__r1],y
 and.b tcc__r5
 beq +
 lda.b tcc__r0
 ora #8
 sta.b tcc__r0
+ rep #$30
 plp
 rtl
cover105_zero:
 lda #0
 sta.b tcc__r0
 plp
 rtl
cover105_addresses:
 .dw cover0,cover1,cover2,cover3,cover4,cover5,cover6
cover105_banks:
 .dw :cover0,:cover1,:cover2,:cover3,:cover4,:cover5,:cover6
cover105_masks:
 .db 128,64,32,16,8,4,2,1
.ends
.section "delete_bar105" superfree priority 200
deleteBar:
 php
 rep #$30
 lda.l perfNative105
 bne +
 jmp delete105_reference
+
 lda 5,s
 cmp #5
 bcc +
 jmp delete105_reference
+
 asl a
 sta.b tcc__r9
 tax
 lda.l hudBarGeneration105
 inc a
 sta.l hudBarGeneration105
 lda.l barY,x
 cmp #28
 bcs delete105_finish
 sta.b tcc__r2
 lda.l barX,x
 cmp #32
 bcs delete105_finish
 sta.b tcc__r1
 clc
 adc.l barW,x
 cmp #33
 bcc +
 ; Unsupported corrupt/out-of-row rectangles use the original clipped writer.
 lda.l hudBarGeneration105
 dec a
 sta.l hudBarGeneration105
 jmp delete105_reference
+ lda.l barW,x
 beq delete105_finish
 sta.b tcc__r4
 lda.b tcc__r2
 asl a
 asl a
 asl a
 asl a
 asl a
 clc
 adc.b tcc__r1
 asl a
 tax
delete105_loop:
 lda.l scr_txt_font_map,x
 and #1023
 cmp #144
 bcc delete105_next
 cmp #153
 bcs delete105_next
 lda.l coverMap,x
 bne +
 lda #$3c00
+ cmp.l scr_txt_font_map,x
 beq delete105_next
 sta.l scr_txt_font_map,x
 jsl arenaHudCell102
 sep #$20
 lda #1
 sta.l scr_txt_dirty
 rep #$20
delete105_next:
 inx
 inx
 dec.b tcc__r4
 bne delete105_loop
delete105_finish:
 ldx.b tcc__r9
 lda #99
 sta.l barX,x
 sta.l barY,x
 lda #0
 sta.l barW,x
 plp
 rtl
delete105_reference:
 plp
 jml deleteBarReference105
.ends

.section "popup_paint106" superfree priority 200
popupPaint106:
 php
 phb
 sep #$20
 lda #$7e
 pha
 plb
 rep #$30
 lda 6,s
 asl a
 sta.b tcc__r1
 asl a
 clc
 adc.b tcc__r1
 sta.b tcc__r2
 asl a
 sta.b tcc__r1
 lda 10,s
 asl a
 asl a
 asl a
 asl a
 asl a
 clc
 adc 8,s
 asl a
 sta.b tcc__r3
 lda 12,s
 sta.b tcc__r4
 lda 14,s
 sta.b tcc__r10
 stz.b tcc__r5
popup106_loop:
 lda.b tcc__r3
 tax
 lda.l scr_txt_font_map,x
 sta.b tcc__r9
 lda.b tcc__r5
 asl a
 clc
 adc.b tcc__r1
 tax
 lda.b tcc__r5
 cmp.b tcc__r10
 bcs popup106_under
 lda.l popupCells106,x
 cmp.b tcc__r9
 beq popup106_keep
popup106_under:
 lda.b tcc__r9
 sta.l popupUnder106,x
popup106_keep:
 phx
 lda.b tcc__r5
 clc
 adc.b tcc__r2
 tax
 sep #$20
 lda.l popupText106,x
 rep #$20
 and #255
 clc
 adc #$3be0
 plx
 sta.l popupCells106,x
 cmp.b tcc__r9
 beq popup106_next
 ldx.b tcc__r3
 sta.l scr_txt_font_map,x
 jsl arenaHudCell102
 sep #$20
 lda #1
 sta.l scr_txt_dirty
 rep #$20
popup106_next:
 inc.b tcc__r3
 inc.b tcc__r3
 inc.b tcc__r5
 lda.b tcc__r5
 cmp.b tcc__r4
 bcc popup106_loop
 plb
 plp
 rtl
.ends

.section "score_decimal106" superfree priority 200
formatScore106:
 php
 rep #$30
 lda 5,s
 asl a
 asl a
 tax
 lda.l scoreP,x
 sta.b tcc__r1
 lda.l scoreP+2,x
 sta.b tcc__r2
 stz.b tcc__r3
 ldx #0
 ldy #0
score106_digit:
 stz.b tcc__r4
score106_subtract:
 lda.b tcc__r2
 cmp.l scorePowers106+2,x
 bcc score106_ready
 bne score106_take
 lda.b tcc__r1
 cmp.l scorePowers106,x
 bcc score106_ready
score106_take:
 lda.b tcc__r1
 sec
 sbc.l scorePowers106,x
 sta.b tcc__r1
 lda.b tcc__r2
 sbc.l scorePowers106+2,x
 sta.b tcc__r2
 inc.b tcc__r4
 bra score106_subtract
score106_ready:
 lda.b tcc__r4
 bne score106_started
 lda.b tcc__r3
 bne score106_emit
 cpx #16
 bcc score106_next
score106_started:
 lda #1
 sta.b tcc__r3
score106_emit:
 lda.b tcc__r4
 clc
 adc #48
 phx
 tyx
 sep #$20
 sta.l hudScoreText106,x
 rep #$20
 plx
 iny
score106_next:
 inx
 inx
 inx
 inx
 cpx #40
 bcc score106_digit
 tyx
 sep #$20
 lda #0
 sta.l hudScoreText106,x
 rep #$20
 plp
 rtl
scorePowers106:
 .dd 1000000000,100000000,10000000,1000000,100000,10000,1000,100,10,1
.ends
.section "compose_score107" superfree priority 200
packScore107:
 php
 rep #$30
 lda 5,s
 asl a
 asl a
 asl a
 asl a
 asl a
 asl a
 asl a
 tax
 lda.l scoreSources107
 sta.b tcc__r1
 lda.l scoreSources107+2
 sta.b tcc__r1h
 lda.l scoreSources107+4
 sta.b tcc__r2
 lda.l scoreSources107+6
 sta.b tcc__r2h
 lda.l scoreSources107+8
 sta.b tcc__r3
 lda.l scoreSources107+10
 sta.b tcc__r3h
 lda.l scoreSources107+12
 sta.b tcc__r4
 lda.l scoreSources107+14
 sta.b tcc__r4h
 ldy #0
score107_copy:
 lda [tcc__r1],y
 ora [tcc__r2],y
 ora [tcc__r3],y
 ora [tcc__r4],y
 sta.l popupBuffer107,x
 inx
 inx
 iny
 iny
 cpy #128
 bne score107_copy
 plp
 rtl
.ends
