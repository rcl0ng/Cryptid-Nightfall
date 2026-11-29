.include "hdr.asm"
.section "depth_order100" superfree priority 200
sortNative100:
 php
 rep #$30
 lda.l oamMemory+228
 sta.l sortBackup100+0
 lda.l oamMemory+230
 sta.l sortBackup100+2
 lda.l oamMemory+232
 sta.l sortBackup100+4
 lda.l oamMemory+234
 sta.l sortBackup100+6
 lda.l oamMemory+236
 sta.l sortBackup100+8
 lda.l oamMemory+238
 sta.l sortBackup100+10
 lda.l oamMemory+240
 sta.l sortBackup100+12
 lda.l oamMemory+242
 sta.l sortBackup100+14
 lda.l oamMemory+244
 sta.l sortBackup100+16
 lda.l oamMemory+246
 sta.l sortBackup100+18
 lda.l oamMemory+248
 sta.l sortBackup100+20
 lda.l oamMemory+250
 sta.l sortBackup100+22
 lda.l oamMemory+252
 sta.l sortBackup100+24
 lda.l oamMemory+254
 sta.l sortBackup100+26
 lda.l oamMemory+256
 sta.l sortBackup100+28
 lda.l oamMemory+258
 sta.l sortBackup100+30
 lda.l oamMemory+260
 sta.l sortBackup100+32
 lda.l oamMemory+262
 sta.l sortBackup100+34
 lda.l oamMemory+264
 sta.l sortBackup100+36
 lda.l oamMemory+266
 sta.l sortBackup100+38
 lda.l oamMemory+268
 sta.l sortBackup100+40
 lda.l oamMemory+270
 sta.l sortBackup100+42
 lda.l oamMemory+272
 sta.l sortBackup100+44
 lda.l oamMemory+274
 sta.l sortBackup100+46
 lda.l oamMemory+276
 sta.l sortBackup100+48
 lda.l oamMemory+278
 sta.l sortBackup100+50
 lda.l oamMemory+280
 sta.l sortBackup100+52
 lda.l oamMemory+282
 sta.l sortBackup100+54
 lda.l oamMemory+284
 sta.l sortBackup100+56
 lda.l oamMemory+286
 sta.l sortBackup100+58
 lda.l oamMemory+288
 sta.l sortBackup100+60
 lda.l oamMemory+290
 sta.l sortBackup100+62
 lda.l oamMemory+292
 sta.l sortBackup100+64
 lda.l oamMemory+294
 sta.l sortBackup100+66
 lda.l oamMemory+296
 sta.l sortBackup100+68
 lda.l oamMemory+298
 sta.l sortBackup100+70
 lda.l oamMemory+300
 sta.l sortBackup100+72
 lda.l oamMemory+302
 sta.l sortBackup100+74
 lda.l oamMemory+304
 sta.l sortBackup100+76
 lda.l oamMemory+306
 sta.l sortBackup100+78
 lda.l oamMemory+308
 sta.l sortBackup100+80
 lda.l oamMemory+310
 sta.l sortBackup100+82
 lda.l oamMemory+312
 sta.l sortBackup100+84
 lda.l oamMemory+314
 sta.l sortBackup100+86
 lda.l oamMemory+352
 sta.l sortBackup100+88
 lda.l oamMemory+354
 sta.l sortBackup100+90
 lda.l oamMemory+356
 sta.l sortBackup100+92
 lda.l oamMemory+358
 sta.l sortBackup100+94
 lda.l oamMemory+360
 sta.l sortBackup100+96
 lda.l oamMemory+362
 sta.l sortBackup100+98
 lda.l oamMemory+364
 sta.l sortBackup100+100
 lda.l oamMemory+366
 sta.l sortBackup100+102
 lda.l oamMemory+368
 sta.l sortBackup100+104
 lda.l oamMemory+370
 sta.l sortBackup100+106
 lda.l oamMemory+372
 sta.l sortBackup100+108
 lda.l oamMemory+374
 sta.l sortBackup100+110
 lda.l oamMemory+376
 sta.l sortBackup100+112
 lda.l oamMemory+378
 sta.l sortBackup100+114
 lda.l oamMemory+380
 sta.l sortBackup100+116
 lda.l oamMemory+382
 sta.l sortBackup100+118
 lda.l oamMemory+526
 sta.l sortBackup100+120
 lda.l oamMemory+528
 sta.l sortBackup100+122
 lda.l oamMemory+530
 sta.l sortBackup100+124
 lda.l oamMemory+532
 sta.l sortBackup100+126
 lda.l oamMemory+534
 sta.l sortBackup100+128
 sep #$20
 lda.l oamMemory+526
 lsr a
 lsr a
 and #3
 sta.l sortPair100+0
 lda.l oamMemory+526
 lsr a
 lsr a
 lsr a
 lsr a
 and #3
 sta.l sortPair100+1
 lda.l oamMemory+526
 lsr a
 lsr a
 lsr a
 lsr a
 lsr a
 lsr a
 and #3
 sta.l sortPair100+2
 lda.l oamMemory+527
 and #3
 sta.l sortPair100+3
 lda.l oamMemory+527
 lsr a
 lsr a
 and #3
 sta.l sortPair100+4
 lda.l oamMemory+527
 lsr a
 lsr a
 lsr a
 lsr a
 and #3
 sta.l sortPair100+5
 lda.l oamMemory+527
 lsr a
 lsr a
 lsr a
 lsr a
 lsr a
 lsr a
 and #3
 sta.l sortPair100+6
 lda.l oamMemory+528
 and #3
 sta.l sortPair100+7
 lda.l oamMemory+528
 lsr a
 lsr a
 and #3
 sta.l sortPair100+8
 lda.l oamMemory+528
 lsr a
 lsr a
 lsr a
 lsr a
 and #3
 sta.l sortPair100+9
 lda.l oamMemory+528
 lsr a
 lsr a
 lsr a
 lsr a
 lsr a
 lsr a
 and #3
 sta.l sortPair100+10
 lda.l oamMemory+529
 and #3
 sta.l sortPair100+11
 lda.l oamMemory+529
 lsr a
 lsr a
 and #3
 sta.l sortPair100+12
 lda.l oamMemory+529
 lsr a
 lsr a
 lsr a
 lsr a
 and #3
 sta.l sortPair100+13
 lda.l oamMemory+529
 lsr a
 lsr a
 lsr a
 lsr a
 lsr a
 lsr a
 and #3
 sta.l sortPair100+14
 lda.l oamMemory+530
 and #3
 sta.l sortPair100+15
 lda.l oamMemory+530
 lsr a
 lsr a
 and #3
 sta.l sortPair100+16
 lda.l oamMemory+530
 lsr a
 lsr a
 lsr a
 lsr a
 and #3
 sta.l sortPair100+17
 lda.l oamMemory+530
 lsr a
 lsr a
 lsr a
 lsr a
 lsr a
 lsr a
 and #3
 sta.l sortPair100+18
 lda.l oamMemory+531
 and #3
 sta.l sortPair100+19
 lda.l oamMemory+531
 lsr a
 lsr a
 and #3
 sta.l sortPair100+20
 lda.l oamMemory+531
 lsr a
 lsr a
 lsr a
 lsr a
 and #3
 sta.l sortPair100+21
 lda.l oamMemory+534
 and #3
 sta.l sortPair100+22
 lda.l oamMemory+534
 lsr a
 lsr a
 and #3
 sta.l sortPair100+23
 lda.l oamMemory+534
 lsr a
 lsr a
 lsr a
 lsr a
 and #3
 sta.l sortPair100+24
 lda.l oamMemory+534
 lsr a
 lsr a
 lsr a
 lsr a
 lsr a
 lsr a
 and #3
 sta.l sortPair100+25
 lda.l oamMemory+535
 and #3
 sta.l sortPair100+26
 lda.l oamMemory+535
 lsr a
 lsr a
 and #3
 sta.l sortPair100+27
 lda.l oamMemory+535
 lsr a
 lsr a
 lsr a
 lsr a
 and #3
 sta.l sortPair100+28
 lda.l oamMemory+535
 lsr a
 lsr a
 lsr a
 lsr a
 lsr a
 lsr a
 and #3
 sta.l sortPair100+29
 rep #$30
 lda.l sortSource100+0
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+228
 lda.l sortBackup100+2,x
 sta.l oamMemory+230
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+526
 and #243
 ora.b tcc__r0
 sta.l oamMemory+526
 rep #$30
 lda.l sortSource100+2
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+232
 lda.l sortBackup100+2,x
 sta.l oamMemory+234
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+526
 and #207
 ora.b tcc__r0
 sta.l oamMemory+526
 rep #$30
 lda.l sortSource100+4
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+236
 lda.l sortBackup100+2,x
 sta.l oamMemory+238
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+526
 and #63
 ora.b tcc__r0
 sta.l oamMemory+526
 rep #$30
 lda.l sortSource100+6
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+240
 lda.l sortBackup100+2,x
 sta.l oamMemory+242
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 sta.b tcc__r0
 lda.l oamMemory+527
 and #252
 ora.b tcc__r0
 sta.l oamMemory+527
 rep #$30
 lda.l sortSource100+8
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+244
 lda.l sortBackup100+2,x
 sta.l oamMemory+246
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+527
 and #243
 ora.b tcc__r0
 sta.l oamMemory+527
 rep #$30
 lda.l sortSource100+10
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+248
 lda.l sortBackup100+2,x
 sta.l oamMemory+250
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+527
 and #207
 ora.b tcc__r0
 sta.l oamMemory+527
 rep #$30
 lda.l sortSource100+12
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+252
 lda.l sortBackup100+2,x
 sta.l oamMemory+254
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+527
 and #63
 ora.b tcc__r0
 sta.l oamMemory+527
 rep #$30
 lda.l sortSource100+14
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+256
 lda.l sortBackup100+2,x
 sta.l oamMemory+258
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 sta.b tcc__r0
 lda.l oamMemory+528
 and #252
 ora.b tcc__r0
 sta.l oamMemory+528
 rep #$30
 lda.l sortSource100+16
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+260
 lda.l sortBackup100+2,x
 sta.l oamMemory+262
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+528
 and #243
 ora.b tcc__r0
 sta.l oamMemory+528
 rep #$30
 lda.l sortSource100+18
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+264
 lda.l sortBackup100+2,x
 sta.l oamMemory+266
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+528
 and #207
 ora.b tcc__r0
 sta.l oamMemory+528
 rep #$30
 lda.l sortSource100+20
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+268
 lda.l sortBackup100+2,x
 sta.l oamMemory+270
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+528
 and #63
 ora.b tcc__r0
 sta.l oamMemory+528
 rep #$30
 lda.l sortSource100+22
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+272
 lda.l sortBackup100+2,x
 sta.l oamMemory+274
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 sta.b tcc__r0
 lda.l oamMemory+529
 and #252
 ora.b tcc__r0
 sta.l oamMemory+529
 rep #$30
 lda.l sortSource100+24
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+276
 lda.l sortBackup100+2,x
 sta.l oamMemory+278
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+529
 and #243
 ora.b tcc__r0
 sta.l oamMemory+529
 rep #$30
 lda.l sortSource100+26
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+280
 lda.l sortBackup100+2,x
 sta.l oamMemory+282
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+529
 and #207
 ora.b tcc__r0
 sta.l oamMemory+529
 rep #$30
 lda.l sortSource100+28
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+284
 lda.l sortBackup100+2,x
 sta.l oamMemory+286
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+529
 and #63
 ora.b tcc__r0
 sta.l oamMemory+529
 rep #$30
 lda.l sortSource100+30
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+288
 lda.l sortBackup100+2,x
 sta.l oamMemory+290
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 sta.b tcc__r0
 lda.l oamMemory+530
 and #252
 ora.b tcc__r0
 sta.l oamMemory+530
 rep #$30
 lda.l sortSource100+32
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+292
 lda.l sortBackup100+2,x
 sta.l oamMemory+294
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+530
 and #243
 ora.b tcc__r0
 sta.l oamMemory+530
 rep #$30
 lda.l sortSource100+34
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+296
 lda.l sortBackup100+2,x
 sta.l oamMemory+298
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+530
 and #207
 ora.b tcc__r0
 sta.l oamMemory+530
 rep #$30
 lda.l sortSource100+36
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+300
 lda.l sortBackup100+2,x
 sta.l oamMemory+302
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+530
 and #63
 ora.b tcc__r0
 sta.l oamMemory+530
 rep #$30
 lda.l sortSource100+38
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+304
 lda.l sortBackup100+2,x
 sta.l oamMemory+306
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 sta.b tcc__r0
 lda.l oamMemory+531
 and #252
 ora.b tcc__r0
 sta.l oamMemory+531
 rep #$30
 lda.l sortSource100+40
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+308
 lda.l sortBackup100+2,x
 sta.l oamMemory+310
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+531
 and #243
 ora.b tcc__r0
 sta.l oamMemory+531
 rep #$30
 lda.l sortSource100+42
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+312
 lda.l sortBackup100+2,x
 sta.l oamMemory+314
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+531
 and #207
 ora.b tcc__r0
 sta.l oamMemory+531
 rep #$30
 lda.l sortSource100+44
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+352
 lda.l sortBackup100+2,x
 sta.l oamMemory+354
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 sta.b tcc__r0
 lda.l oamMemory+534
 and #252
 ora.b tcc__r0
 sta.l oamMemory+534
 rep #$30
 lda.l sortSource100+46
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+356
 lda.l sortBackup100+2,x
 sta.l oamMemory+358
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+534
 and #243
 ora.b tcc__r0
 sta.l oamMemory+534
 rep #$30
 lda.l sortSource100+48
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+360
 lda.l sortBackup100+2,x
 sta.l oamMemory+362
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+534
 and #207
 ora.b tcc__r0
 sta.l oamMemory+534
 rep #$30
 lda.l sortSource100+50
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+364
 lda.l sortBackup100+2,x
 sta.l oamMemory+366
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+534
 and #63
 ora.b tcc__r0
 sta.l oamMemory+534
 rep #$30
 lda.l sortSource100+52
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+368
 lda.l sortBackup100+2,x
 sta.l oamMemory+370
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 sta.b tcc__r0
 lda.l oamMemory+535
 and #252
 ora.b tcc__r0
 sta.l oamMemory+535
 rep #$30
 lda.l sortSource100+54
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+372
 lda.l sortBackup100+2,x
 sta.l oamMemory+374
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+535
 and #243
 ora.b tcc__r0
 sta.l oamMemory+535
 rep #$30
 lda.l sortSource100+56
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+376
 lda.l sortBackup100+2,x
 sta.l oamMemory+378
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+535
 and #207
 ora.b tcc__r0
 sta.l oamMemory+535
 rep #$30
 lda.l sortSource100+58
 tax
 lda.l sortBackup100,x
 sta.l oamMemory+380
 lda.l sortBackup100+2,x
 sta.l oamMemory+382
 txa
 lsr a
 lsr a
 tax
 sep #$20
 lda.l sortPair100,x
 asl a
 asl a
 asl a
 asl a
 asl a
 asl a
 sta.b tcc__r0
 lda.l oamMemory+535
 and #63
 ora.b tcc__r0
 sta.l oamMemory+535
 rep #$30
 plp
 rtl
restoreNative100:
 php
 rep #$30
 lda.l sortBackup100+0
 sta.l oamMemory+228
 lda.l sortBackup100+2
 sta.l oamMemory+230
 lda.l sortBackup100+4
 sta.l oamMemory+232
 lda.l sortBackup100+6
 sta.l oamMemory+234
 lda.l sortBackup100+8
 sta.l oamMemory+236
 lda.l sortBackup100+10
 sta.l oamMemory+238
 lda.l sortBackup100+12
 sta.l oamMemory+240
 lda.l sortBackup100+14
 sta.l oamMemory+242
 lda.l sortBackup100+16
 sta.l oamMemory+244
 lda.l sortBackup100+18
 sta.l oamMemory+246
 lda.l sortBackup100+20
 sta.l oamMemory+248
 lda.l sortBackup100+22
 sta.l oamMemory+250
 lda.l sortBackup100+24
 sta.l oamMemory+252
 lda.l sortBackup100+26
 sta.l oamMemory+254
 lda.l sortBackup100+28
 sta.l oamMemory+256
 lda.l sortBackup100+30
 sta.l oamMemory+258
 lda.l sortBackup100+32
 sta.l oamMemory+260
 lda.l sortBackup100+34
 sta.l oamMemory+262
 lda.l sortBackup100+36
 sta.l oamMemory+264
 lda.l sortBackup100+38
 sta.l oamMemory+266
 lda.l sortBackup100+40
 sta.l oamMemory+268
 lda.l sortBackup100+42
 sta.l oamMemory+270
 lda.l sortBackup100+44
 sta.l oamMemory+272
 lda.l sortBackup100+46
 sta.l oamMemory+274
 lda.l sortBackup100+48
 sta.l oamMemory+276
 lda.l sortBackup100+50
 sta.l oamMemory+278
 lda.l sortBackup100+52
 sta.l oamMemory+280
 lda.l sortBackup100+54
 sta.l oamMemory+282
 lda.l sortBackup100+56
 sta.l oamMemory+284
 lda.l sortBackup100+58
 sta.l oamMemory+286
 lda.l sortBackup100+60
 sta.l oamMemory+288
 lda.l sortBackup100+62
 sta.l oamMemory+290
 lda.l sortBackup100+64
 sta.l oamMemory+292
 lda.l sortBackup100+66
 sta.l oamMemory+294
 lda.l sortBackup100+68
 sta.l oamMemory+296
 lda.l sortBackup100+70
 sta.l oamMemory+298
 lda.l sortBackup100+72
 sta.l oamMemory+300
 lda.l sortBackup100+74
 sta.l oamMemory+302
 lda.l sortBackup100+76
 sta.l oamMemory+304
 lda.l sortBackup100+78
 sta.l oamMemory+306
 lda.l sortBackup100+80
 sta.l oamMemory+308
 lda.l sortBackup100+82
 sta.l oamMemory+310
 lda.l sortBackup100+84
 sta.l oamMemory+312
 lda.l sortBackup100+86
 sta.l oamMemory+314
 lda.l sortBackup100+88
 sta.l oamMemory+352
 lda.l sortBackup100+90
 sta.l oamMemory+354
 lda.l sortBackup100+92
 sta.l oamMemory+356
 lda.l sortBackup100+94
 sta.l oamMemory+358
 lda.l sortBackup100+96
 sta.l oamMemory+360
 lda.l sortBackup100+98
 sta.l oamMemory+362
 lda.l sortBackup100+100
 sta.l oamMemory+364
 lda.l sortBackup100+102
 sta.l oamMemory+366
 lda.l sortBackup100+104
 sta.l oamMemory+368
 lda.l sortBackup100+106
 sta.l oamMemory+370
 lda.l sortBackup100+108
 sta.l oamMemory+372
 lda.l sortBackup100+110
 sta.l oamMemory+374
 lda.l sortBackup100+112
 sta.l oamMemory+376
 lda.l sortBackup100+114
 sta.l oamMemory+378
 lda.l sortBackup100+116
 sta.l oamMemory+380
 lda.l sortBackup100+118
 sta.l oamMemory+382
 lda.l sortBackup100+120
 sta.l oamMemory+526
 lda.l sortBackup100+122
 sta.l oamMemory+528
 lda.l sortBackup100+124
 sta.l oamMemory+530
 lda.l sortBackup100+126
 sta.l oamMemory+532
 lda.l sortBackup100+128
 sta.l oamMemory+534
 plp
 rtl
restoreOrder100:
 php
 rep #$30
 lda.l sortOn100
 beq +
 jsl restoreNative100
 lda #0
 sta.l sortOn100
+ plp
 rtl
sortBodiesNative103:
 php
 rep #$30
 lda.l boss
 beq +
 jmp sort101_done
+ lda.l state
 cmp #3
 beq +
 jmp sort101_done
+ lda #0
 sta.b tcc__r5
 lda #0
 sta.l sortKey100+0
 lda #0
 sta.l sortGroup100+0
 lda #0
 sta.l sortKey100+2
 lda #6
 sta.l sortGroup100+2
 lda #0
 sta.l sortKey100+4
 lda #10
 sta.l sortGroup100+4
 lda #0
 sta.l sortKey100+6
 lda #14
 sta.l sortGroup100+6
 lda #0
 sta.l sortKey100+8
 lda #18
 sta.l sortGroup100+8
 lda #0
 sta.l sortKey100+10
 lda #22
 sta.l sortGroup100+10
 lda #0
 sta.l sortKey100+12
 lda #23
 sta.l sortGroup100+12
 lda #0
 sta.l sortKey100+14
 lda #24
 sta.l sortGroup100+14
 lda #0
 sta.l sortKey100+16
 lda #25
 sta.l sortGroup100+16
 lda #0
 sta.l sortKey100+18
 lda #26
 sta.l sortGroup100+18
 lda #0
 sta.l sortKey100+20
 lda #27
 sta.l sortGroup100+20
 lda #0
 sta.l sortKey100+22
 lda #28
 sta.l sortGroup100+22
 lda #0
 sta.l sortKey100+24
 lda #29
 sta.l sortGroup100+24
 lda.l foes+10
 cmp #1
 bne sort101_skip0
 lda.l giantSlot
 cmp #0
 beq sort101_skip0
 lda.l actorDraw098+0
 beq sort101_skip0
 lda.l floorY103+0
 sta.l sortKey100+2
 inc.b tcc__r5
sort101_skip0:
 lda.l foes+42
 cmp #1
 bne sort101_skip1
 lda.l giantSlot
 cmp #1
 beq sort101_skip1
 lda.l actorDraw098+2
 beq sort101_skip1
 lda.l floorY103+2
 sta.l sortKey100+4
 inc.b tcc__r5
sort101_skip1:
 lda.l foes+74
 cmp #1
 bne sort101_skip2
 lda.l giantSlot
 cmp #2
 beq sort101_skip2
 lda.l actorDraw098+4
 beq sort101_skip2
 lda.l floorY103+4
 sta.l sortKey100+6
 inc.b tcc__r5
sort101_skip2:
 lda.l foes+106
 cmp #1
 bne sort101_skip3
 lda.l giantSlot
 cmp #3
 beq sort101_skip3
 lda.l actorDraw098+6
 beq sort101_skip3
 lda.l floorY103+6
 sta.l sortKey100+8
 inc.b tcc__r5
sort101_skip3:
 lda.l giantSlot
 cmp #4
 bcs +
 lda.l growFrame
 cmp #99
 beq +
 lda.l giantSlot
 asl a
 asl a
 asl a
 asl a
 asl a
 tax
 lda.l giantSlot
 asl a
 tax
 lda.l floorY103,x
 sta.l sortKey100
 inc.b tcc__r5
+
 lda.l roadDepth101+0
 sta.l sortKey100+10
 beq +
 inc.b tcc__r5
+
 lda.l roadDepth101+2
 sta.l sortKey100+12
 beq +
 inc.b tcc__r5
+
 lda.l roadDepth101+4
 sta.l sortKey100+14
 beq +
 inc.b tcc__r5
+
 lda.l roadDepth101+6
 sta.l sortKey100+16
 beq +
 inc.b tcc__r5
+
 lda.l roadDepth101+8
 sta.l sortKey100+18
 beq +
 inc.b tcc__r5
+
 lda.l roadDepth101+10
 sta.l sortKey100+20
 beq +
 inc.b tcc__r5
+
 lda.l roadDepth101+12
 sta.l sortKey100+22
 beq +
 inc.b tcc__r5
+
 lda.l roadDepth101+14
 sta.l sortKey100+24
 beq +
 inc.b tcc__r5
+
 lda.b tcc__r5
 cmp #2
 bcs +
 jmp sort101_done
+
 lda.l sortKey100+0
 cmp.l sortKey100+2
 bcs +
 pha
 lda.l sortKey100+2
 sta.l sortKey100+0
 pla
 sta.l sortKey100+2
 lda.l sortGroup100+0
 pha
 lda.l sortGroup100+2
 sta.l sortGroup100+0
 pla
 sta.l sortGroup100+2
+
 lda.l sortKey100+2
 cmp.l sortKey100+4
 bcs +
 pha
 lda.l sortKey100+4
 sta.l sortKey100+2
 pla
 sta.l sortKey100+4
 lda.l sortGroup100+2
 pha
 lda.l sortGroup100+4
 sta.l sortGroup100+2
 pla
 sta.l sortGroup100+4
+
 lda.l sortKey100+0
 cmp.l sortKey100+2
 bcs +
 pha
 lda.l sortKey100+2
 sta.l sortKey100+0
 pla
 sta.l sortKey100+2
 lda.l sortGroup100+0
 pha
 lda.l sortGroup100+2
 sta.l sortGroup100+0
 pla
 sta.l sortGroup100+2
+
 lda.l sortKey100+4
 cmp.l sortKey100+6
 bcs +
 pha
 lda.l sortKey100+6
 sta.l sortKey100+4
 pla
 sta.l sortKey100+6
 lda.l sortGroup100+4
 pha
 lda.l sortGroup100+6
 sta.l sortGroup100+4
 pla
 sta.l sortGroup100+6
+
 lda.l sortKey100+2
 cmp.l sortKey100+4
 bcs +
 pha
 lda.l sortKey100+4
 sta.l sortKey100+2
 pla
 sta.l sortKey100+4
 lda.l sortGroup100+2
 pha
 lda.l sortGroup100+4
 sta.l sortGroup100+2
 pla
 sta.l sortGroup100+4
+
 lda.l sortKey100+0
 cmp.l sortKey100+2
 bcs +
 pha
 lda.l sortKey100+2
 sta.l sortKey100+0
 pla
 sta.l sortKey100+2
 lda.l sortGroup100+0
 pha
 lda.l sortGroup100+2
 sta.l sortGroup100+0
 pla
 sta.l sortGroup100+2
+
 lda.l sortKey100+6
 cmp.l sortKey100+8
 bcs +
 pha
 lda.l sortKey100+8
 sta.l sortKey100+6
 pla
 sta.l sortKey100+8
 lda.l sortGroup100+6
 pha
 lda.l sortGroup100+8
 sta.l sortGroup100+6
 pla
 sta.l sortGroup100+8
+
 lda.l sortKey100+4
 cmp.l sortKey100+6
 bcs +
 pha
 lda.l sortKey100+6
 sta.l sortKey100+4
 pla
 sta.l sortKey100+6
 lda.l sortGroup100+4
 pha
 lda.l sortGroup100+6
 sta.l sortGroup100+4
 pla
 sta.l sortGroup100+6
+
 lda.l sortKey100+2
 cmp.l sortKey100+4
 bcs +
 pha
 lda.l sortKey100+4
 sta.l sortKey100+2
 pla
 sta.l sortKey100+4
 lda.l sortGroup100+2
 pha
 lda.l sortGroup100+4
 sta.l sortGroup100+2
 pla
 sta.l sortGroup100+4
+
 lda.l sortKey100+0
 cmp.l sortKey100+2
 bcs +
 pha
 lda.l sortKey100+2
 sta.l sortKey100+0
 pla
 sta.l sortKey100+2
 lda.l sortGroup100+0
 pha
 lda.l sortGroup100+2
 sta.l sortGroup100+0
 pla
 sta.l sortGroup100+2
+
 lda.l chaseActive
 bne +
 jmp sort101_sorted
+
 lda.l sortKey100+8
 cmp.l sortKey100+10
 bcs +
 pha
 lda.l sortKey100+10
 sta.l sortKey100+8
 pla
 sta.l sortKey100+10
 lda.l sortGroup100+8
 pha
 lda.l sortGroup100+10
 sta.l sortGroup100+8
 pla
 sta.l sortGroup100+10
+
 lda.l sortKey100+6
 cmp.l sortKey100+8
 bcs +
 pha
 lda.l sortKey100+8
 sta.l sortKey100+6
 pla
 sta.l sortKey100+8
 lda.l sortGroup100+6
 pha
 lda.l sortGroup100+8
 sta.l sortGroup100+6
 pla
 sta.l sortGroup100+8
+
 lda.l sortKey100+4
 cmp.l sortKey100+6
 bcs +
 pha
 lda.l sortKey100+6
 sta.l sortKey100+4
 pla
 sta.l sortKey100+6
 lda.l sortGroup100+4
 pha
 lda.l sortGroup100+6
 sta.l sortGroup100+4
 pla
 sta.l sortGroup100+6
+
 lda.l sortKey100+2
 cmp.l sortKey100+4
 bcs +
 pha
 lda.l sortKey100+4
 sta.l sortKey100+2
 pla
 sta.l sortKey100+4
 lda.l sortGroup100+2
 pha
 lda.l sortGroup100+4
 sta.l sortGroup100+2
 pla
 sta.l sortGroup100+4
+
 lda.l sortKey100+0
 cmp.l sortKey100+2
 bcs +
 pha
 lda.l sortKey100+2
 sta.l sortKey100+0
 pla
 sta.l sortKey100+2
 lda.l sortGroup100+0
 pha
 lda.l sortGroup100+2
 sta.l sortGroup100+0
 pla
 sta.l sortGroup100+2
+
 lda.l sortKey100+10
 cmp.l sortKey100+12
 bcs +
 pha
 lda.l sortKey100+12
 sta.l sortKey100+10
 pla
 sta.l sortKey100+12
 lda.l sortGroup100+10
 pha
 lda.l sortGroup100+12
 sta.l sortGroup100+10
 pla
 sta.l sortGroup100+12
+
 lda.l sortKey100+8
 cmp.l sortKey100+10
 bcs +
 pha
 lda.l sortKey100+10
 sta.l sortKey100+8
 pla
 sta.l sortKey100+10
 lda.l sortGroup100+8
 pha
 lda.l sortGroup100+10
 sta.l sortGroup100+8
 pla
 sta.l sortGroup100+10
+
 lda.l sortKey100+6
 cmp.l sortKey100+8
 bcs +
 pha
 lda.l sortKey100+8
 sta.l sortKey100+6
 pla
 sta.l sortKey100+8
 lda.l sortGroup100+6
 pha
 lda.l sortGroup100+8
 sta.l sortGroup100+6
 pla
 sta.l sortGroup100+8
+
 lda.l sortKey100+4
 cmp.l sortKey100+6
 bcs +
 pha
 lda.l sortKey100+6
 sta.l sortKey100+4
 pla
 sta.l sortKey100+6
 lda.l sortGroup100+4
 pha
 lda.l sortGroup100+6
 sta.l sortGroup100+4
 pla
 sta.l sortGroup100+6
+
 lda.l sortKey100+2
 cmp.l sortKey100+4
 bcs +
 pha
 lda.l sortKey100+4
 sta.l sortKey100+2
 pla
 sta.l sortKey100+4
 lda.l sortGroup100+2
 pha
 lda.l sortGroup100+4
 sta.l sortGroup100+2
 pla
 sta.l sortGroup100+4
+
 lda.l sortKey100+0
 cmp.l sortKey100+2
 bcs +
 pha
 lda.l sortKey100+2
 sta.l sortKey100+0
 pla
 sta.l sortKey100+2
 lda.l sortGroup100+0
 pha
 lda.l sortGroup100+2
 sta.l sortGroup100+0
 pla
 sta.l sortGroup100+2
+
 lda.l sortKey100+12
 cmp.l sortKey100+14
 bcs +
 pha
 lda.l sortKey100+14
 sta.l sortKey100+12
 pla
 sta.l sortKey100+14
 lda.l sortGroup100+12
 pha
 lda.l sortGroup100+14
 sta.l sortGroup100+12
 pla
 sta.l sortGroup100+14
+
 lda.l sortKey100+10
 cmp.l sortKey100+12
 bcs +
 pha
 lda.l sortKey100+12
 sta.l sortKey100+10
 pla
 sta.l sortKey100+12
 lda.l sortGroup100+10
 pha
 lda.l sortGroup100+12
 sta.l sortGroup100+10
 pla
 sta.l sortGroup100+12
+
 lda.l sortKey100+8
 cmp.l sortKey100+10
 bcs +
 pha
 lda.l sortKey100+10
 sta.l sortKey100+8
 pla
 sta.l sortKey100+10
 lda.l sortGroup100+8
 pha
 lda.l sortGroup100+10
 sta.l sortGroup100+8
 pla
 sta.l sortGroup100+10
+
 lda.l sortKey100+6
 cmp.l sortKey100+8
 bcs +
 pha
 lda.l sortKey100+8
 sta.l sortKey100+6
 pla
 sta.l sortKey100+8
 lda.l sortGroup100+6
 pha
 lda.l sortGroup100+8
 sta.l sortGroup100+6
 pla
 sta.l sortGroup100+8
+
 lda.l sortKey100+4
 cmp.l sortKey100+6
 bcs +
 pha
 lda.l sortKey100+6
 sta.l sortKey100+4
 pla
 sta.l sortKey100+6
 lda.l sortGroup100+4
 pha
 lda.l sortGroup100+6
 sta.l sortGroup100+4
 pla
 sta.l sortGroup100+6
+
 lda.l sortKey100+2
 cmp.l sortKey100+4
 bcs +
 pha
 lda.l sortKey100+4
 sta.l sortKey100+2
 pla
 sta.l sortKey100+4
 lda.l sortGroup100+2
 pha
 lda.l sortGroup100+4
 sta.l sortGroup100+2
 pla
 sta.l sortGroup100+4
+
 lda.l sortKey100+0
 cmp.l sortKey100+2
 bcs +
 pha
 lda.l sortKey100+2
 sta.l sortKey100+0
 pla
 sta.l sortKey100+2
 lda.l sortGroup100+0
 pha
 lda.l sortGroup100+2
 sta.l sortGroup100+0
 pla
 sta.l sortGroup100+2
+
 lda.l sortKey100+14
 cmp.l sortKey100+16
 bcs +
 pha
 lda.l sortKey100+16
 sta.l sortKey100+14
 pla
 sta.l sortKey100+16
 lda.l sortGroup100+14
 pha
 lda.l sortGroup100+16
 sta.l sortGroup100+14
 pla
 sta.l sortGroup100+16
+
 lda.l sortKey100+12
 cmp.l sortKey100+14
 bcs +
 pha
 lda.l sortKey100+14
 sta.l sortKey100+12
 pla
 sta.l sortKey100+14
 lda.l sortGroup100+12
 pha
 lda.l sortGroup100+14
 sta.l sortGroup100+12
 pla
 sta.l sortGroup100+14
+
 lda.l sortKey100+10
 cmp.l sortKey100+12
 bcs +
 pha
 lda.l sortKey100+12
 sta.l sortKey100+10
 pla
 sta.l sortKey100+12
 lda.l sortGroup100+10
 pha
 lda.l sortGroup100+12
 sta.l sortGroup100+10
 pla
 sta.l sortGroup100+12
+
 lda.l sortKey100+8
 cmp.l sortKey100+10
 bcs +
 pha
 lda.l sortKey100+10
 sta.l sortKey100+8
 pla
 sta.l sortKey100+10
 lda.l sortGroup100+8
 pha
 lda.l sortGroup100+10
 sta.l sortGroup100+8
 pla
 sta.l sortGroup100+10
+
 lda.l sortKey100+6
 cmp.l sortKey100+8
 bcs +
 pha
 lda.l sortKey100+8
 sta.l sortKey100+6
 pla
 sta.l sortKey100+8
 lda.l sortGroup100+6
 pha
 lda.l sortGroup100+8
 sta.l sortGroup100+6
 pla
 sta.l sortGroup100+8
+
 lda.l sortKey100+4
 cmp.l sortKey100+6
 bcs +
 pha
 lda.l sortKey100+6
 sta.l sortKey100+4
 pla
 sta.l sortKey100+6
 lda.l sortGroup100+4
 pha
 lda.l sortGroup100+6
 sta.l sortGroup100+4
 pla
 sta.l sortGroup100+6
+
 lda.l sortKey100+2
 cmp.l sortKey100+4
 bcs +
 pha
 lda.l sortKey100+4
 sta.l sortKey100+2
 pla
 sta.l sortKey100+4
 lda.l sortGroup100+2
 pha
 lda.l sortGroup100+4
 sta.l sortGroup100+2
 pla
 sta.l sortGroup100+4
+
 lda.l sortKey100+0
 cmp.l sortKey100+2
 bcs +
 pha
 lda.l sortKey100+2
 sta.l sortKey100+0
 pla
 sta.l sortKey100+2
 lda.l sortGroup100+0
 pha
 lda.l sortGroup100+2
 sta.l sortGroup100+0
 pla
 sta.l sortGroup100+2
+
 lda.l sortKey100+16
 cmp.l sortKey100+18
 bcs +
 pha
 lda.l sortKey100+18
 sta.l sortKey100+16
 pla
 sta.l sortKey100+18
 lda.l sortGroup100+16
 pha
 lda.l sortGroup100+18
 sta.l sortGroup100+16
 pla
 sta.l sortGroup100+18
+
 lda.l sortKey100+14
 cmp.l sortKey100+16
 bcs +
 pha
 lda.l sortKey100+16
 sta.l sortKey100+14
 pla
 sta.l sortKey100+16
 lda.l sortGroup100+14
 pha
 lda.l sortGroup100+16
 sta.l sortGroup100+14
 pla
 sta.l sortGroup100+16
+
 lda.l sortKey100+12
 cmp.l sortKey100+14
 bcs +
 pha
 lda.l sortKey100+14
 sta.l sortKey100+12
 pla
 sta.l sortKey100+14
 lda.l sortGroup100+12
 pha
 lda.l sortGroup100+14
 sta.l sortGroup100+12
 pla
 sta.l sortGroup100+14
+
 lda.l sortKey100+10
 cmp.l sortKey100+12
 bcs +
 pha
 lda.l sortKey100+12
 sta.l sortKey100+10
 pla
 sta.l sortKey100+12
 lda.l sortGroup100+10
 pha
 lda.l sortGroup100+12
 sta.l sortGroup100+10
 pla
 sta.l sortGroup100+12
+
 lda.l sortKey100+8
 cmp.l sortKey100+10
 bcs +
 pha
 lda.l sortKey100+10
 sta.l sortKey100+8
 pla
 sta.l sortKey100+10
 lda.l sortGroup100+8
 pha
 lda.l sortGroup100+10
 sta.l sortGroup100+8
 pla
 sta.l sortGroup100+10
+
 lda.l sortKey100+6
 cmp.l sortKey100+8
 bcs +
 pha
 lda.l sortKey100+8
 sta.l sortKey100+6
 pla
 sta.l sortKey100+8
 lda.l sortGroup100+6
 pha
 lda.l sortGroup100+8
 sta.l sortGroup100+6
 pla
 sta.l sortGroup100+8
+
 lda.l sortKey100+4
 cmp.l sortKey100+6
 bcs +
 pha
 lda.l sortKey100+6
 sta.l sortKey100+4
 pla
 sta.l sortKey100+6
 lda.l sortGroup100+4
 pha
 lda.l sortGroup100+6
 sta.l sortGroup100+4
 pla
 sta.l sortGroup100+6
+
 lda.l sortKey100+2
 cmp.l sortKey100+4
 bcs +
 pha
 lda.l sortKey100+4
 sta.l sortKey100+2
 pla
 sta.l sortKey100+4
 lda.l sortGroup100+2
 pha
 lda.l sortGroup100+4
 sta.l sortGroup100+2
 pla
 sta.l sortGroup100+4
+
 lda.l sortKey100+0
 cmp.l sortKey100+2
 bcs +
 pha
 lda.l sortKey100+2
 sta.l sortKey100+0
 pla
 sta.l sortKey100+2
 lda.l sortGroup100+0
 pha
 lda.l sortGroup100+2
 sta.l sortGroup100+0
 pla
 sta.l sortGroup100+2
+
 lda.l sortKey100+18
 cmp.l sortKey100+20
 bcs +
 pha
 lda.l sortKey100+20
 sta.l sortKey100+18
 pla
 sta.l sortKey100+20
 lda.l sortGroup100+18
 pha
 lda.l sortGroup100+20
 sta.l sortGroup100+18
 pla
 sta.l sortGroup100+20
+
 lda.l sortKey100+16
 cmp.l sortKey100+18
 bcs +
 pha
 lda.l sortKey100+18
 sta.l sortKey100+16
 pla
 sta.l sortKey100+18
 lda.l sortGroup100+16
 pha
 lda.l sortGroup100+18
 sta.l sortGroup100+16
 pla
 sta.l sortGroup100+18
+
 lda.l sortKey100+14
 cmp.l sortKey100+16
 bcs +
 pha
 lda.l sortKey100+16
 sta.l sortKey100+14
 pla
 sta.l sortKey100+16
 lda.l sortGroup100+14
 pha
 lda.l sortGroup100+16
 sta.l sortGroup100+14
 pla
 sta.l sortGroup100+16
+
 lda.l sortKey100+12
 cmp.l sortKey100+14
 bcs +
 pha
 lda.l sortKey100+14
 sta.l sortKey100+12
 pla
 sta.l sortKey100+14
 lda.l sortGroup100+12
 pha
 lda.l sortGroup100+14
 sta.l sortGroup100+12
 pla
 sta.l sortGroup100+14
+
 lda.l sortKey100+10
 cmp.l sortKey100+12
 bcs +
 pha
 lda.l sortKey100+12
 sta.l sortKey100+10
 pla
 sta.l sortKey100+12
 lda.l sortGroup100+10
 pha
 lda.l sortGroup100+12
 sta.l sortGroup100+10
 pla
 sta.l sortGroup100+12
+
 lda.l sortKey100+8
 cmp.l sortKey100+10
 bcs +
 pha
 lda.l sortKey100+10
 sta.l sortKey100+8
 pla
 sta.l sortKey100+10
 lda.l sortGroup100+8
 pha
 lda.l sortGroup100+10
 sta.l sortGroup100+8
 pla
 sta.l sortGroup100+10
+
 lda.l sortKey100+6
 cmp.l sortKey100+8
 bcs +
 pha
 lda.l sortKey100+8
 sta.l sortKey100+6
 pla
 sta.l sortKey100+8
 lda.l sortGroup100+6
 pha
 lda.l sortGroup100+8
 sta.l sortGroup100+6
 pla
 sta.l sortGroup100+8
+
 lda.l sortKey100+4
 cmp.l sortKey100+6
 bcs +
 pha
 lda.l sortKey100+6
 sta.l sortKey100+4
 pla
 sta.l sortKey100+6
 lda.l sortGroup100+4
 pha
 lda.l sortGroup100+6
 sta.l sortGroup100+4
 pla
 sta.l sortGroup100+6
+
 lda.l sortKey100+2
 cmp.l sortKey100+4
 bcs +
 pha
 lda.l sortKey100+4
 sta.l sortKey100+2
 pla
 sta.l sortKey100+4
 lda.l sortGroup100+2
 pha
 lda.l sortGroup100+4
 sta.l sortGroup100+2
 pla
 sta.l sortGroup100+4
+
 lda.l sortKey100+0
 cmp.l sortKey100+2
 bcs +
 pha
 lda.l sortKey100+2
 sta.l sortKey100+0
 pla
 sta.l sortKey100+2
 lda.l sortGroup100+0
 pha
 lda.l sortGroup100+2
 sta.l sortGroup100+0
 pla
 sta.l sortGroup100+2
+
 lda.l sortKey100+20
 cmp.l sortKey100+22
 bcs +
 pha
 lda.l sortKey100+22
 sta.l sortKey100+20
 pla
 sta.l sortKey100+22
 lda.l sortGroup100+20
 pha
 lda.l sortGroup100+22
 sta.l sortGroup100+20
 pla
 sta.l sortGroup100+22
+
 lda.l sortKey100+18
 cmp.l sortKey100+20
 bcs +
 pha
 lda.l sortKey100+20
 sta.l sortKey100+18
 pla
 sta.l sortKey100+20
 lda.l sortGroup100+18
 pha
 lda.l sortGroup100+20
 sta.l sortGroup100+18
 pla
 sta.l sortGroup100+20
+
 lda.l sortKey100+16
 cmp.l sortKey100+18
 bcs +
 pha
 lda.l sortKey100+18
 sta.l sortKey100+16
 pla
 sta.l sortKey100+18
 lda.l sortGroup100+16
 pha
 lda.l sortGroup100+18
 sta.l sortGroup100+16
 pla
 sta.l sortGroup100+18
+
 lda.l sortKey100+14
 cmp.l sortKey100+16
 bcs +
 pha
 lda.l sortKey100+16
 sta.l sortKey100+14
 pla
 sta.l sortKey100+16
 lda.l sortGroup100+14
 pha
 lda.l sortGroup100+16
 sta.l sortGroup100+14
 pla
 sta.l sortGroup100+16
+
 lda.l sortKey100+12
 cmp.l sortKey100+14
 bcs +
 pha
 lda.l sortKey100+14
 sta.l sortKey100+12
 pla
 sta.l sortKey100+14
 lda.l sortGroup100+12
 pha
 lda.l sortGroup100+14
 sta.l sortGroup100+12
 pla
 sta.l sortGroup100+14
+
 lda.l sortKey100+10
 cmp.l sortKey100+12
 bcs +
 pha
 lda.l sortKey100+12
 sta.l sortKey100+10
 pla
 sta.l sortKey100+12
 lda.l sortGroup100+10
 pha
 lda.l sortGroup100+12
 sta.l sortGroup100+10
 pla
 sta.l sortGroup100+12
+
 lda.l sortKey100+8
 cmp.l sortKey100+10
 bcs +
 pha
 lda.l sortKey100+10
 sta.l sortKey100+8
 pla
 sta.l sortKey100+10
 lda.l sortGroup100+8
 pha
 lda.l sortGroup100+10
 sta.l sortGroup100+8
 pla
 sta.l sortGroup100+10
+
 lda.l sortKey100+6
 cmp.l sortKey100+8
 bcs +
 pha
 lda.l sortKey100+8
 sta.l sortKey100+6
 pla
 sta.l sortKey100+8
 lda.l sortGroup100+6
 pha
 lda.l sortGroup100+8
 sta.l sortGroup100+6
 pla
 sta.l sortGroup100+8
+
 lda.l sortKey100+4
 cmp.l sortKey100+6
 bcs +
 pha
 lda.l sortKey100+6
 sta.l sortKey100+4
 pla
 sta.l sortKey100+6
 lda.l sortGroup100+4
 pha
 lda.l sortGroup100+6
 sta.l sortGroup100+4
 pla
 sta.l sortGroup100+6
+
 lda.l sortKey100+2
 cmp.l sortKey100+4
 bcs +
 pha
 lda.l sortKey100+4
 sta.l sortKey100+2
 pla
 sta.l sortKey100+4
 lda.l sortGroup100+2
 pha
 lda.l sortGroup100+4
 sta.l sortGroup100+2
 pla
 sta.l sortGroup100+4
+
 lda.l sortKey100+0
 cmp.l sortKey100+2
 bcs +
 pha
 lda.l sortKey100+2
 sta.l sortKey100+0
 pla
 sta.l sortKey100+2
 lda.l sortGroup100+0
 pha
 lda.l sortGroup100+2
 sta.l sortGroup100+0
 pla
 sta.l sortGroup100+2
+
 lda.l sortKey100+22
 cmp.l sortKey100+24
 bcs +
 pha
 lda.l sortKey100+24
 sta.l sortKey100+22
 pla
 sta.l sortKey100+24
 lda.l sortGroup100+22
 pha
 lda.l sortGroup100+24
 sta.l sortGroup100+22
 pla
 sta.l sortGroup100+24
+
 lda.l sortKey100+20
 cmp.l sortKey100+22
 bcs +
 pha
 lda.l sortKey100+22
 sta.l sortKey100+20
 pla
 sta.l sortKey100+22
 lda.l sortGroup100+20
 pha
 lda.l sortGroup100+22
 sta.l sortGroup100+20
 pla
 sta.l sortGroup100+22
+
 lda.l sortKey100+18
 cmp.l sortKey100+20
 bcs +
 pha
 lda.l sortKey100+20
 sta.l sortKey100+18
 pla
 sta.l sortKey100+20
 lda.l sortGroup100+18
 pha
 lda.l sortGroup100+20
 sta.l sortGroup100+18
 pla
 sta.l sortGroup100+20
+
 lda.l sortKey100+16
 cmp.l sortKey100+18
 bcs +
 pha
 lda.l sortKey100+18
 sta.l sortKey100+16
 pla
 sta.l sortKey100+18
 lda.l sortGroup100+16
 pha
 lda.l sortGroup100+18
 sta.l sortGroup100+16
 pla
 sta.l sortGroup100+18
+
 lda.l sortKey100+14
 cmp.l sortKey100+16
 bcs +
 pha
 lda.l sortKey100+16
 sta.l sortKey100+14
 pla
 sta.l sortKey100+16
 lda.l sortGroup100+14
 pha
 lda.l sortGroup100+16
 sta.l sortGroup100+14
 pla
 sta.l sortGroup100+16
+
 lda.l sortKey100+12
 cmp.l sortKey100+14
 bcs +
 pha
 lda.l sortKey100+14
 sta.l sortKey100+12
 pla
 sta.l sortKey100+14
 lda.l sortGroup100+12
 pha
 lda.l sortGroup100+14
 sta.l sortGroup100+12
 pla
 sta.l sortGroup100+14
+
 lda.l sortKey100+10
 cmp.l sortKey100+12
 bcs +
 pha
 lda.l sortKey100+12
 sta.l sortKey100+10
 pla
 sta.l sortKey100+12
 lda.l sortGroup100+10
 pha
 lda.l sortGroup100+12
 sta.l sortGroup100+10
 pla
 sta.l sortGroup100+12
+
 lda.l sortKey100+8
 cmp.l sortKey100+10
 bcs +
 pha
 lda.l sortKey100+10
 sta.l sortKey100+8
 pla
 sta.l sortKey100+10
 lda.l sortGroup100+8
 pha
 lda.l sortGroup100+10
 sta.l sortGroup100+8
 pla
 sta.l sortGroup100+10
+
 lda.l sortKey100+6
 cmp.l sortKey100+8
 bcs +
 pha
 lda.l sortKey100+8
 sta.l sortKey100+6
 pla
 sta.l sortKey100+8
 lda.l sortGroup100+6
 pha
 lda.l sortGroup100+8
 sta.l sortGroup100+6
 pla
 sta.l sortGroup100+8
+
 lda.l sortKey100+4
 cmp.l sortKey100+6
 bcs +
 pha
 lda.l sortKey100+6
 sta.l sortKey100+4
 pla
 sta.l sortKey100+6
 lda.l sortGroup100+4
 pha
 lda.l sortGroup100+6
 sta.l sortGroup100+4
 pla
 sta.l sortGroup100+6
+
 lda.l sortKey100+2
 cmp.l sortKey100+4
 bcs +
 pha
 lda.l sortKey100+4
 sta.l sortKey100+2
 pla
 sta.l sortKey100+4
 lda.l sortGroup100+2
 pha
 lda.l sortGroup100+4
 sta.l sortGroup100+2
 pla
 sta.l sortGroup100+4
+
 lda.l sortKey100+0
 cmp.l sortKey100+2
 bcs +
 pha
 lda.l sortKey100+2
 sta.l sortKey100+0
 pla
 sta.l sortKey100+2
 lda.l sortGroup100+0
 pha
 lda.l sortGroup100+2
 sta.l sortGroup100+0
 pla
 sta.l sortGroup100+2
+
sort101_sorted:
 lda #0
 sta.b tcc__r4
 lda.l sortGroup100+0
 sta.b tcc__r1
 bne +
 ldx.b tcc__r4
 lda.l sortDest101,x
 sta.l sortGiant100
 lda #6
 bra sort101_count0
+ cmp #22
 bcs +
 sec
 sbc #6
 lsr a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortMap100,x
 lda #4
 bra sort101_count0
+ lda #1
sort101_count0:
 sta.b tcc__r2
 lda.b tcc__r1
 asl a
 asl a
 sta.b tcc__r1
sort101_fill0:
 ldx.b tcc__r4
 lda.b tcc__r1
 sta.l sortSource100,x
 lsr a
 lsr a
 cmp #6
 bcc sort101_nomap0
 cmp #22
 bcs sort101_nomap0
 sec
 sbc #6
 asl a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortCells101,x
sort101_nomap0:
 inc.b tcc__r4
 inc.b tcc__r4
 lda.b tcc__r1
 clc
 adc #4
 sta.b tcc__r1
 dec.b tcc__r2
 bne sort101_fill0
 lda.l sortGroup100+2
 sta.b tcc__r1
 bne +
 ldx.b tcc__r4
 lda.l sortDest101,x
 sta.l sortGiant100
 lda #6
 bra sort101_count1
+ cmp #22
 bcs +
 sec
 sbc #6
 lsr a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortMap100,x
 lda #4
 bra sort101_count1
+ lda #1
sort101_count1:
 sta.b tcc__r2
 lda.b tcc__r1
 asl a
 asl a
 sta.b tcc__r1
sort101_fill1:
 ldx.b tcc__r4
 lda.b tcc__r1
 sta.l sortSource100,x
 lsr a
 lsr a
 cmp #6
 bcc sort101_nomap1
 cmp #22
 bcs sort101_nomap1
 sec
 sbc #6
 asl a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortCells101,x
sort101_nomap1:
 inc.b tcc__r4
 inc.b tcc__r4
 lda.b tcc__r1
 clc
 adc #4
 sta.b tcc__r1
 dec.b tcc__r2
 bne sort101_fill1
 lda.l sortGroup100+4
 sta.b tcc__r1
 bne +
 ldx.b tcc__r4
 lda.l sortDest101,x
 sta.l sortGiant100
 lda #6
 bra sort101_count2
+ cmp #22
 bcs +
 sec
 sbc #6
 lsr a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortMap100,x
 lda #4
 bra sort101_count2
+ lda #1
sort101_count2:
 sta.b tcc__r2
 lda.b tcc__r1
 asl a
 asl a
 sta.b tcc__r1
sort101_fill2:
 ldx.b tcc__r4
 lda.b tcc__r1
 sta.l sortSource100,x
 lsr a
 lsr a
 cmp #6
 bcc sort101_nomap2
 cmp #22
 bcs sort101_nomap2
 sec
 sbc #6
 asl a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortCells101,x
sort101_nomap2:
 inc.b tcc__r4
 inc.b tcc__r4
 lda.b tcc__r1
 clc
 adc #4
 sta.b tcc__r1
 dec.b tcc__r2
 bne sort101_fill2
 lda.l sortGroup100+6
 sta.b tcc__r1
 bne +
 ldx.b tcc__r4
 lda.l sortDest101,x
 sta.l sortGiant100
 lda #6
 bra sort101_count3
+ cmp #22
 bcs +
 sec
 sbc #6
 lsr a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortMap100,x
 lda #4
 bra sort101_count3
+ lda #1
sort101_count3:
 sta.b tcc__r2
 lda.b tcc__r1
 asl a
 asl a
 sta.b tcc__r1
sort101_fill3:
 ldx.b tcc__r4
 lda.b tcc__r1
 sta.l sortSource100,x
 lsr a
 lsr a
 cmp #6
 bcc sort101_nomap3
 cmp #22
 bcs sort101_nomap3
 sec
 sbc #6
 asl a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortCells101,x
sort101_nomap3:
 inc.b tcc__r4
 inc.b tcc__r4
 lda.b tcc__r1
 clc
 adc #4
 sta.b tcc__r1
 dec.b tcc__r2
 bne sort101_fill3
 lda.l sortGroup100+8
 sta.b tcc__r1
 bne +
 ldx.b tcc__r4
 lda.l sortDest101,x
 sta.l sortGiant100
 lda #6
 bra sort101_count4
+ cmp #22
 bcs +
 sec
 sbc #6
 lsr a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortMap100,x
 lda #4
 bra sort101_count4
+ lda #1
sort101_count4:
 sta.b tcc__r2
 lda.b tcc__r1
 asl a
 asl a
 sta.b tcc__r1
sort101_fill4:
 ldx.b tcc__r4
 lda.b tcc__r1
 sta.l sortSource100,x
 lsr a
 lsr a
 cmp #6
 bcc sort101_nomap4
 cmp #22
 bcs sort101_nomap4
 sec
 sbc #6
 asl a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortCells101,x
sort101_nomap4:
 inc.b tcc__r4
 inc.b tcc__r4
 lda.b tcc__r1
 clc
 adc #4
 sta.b tcc__r1
 dec.b tcc__r2
 bne sort101_fill4
 lda.l sortGroup100+10
 sta.b tcc__r1
 bne +
 ldx.b tcc__r4
 lda.l sortDest101,x
 sta.l sortGiant100
 lda #6
 bra sort101_count5
+ cmp #22
 bcs +
 sec
 sbc #6
 lsr a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortMap100,x
 lda #4
 bra sort101_count5
+ lda #1
sort101_count5:
 sta.b tcc__r2
 lda.b tcc__r1
 asl a
 asl a
 sta.b tcc__r1
sort101_fill5:
 ldx.b tcc__r4
 lda.b tcc__r1
 sta.l sortSource100,x
 lsr a
 lsr a
 cmp #6
 bcc sort101_nomap5
 cmp #22
 bcs sort101_nomap5
 sec
 sbc #6
 asl a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortCells101,x
sort101_nomap5:
 inc.b tcc__r4
 inc.b tcc__r4
 lda.b tcc__r1
 clc
 adc #4
 sta.b tcc__r1
 dec.b tcc__r2
 bne sort101_fill5
 lda.l sortGroup100+12
 sta.b tcc__r1
 bne +
 ldx.b tcc__r4
 lda.l sortDest101,x
 sta.l sortGiant100
 lda #6
 bra sort101_count6
+ cmp #22
 bcs +
 sec
 sbc #6
 lsr a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortMap100,x
 lda #4
 bra sort101_count6
+ lda #1
sort101_count6:
 sta.b tcc__r2
 lda.b tcc__r1
 asl a
 asl a
 sta.b tcc__r1
sort101_fill6:
 ldx.b tcc__r4
 lda.b tcc__r1
 sta.l sortSource100,x
 lsr a
 lsr a
 cmp #6
 bcc sort101_nomap6
 cmp #22
 bcs sort101_nomap6
 sec
 sbc #6
 asl a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortCells101,x
sort101_nomap6:
 inc.b tcc__r4
 inc.b tcc__r4
 lda.b tcc__r1
 clc
 adc #4
 sta.b tcc__r1
 dec.b tcc__r2
 bne sort101_fill6
 lda.l sortGroup100+14
 sta.b tcc__r1
 bne +
 ldx.b tcc__r4
 lda.l sortDest101,x
 sta.l sortGiant100
 lda #6
 bra sort101_count7
+ cmp #22
 bcs +
 sec
 sbc #6
 lsr a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortMap100,x
 lda #4
 bra sort101_count7
+ lda #1
sort101_count7:
 sta.b tcc__r2
 lda.b tcc__r1
 asl a
 asl a
 sta.b tcc__r1
sort101_fill7:
 ldx.b tcc__r4
 lda.b tcc__r1
 sta.l sortSource100,x
 lsr a
 lsr a
 cmp #6
 bcc sort101_nomap7
 cmp #22
 bcs sort101_nomap7
 sec
 sbc #6
 asl a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortCells101,x
sort101_nomap7:
 inc.b tcc__r4
 inc.b tcc__r4
 lda.b tcc__r1
 clc
 adc #4
 sta.b tcc__r1
 dec.b tcc__r2
 bne sort101_fill7
 lda.l sortGroup100+16
 sta.b tcc__r1
 bne +
 ldx.b tcc__r4
 lda.l sortDest101,x
 sta.l sortGiant100
 lda #6
 bra sort101_count8
+ cmp #22
 bcs +
 sec
 sbc #6
 lsr a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortMap100,x
 lda #4
 bra sort101_count8
+ lda #1
sort101_count8:
 sta.b tcc__r2
 lda.b tcc__r1
 asl a
 asl a
 sta.b tcc__r1
sort101_fill8:
 ldx.b tcc__r4
 lda.b tcc__r1
 sta.l sortSource100,x
 lsr a
 lsr a
 cmp #6
 bcc sort101_nomap8
 cmp #22
 bcs sort101_nomap8
 sec
 sbc #6
 asl a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortCells101,x
sort101_nomap8:
 inc.b tcc__r4
 inc.b tcc__r4
 lda.b tcc__r1
 clc
 adc #4
 sta.b tcc__r1
 dec.b tcc__r2
 bne sort101_fill8
 lda.l sortGroup100+18
 sta.b tcc__r1
 bne +
 ldx.b tcc__r4
 lda.l sortDest101,x
 sta.l sortGiant100
 lda #6
 bra sort101_count9
+ cmp #22
 bcs +
 sec
 sbc #6
 lsr a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortMap100,x
 lda #4
 bra sort101_count9
+ lda #1
sort101_count9:
 sta.b tcc__r2
 lda.b tcc__r1
 asl a
 asl a
 sta.b tcc__r1
sort101_fill9:
 ldx.b tcc__r4
 lda.b tcc__r1
 sta.l sortSource100,x
 lsr a
 lsr a
 cmp #6
 bcc sort101_nomap9
 cmp #22
 bcs sort101_nomap9
 sec
 sbc #6
 asl a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortCells101,x
sort101_nomap9:
 inc.b tcc__r4
 inc.b tcc__r4
 lda.b tcc__r1
 clc
 adc #4
 sta.b tcc__r1
 dec.b tcc__r2
 bne sort101_fill9
 lda.l sortGroup100+20
 sta.b tcc__r1
 bne +
 ldx.b tcc__r4
 lda.l sortDest101,x
 sta.l sortGiant100
 lda #6
 bra sort101_count10
+ cmp #22
 bcs +
 sec
 sbc #6
 lsr a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortMap100,x
 lda #4
 bra sort101_count10
+ lda #1
sort101_count10:
 sta.b tcc__r2
 lda.b tcc__r1
 asl a
 asl a
 sta.b tcc__r1
sort101_fill10:
 ldx.b tcc__r4
 lda.b tcc__r1
 sta.l sortSource100,x
 lsr a
 lsr a
 cmp #6
 bcc sort101_nomap10
 cmp #22
 bcs sort101_nomap10
 sec
 sbc #6
 asl a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortCells101,x
sort101_nomap10:
 inc.b tcc__r4
 inc.b tcc__r4
 lda.b tcc__r1
 clc
 adc #4
 sta.b tcc__r1
 dec.b tcc__r2
 bne sort101_fill10
 lda.l sortGroup100+22
 sta.b tcc__r1
 bne +
 ldx.b tcc__r4
 lda.l sortDest101,x
 sta.l sortGiant100
 lda #6
 bra sort101_count11
+ cmp #22
 bcs +
 sec
 sbc #6
 lsr a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortMap100,x
 lda #4
 bra sort101_count11
+ lda #1
sort101_count11:
 sta.b tcc__r2
 lda.b tcc__r1
 asl a
 asl a
 sta.b tcc__r1
sort101_fill11:
 ldx.b tcc__r4
 lda.b tcc__r1
 sta.l sortSource100,x
 lsr a
 lsr a
 cmp #6
 bcc sort101_nomap11
 cmp #22
 bcs sort101_nomap11
 sec
 sbc #6
 asl a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortCells101,x
sort101_nomap11:
 inc.b tcc__r4
 inc.b tcc__r4
 lda.b tcc__r1
 clc
 adc #4
 sta.b tcc__r1
 dec.b tcc__r2
 bne sort101_fill11
 lda.l sortGroup100+24
 sta.b tcc__r1
 bne +
 ldx.b tcc__r4
 lda.l sortDest101,x
 sta.l sortGiant100
 lda #6
 bra sort101_count12
+ cmp #22
 bcs +
 sec
 sbc #6
 lsr a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortMap100,x
 lda #4
 bra sort101_count12
+ lda #1
sort101_count12:
 sta.b tcc__r2
 lda.b tcc__r1
 asl a
 asl a
 sta.b tcc__r1
sort101_fill12:
 ldx.b tcc__r4
 lda.b tcc__r1
 sta.l sortSource100,x
 lsr a
 lsr a
 cmp #6
 bcc sort101_nomap12
 cmp #22
 bcs sort101_nomap12
 sec
 sbc #6
 asl a
 tax
 stx.b tcc__r3
 ldx.b tcc__r4
 lda.l sortDest101,x
 ldx.b tcc__r3
 sta.l sortCells101,x
sort101_nomap12:
 inc.b tcc__r4
 inc.b tcc__r4
 lda.b tcc__r1
 clc
 adc #4
 sta.b tcc__r1
 dec.b tcc__r2
 bne sort101_fill12
 jsl sortNative100
 lda #1
 sta.l sortOn100
sort101_done:
 plp
 rtl
sortDest101: .dw 57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,88,89,90,91,92,93,94,95
.ends
