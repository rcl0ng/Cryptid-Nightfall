; Nightfall modification: bundled SPC driver and MG burst transport; streaming unused.
.include "hdr.asm"
;----------------------------------------------------------------------
;
;	SNESMod from CA65 to WLA DX! By KungFuFurby.
;	Original SNESMod by mukunda
;	Conversion Started: 3/9/12, Last update: 3/9/12 Reason: First attempt.
;	Adapted by Alekmaul for pvsneslib
;
;	This software is provided 'as-is', without any express or implied
;	warranty.  In no event will the authors be held liable for any
;	damages arising from the use of this software.
;
;	Permission is granted to anyone to use this software for any
;	purpose, including commercial applications, and to alter it and
;	redistribute it freely, subject to the following restrictions:
;
;	1.	The origin of this software must not be misrepresented; you
;		must not claim that you wrote the original software. If you use
;		this software in a product, an acknowledgment in the product
;		documentation would be appreciated but is not required.
;	2.	Altered source versions must be plainly marked as such, and
;		must not be misrepresented as being the original software.
;	3.	This notice may not be removed or altered from any source
;		distribution.
;
;----------------------------------------------------------------------

;----------------------------------------------------------------------
; soundbank defs
;----------------------------------------------------------------------

.define SB_SAMPCOUNT	8000h
.define SB_MODCOUNT     8002h
.define SB_MODTABLE     8004h
.define SB_SRCTABLE     8184h

.ifdef HIROM
.redefine SB_SAMPCOUNT  0000h
.redefine SB_MODCOUNT   0002h
.redefine SB_MODTABLE   0004h
.redefine SB_SRCTABLE   0184h
.endif

.equ REG_APUIO0		2140h	; Sound Register			1B/RW
.equ REG_APUIO1		2141h	; Sound Register			1B/RW
.define REG_APUIO2		2142h	; Sound Register			1B/RW
.define REG_APUIO3		2143h	; Sound Register			1B/RW
.define REG_SLHV		2137h	; Software Latch For H/V Counter		1B/R
.define REG_OPVCT		213Dh	; Y Scanline Location			1B/R D

.equ REG_NMI_TIMEN	$4200

;----------------------------------------------------------------------
; spc commands
;----------------------------------------------------------------------
.define CMD_LOAD	00h
.define CMD_LOADE	01h
.define CMD_VOL		02h
.define CMD_PLAY	03h
.define CMD_STOP	04h
.define CMD_MVOL	05h
.define CMD_FADE	06h
.define CMD_RES		07h
.define CMD_FX		08h
.define CMD_SSIZE	09h
.define CMD_PAUSE	0Ah
.define CMD_RESUME	0Bh

;----------------------------------------------------------------------

; process for 5 scanlines
.define PROCESS_TIME 5
.define INIT_DATACOPY 13
; loop1 watchdog timeout (~1/4 NTSC frame); loops 2/3 arm with stz
.define SPC_WDOG_INIT 0FFFFh

;======================================================================
;zeropage
;======================================================================

; Reuse the SDK low-RAM sound workspace; no duplicate direct-page allocation.


;======================================================================
;.segment "RODATA"
;======================================================================

.DEFINE SPC_BOOT 0400h ; spc entry/load address

.BASE $80
.SECTION ".soundmod088" SUPERFREE PRIORITY 200

;======================================================================
;.code
;======================================================================

.index 16
.accu 8

;----------------------------------------------------------------------
; void spcBoot088(void)
spcBoot088:
	php               
	sei
	phb               
	sep #$20
    lda #$0
	sta REG_NMI_TIMEN 
    pha
	plb 			; change bank address to 0

-:	ldx	REG_APUIO0	; wait for 'ready signal from SPC
	cpx	#0BBAAh		;
	bne	-		;--------------------------------------
	stx	REG_APUIO1	; start transfer:
	ldx	#SPC_BOOT	; port1 = !0
	stx	REG_APUIO2	; port2,3 = transfer address
	lda	#$CC		; port0 = 0CCh
	sta	REG_APUIO0	;--------------------------------------
-:	cmp	REG_APUIO0	; wait for SPC
	bne	-		;
;----------------------------------------------------------------------
; ready to transfer
;----------------------------------------------------------------------
	lda.l	SM_SPC088	; read first byte
	xba			;
	lda	#0		;
	ldx	#1		;
	bra	sb_start088	;
;----------------------------------------------------------------------
; transfer data
;----------------------------------------------------------------------
sb_send088:
;----------------------------------------------------------------------
	xba			; swap DATA into A
	lda.l	SM_SPC088, x; read next byte
	inx			; swap DATA into B
	xba			;--------------------------------------
-:	cmp	REG_APUIO0	; wait for SPC
	bne	-		;--------------------------------------
	ina			; increment counter (port0 data)
;----------------------------------------------------------------------
sb_start088:
;----------------------------------------------------------------------
	rep	#$20		; write port0+port1 data
	sta	REG_APUIO0	;
	sep	#$20		;--------------------------------------
	cpx	#SM_SPC_end088-SM_SPC088	; loop until all bytes transferred
	bcc	sb_send088				;
;----------------------------------------------------------------------
; all bytes transferred
;----------------------------------------------------------------------
-:	cmp	REG_APUIO0	; wait for SPC
	bne	-		;--------------------------------------
	ina			; add 2 or so...
	ina			;--------------------------------------
				; mask data so invalid 80h message won't get sent
	stz	REG_APUIO1	; port1=0
	ldx	#SPC_BOOT	; port2,3 = entry point
	stx	REG_APUIO2	;
	sta	REG_APUIO0	; write P0 data
				;--------------------------------------
-:	cmp	REG_APUIO0	; final sync
	bne	-		;--------------------------------------
	stz	REG_APUIO0

	stz.w	spc_v		; reset V
	stz.w	spc_q		; reset Q
	stz.w	spc_fwrite	; reset command fifo
	stz.w	spc_fread	;
	stz.w	spc_sfx_next	;

	stz.w	spc_pr+0
	stz.w	spc_pr+1
	stz.w	spc_pr+2
	stz.w	spc_pr+3

	stz.w	spc_ptr+0
	stz.w	spc_ptr+1
	stz.w	spc_ptr+2
	stz.w spc_bank

	stz.w spc1+0
	stz.w spc1+1
	stz.w spc2+0
	stz.w spc2+1


	stz.w digi_src+0
	stz.w digi_src+1
	stz.w digi_src+2
	stz.w digi_src2+0
	stz.w digi_src2+1
	stz.w digi_src2+2

	stz.w SoundTable+0
	stz.w SoundTable+1
	stz.w SoundTable+2

	stz.w spc_sfx_next

	stz.w digi_init
	stz.w digi_pitch
	stz.w digi_vp
	stz.w digi_remain+0
	stz.w digi_remain+1
	stz.w digi_active
	stz.w digi_copyrate

	ldx #$0
	lda #$0
-:	sta spc_fifo,x
	inx
	cpx #$ff
	bne -

;----------------------------------------------------------------------
; driver installation successful
;----------------------------------------------------------------------
	plb
	cli
	plp
	rtl			; return

;----------------------------------------------------------------------
; void spcSetBank088(u8 *bank)
spcSetBank088:
	php
	phb
	sep #$20
	lda #$0
	pha
	plb ; change bank address to 0

	lda	8,s	; index of bank -> 6..7 adrr, 8 bank
	sta.w	spc_bank

	plb
	plp
	rtl

;----------------------------------------------------------------------
; increment memory pointer by 2
.macro incptr
	iny
	iny
.ifndef HIROM
	bmi	+	;_catch_overflow
	inc.w	spc_ptr+2
	ldy	#8000h
.else
	bne	+	;_catch_overflow
	inc.w	spc_ptr+2
.endif

+:
.endm

;----------------------------------------------------------------------
; void spcLoad088(u16 musIndex)
spcLoad088:
	php
	phb

	sep #$20
	lda #$0
	pha
	plb ; change bank address to 0

	rep #$30
	lda	6,s	; module_id
	tax
	sep #$20

	phx				; flush fifo!
	jsr	xspcFlush088		;
	plx				;

	phx
	ldy	#SB_MODTABLE
	sty.w	spc2
	jsr	get_address088
	rep	#$20
	lda	[spc_ptr], y	; X = MODULE SIZE
	;lda	spc_ptr, y	; X = MODULE SIZE
	tax

	incptr

	lda	[spc_ptr], y	; read SOURCE LIST SIZE
	;lda	spc_ptr, y	; read SOURCE LIST SIZE

	incptr

	sty.w	spc1		; pointer += listsize*2
	asl			;
	adc.w	spc1		;
.ifndef HIROM
	bmi	+		;
	ora	#8000h		;
.else
	bcc	+
.endif
	inc.w	spc_ptr+2	;
+:	tay			;

	sep	#20h		;
	lda.w	spc_v		; wait for spc
	pha			;
-:	cmp	REG_APUIO1	;
	bne	-		;------------------------------
	lda	#CMD_LOAD	; send LOAD message
	sta	REG_APUIO0	;
	pla			;
	eor	#80h		;
	ora	#01h		;
	sta.w	spc_v		;
	sta	REG_APUIO1	;------------------------------
-:	cmp	REG_APUIO1	; wait for spc
	bne	-		;------------------------------
	jsr	do_transfer088

	;------------------------------------------------------
	; transfer sources
	;------------------------------------------------------

	plx
	ldy	#SB_MODTABLE
	sty.w	spc2
	jsr	get_address088
	incptr

	rep	#20h		; x = number of sources
	lda	[spc_ptr], y	;
	tax			;

	incptr

transfer_sources088:

	lda	[spc_ptr], y	; read source index
	sta.w	spc1		;

	incptr

	phy			; push memory pointer
	sep	#20h		; and counter
	lda.w	spc_ptr+2	;
	pha			;
	phx			;

	jsr	transfer_source088

	plx			; pull memory pointer
	pla			; and counter
	sta.w	spc_ptr+2	;
	ply			;

	dex
	bne	transfer_sources088
@no_more_sources:

	stz	REG_APUIO0	; end transfers
	lda.w	spc_v		;
	eor	#80h		;
	sta.w	spc_v		;
	sta	REG_APUIO1	;-----------------
-:	cmp	REG_APUIO1	; wait for spc
	bne	-		;-----------------
	sta.w	spc_pr+1
	stz.w	spc_sfx_next	; reset sfx counter

	plb
	plp
	rtl

;--------------------------------------------------------------
; spc1 = source index
;--------------------------------------------------------------
transfer_source088:
;--------------------------------------------------------------

	ldx.w	spc1
	ldy	#SB_SRCTABLE
	sty.w	spc2
	jsr	get_address088

	lda	#01h		; port0=01h
	sta	REG_APUIO0	;
	rep	#20h		; x = length (bytes->words)
	lda	[spc_ptr], y	;
	incptr			;
	ina			;
	lsr			;
	tax			;
	lda	[spc_ptr], y	; port2,3 = loop point
	sta	REG_APUIO2
	incptr
	sep	#20h

	lda.w	spc_v		; send message
	eor	#80h		;
	ora	#01h		;
	sta.w	spc_v		;
	sta	REG_APUIO1	;-----------------------
-:	cmp	REG_APUIO1	; wait for spc
	bne	-		;-----------------------
	cpx	#0
	beq	end_transfer088	; if datalen != 0
	bra	do_transfer088	; transfer source data

;--------------------------------------------------------------
; spc_ptr+y: source address
; x = length of transfer (WORDS)
;--------------------------------------------------------------
transfer_again088:
	eor	#80h		;
	sta	REG_APUIO1	;
	sta.w	spc_v		;
	incptr			;
-:	cmp	REG_APUIO1	;
	bne	-		;
;--------------------------------------------------------------
do_transfer088:
;--------------------------------------------------------------

	rep	#20h		; transfer 1 word
	lda	[spc_ptr], y	;
	sta	REG_APUIO2	;
	sep	#20h		;
	lda.w	spc_v		;
	dex			;
	bne	transfer_again088	;

	incptr

end_transfer088:
	lda	#0		; final word was transferred
	sta	REG_APUIO1	; write p1=0 to terminate
	sta.w	spc_v		;
-:	cmp	REG_APUIO1	;
	bne	-		;
	sta.w	spc_pr+1
	rts

;--------------------------------------------------------------
; spc2 = table offset
; x = index
;
; returns: spc_ptr = 0,0,bank, Y = address
get_address088:
;--------------------------------------------------------------

	lda.w	spc_bank	; spc_ptr = bank:SB_MODTABLE+module_id*3
	sta.w	spc_ptr+2	;
	rep	#20h		;
	stx.w	spc1		;
	txa			;
	asl			;
	adc.w	spc1		;
	adc.w	spc2		;
	sta.w	spc_ptr		;

	lda	[spc_ptr]	; read address
	pha			;
	sep	#20h		;
	ldy	#2		;
	lda	[spc_ptr],y	; read bank#

	clc			; spc_ptr = long address to module
	adc.w	spc_bank	;
	sta.w	spc_ptr+2	;
	ply			;
	stz.w	spc_ptr
	stz.w	spc_ptr+1
	rts			;

;----------------------------------------------------------------------
; void spcLoadEffect088(u16 sfxIndex)
spcLoadEffect088:
	php 
	phb 
	sep #$20
	lda #$0
	pha
	plb ; change bank address to 0

	rep #$30
	lda	6,s	; id
	tax
	sep #$20

	ldy	#SB_SRCTABLE	; get address of source
	sty.w	spc2		;
	jsr	get_address088	;--------------------------------------
	lda.w	spc_v		; sync with SPC
-:	cmp	REG_APUIO1	;
	bne	-		;--------------------------------------
	lda	#CMD_LOADE	; write message
	sta	REG_APUIO0	;--------------------------------------
	lda.w	spc_v		; dispatch message and wait
	eor	#80h		;
	ora	#01h		;
	sta.w	spc_v		;
	sta	REG_APUIO1	;
-:	cmp	REG_APUIO1	;
	bne	-		;--------------------------------------
	rep	#20h		; x = length (bytes->words)
	lda	[spc_ptr], y	;
	ina			;
	lsr			;
	incptr			;
	tax			;--------------------------------------
	incptr			; skip loop
	sep	#20h		;--------------------------------------
	jsr	do_transfer088	; transfer data
				;--------------------------------------
	lda.w	spc_sfx_next	; return sfx index
	inc.w	spc_sfx_next	;

	plb
	plp
	rtl

;**********************************************************************
; a = id
; spc1 = params
;**********************************************************************
QueueMessage088:
	sei				; disable IRQ in case user
					; has spcProcess088 in irq handler

	sep	#10h			; queue data in fifo
	ldx.w	spc_fwrite		;
	sta.w	spc_fifo, x		;
	inx				;
	lda.w	spc1			;
	sta.w	spc_fifo, x		;
	inx				;
	lda.w	spc1+1			;
	sta.w	spc_fifo, x		;
	inx				;
	stx.w	spc_fwrite		;
	rep	#10h			;
	cli				;

	plb
	plp
	rtl

;----------------------------------------------------------------------
; void spcFlush088(void)
spcFlush088:
	php 
	phb 
	sep #$20
	lda #$0
	pha
	plb 				; change bank address to 0

spcFlush1088:
	lda.w	spc_fread		; call spcProcess088 until
	cmp.w	spc_fwrite		; fifo becomes empty
	beq	@exit1			;
	jsr	spcProcessMessages088	;
	bra	spcFlush1088		;

@exit1:
	plb
	plp
	rtl

;----------------------------------------------------------------------
xspcFlush088:
;----------------------------------------------------------------------
	lda.w	spc_fread		; call spcProcess088 until
	cmp.w	spc_fwrite		; fifo becomes empty
	beq	@exit			;
	jsr	xspcProcessMessages088	;
	bra	xspcFlush088		;
@exit:	rts				;

xspcProcessMessages088:

	sep	#$10			; 8-bit index during this function
	lda.w	spc_fwrite		; exit if fifo is empty
	cmp.w	spc_fread		;
	beq	@xexit2			;------------------------------
	ldy	#PROCESS_TIME		; y = process time
;----------------------------------------------------------------------
@xprocess_again:
;----------------------------------------------------------------------
	lda.w	spc_v			; test if spc is ready
	cmp	REG_APUIO1		;
	bne	@xnext			; no: decrement time
					;------------------------------
	ldx.w	spc_fread		; copy message arguments
	lda.w	spc_fifo, x		; and update fifo read pos
	sta	REG_APUIO0		;
	sta.w	spc_pr+0
	inx				;
	lda.w	spc_fifo, x		;
	sta	REG_APUIO2		;
	sta.w	spc_pr+2
	inx				;
	lda.w	spc_fifo, x		;
	sta	REG_APUIO3		;
	sta.w	spc_pr+3
	inx				;
	stx.w	spc_fread		;------------------------------
	lda.w	spc_v			; dispatch message
	eor	#80h			;
	sta.w	spc_v			;
	sta	REG_APUIO1		;------------------------------
	sta.w	spc_pr+1
	lda.w	spc_fread		; exit if fifo has become empty
	cmp.w	spc_fwrite		;
	beq	@xexit2			;
;----------------------------------------------------------------------
@xnext:
;----------------------------------------------------------------------
	lda	REG_SLHV		; latch H/V and test for change
	lda	REG_OPVCT		;------------------------------
	cmp.w	spc1			; we will loop until the VCOUNT
	beq	@xprocess_again		; changes Y times
	sta.w	spc1			;
	dey				;
	bne	@xprocess_again		;
;----------------------------------------------------------------------
@xexit2:
;----------------------------------------------------------------------
	rep	#$10			; restore 16-bit index
	rts				;

;----------------------------------------------------------------------
; void spcProcess088(void)
spcProcess088:
	php 
	phb 
	sep #$20
	lda #$0
	pha
	plb 				; change bank address to 0

	lda.w	digi_active
	beq	spcProcessMessages088
	jsr	spcProcessStream088

spcProcessMessages088:

	sep	#10h			; 8-bit index during this function
	lda.w	spc_fwrite		; exit if fifo is empty
	cmp.w	spc_fread		;
	beq	@exit2			;------------------------------
	ldy	#PROCESS_TIME		; y = process time
;----------------------------------------------------------------------
@process_again:
;----------------------------------------------------------------------
	lda.w	spc_v			; test if spc is ready
	cmp	REG_APUIO1		;
	bne	@next			; no: decrement time
					;------------------------------
	ldx.w	spc_fread		; copy message arguments
	lda.w	spc_fifo, x		; and update fifo read pos
	sta	REG_APUIO0		;
	sta.w	spc_pr+0
	inx				;
	lda.w	spc_fifo, x		;
	sta	REG_APUIO2		;
	sta.w	spc_pr+2
	inx				;
	lda.w	spc_fifo, x		;
	sta	REG_APUIO3		;
	sta.w	spc_pr+3
	inx				;
	stx.w	spc_fread		;------------------------------
	lda.w	spc_v			; dispatch message
	eor	#80h			;
	sta.w	spc_v			;
	sta	REG_APUIO1		;------------------------------
	sta.w	spc_pr+1
	lda.w	spc_fread		; exit if fifo has become empty
	cmp.w	spc_fwrite		;
	beq	@exit2			;
;----------------------------------------------------------------------
@next:
;----------------------------------------------------------------------
	lda	REG_SLHV		; latch H/V and test for change
	lda	REG_OPVCT		;------------------------------
	cmp.w	spc1			; we will loop until the VCOUNT
	beq	@process_again		; changes Y times
	sta.w	spc1			;
	dey				;
	bne	@process_again		;
;----------------------------------------------------------------------
@exit2:
;----------------------------------------------------------------------
	rep	#$10			; restore 16-bit index
	plb 
	plp 
	rtl 

;---------------------------------------------------------------------------------
; void spcPlay088(u8 startPos)
spcPlay088:
	php 
	phb 
	sep #$20
	lda #$0
	pha
	plb 				; change bank address to 0

	lda	6,s				; module_id

	sta.w	spc1+1			; id -- xx
	lda	#CMD_PLAY		;
	jmp	QueueMessage088		;

;---------------------------------------------------------------------------------
; void spcStop088(void)
spcStop088:
	php 				;
	phb 				; 
	sep #$20
	lda #$0
	pha
	plb ; change bank address to 0

	lda	#CMD_STOP
	jmp	QueueMessage088

;---------------------------------------------------------------------------------
; void spcPauseMusic088(void)
spcPauseMusic088:
	php 
	phb 
	sep #$20
	lda #$0
	pha
	plb

	lda	#CMD_PAUSE
	jmp	QueueMessage088

;---------------------------------------------------------------------------------
; void spcResumeMusic088(void)
spcResumeMusic088:
	php 
	phb 
	sep #$20
	lda #$0
	pha
	plb

	lda	#CMD_RESUME
	jmp	QueueMessage088

;---------------------------------------------------------------------------------
; void spcSetModuleVolume088(u8 vol)
spcSetModuleVolume088:
	php
	phb
	sep #$20
	lda #$0
	pha
	plb ; change bank address to 0

	lda	6,s	; volume

;	txa				;queue:
	sta.w	spc1+1			; id -- vv
	lda	#CMD_MVOL		;
	jmp	QueueMessage088		;

;---------------------------------------------------------------------------------
; void spcFadeModuleVolume088(u16 vol, u16 fadespeed)
spcFadeModuleVolume088:
	php
	phb
	sep #$20
	lda #$0
	pha
	plb ; change bank address to 0

	rep #$20
	lda	6,s	; speed
	tay
	lda	8,s	; target volume
	tax
	sep #$20

	txa				;queue:
	sta.w	spc1+1			; id xx yy
	tya				;
	sta.w	spc1			;
	lda	#CMD_FADE
	jmp	QueueMessage088

;---------------------------------------------------------------------------------
; void spcEffect088(u16 pitch, u16 sfxIndex, u8 volpan)
spcEffect088:
	php
	phb
	sep #$20
	lda #$0
	pha
	plb ; change bank address to 0

	rep #$20
	lda	6,s	; pitch
	tay
	lda	8,s	; id
	tax
	sep #$20
	lda	10,s	; v*16 + p

	sta.w	spc1			; spc1.l = "vp"
	sty.w	spc2			; spc1.h = "sh"
	txa				;
	asl				;
	asl				;
	asl				;
	asl				;
	ora.w	spc2			;
	sta.w	spc1+1			;------------------------------
	lda	#CMD_FX			; queue FX message
	jmp	QueueMessage088		;

;---------------------------------------------------------------------------------
; u8 spcGetMusicPosition088(void)
spcGetMusicPosition088: 
	php
	sep #$20
	stz.b tcc__r0
	lda.l REG_APUIO3
	sta.b tcc__r0
	rep #$20
	plp
	rtl

;======================================================================
;
; STREAMING
;
;======================================================================

;---------------------------------------------------------------------------------
; void spcSetSoundTable088(char *sndTableAddr);
spcSetSoundTable088:
	php 
	phb 
	sep #$20
	lda #$0
	pha
	plb 					; change bank address to 0

	rep #$20
	lda	6,s					; src (lower 16 bits)
	sta.w	SoundTable
	sep #$20
	lda	8,s					; src bank
	sta.w SoundTable+2

	plb
	plp
	rtl			; return

;----------------------------------------------------------------------
; void spcAllocateSoundRegion088(u8 size)
spcAllocateSoundRegion088:
	php 
	phb 				
	sep #$20
	lda #$0
	pha
	plb 				; change bank address to 0

	lda	6,s				; size of buffer
	pha					; flush command queue
	jsr	xspcFlush088		;
						;
	lda.w	spc_v			; wait for spc
-:	cmp	REG_APUIO1		;
	bne	-				;
;----------------------------------------------------------------------
	pla					; set parameter
	sta	REG_APUIO3		;
;----------------------------------------------------------------------
	lda	#CMD_SSIZE		; set command
	sta	REG_APUIO0		;
	sta.w	spc_pr+0		;
;----------------------------------------------------------------------
	lda.w	spc_v			; send message
	eor	#128			;
	sta	REG_APUIO1		;
	sta.w	spc_v			;
	sta.w	spc_pr+1		;
;----------------------------------------------------------------------
	plb
	plp 
	rtl 

;----------------------------------------------------------------------
; void spcPlaySound088(u8 sndIndex)
spcPlaySound088:
	php 
	phb 

	sep #$20
	lda #$0
	pha
	plb ; change bank address to 0

	lda	6,s	; index of sound

	xba
	lda	#128
	xba
	ldx	#-1
	ldy	#-1
	jmp	spcPlaySoundEx088

;----------------------------------------------------------------------
; void spcPlaySoundV088(u8 sndIndex, u16 volume)
spcPlaySoundV088:
	php 
	phb 

	sep #$20
	lda #$0
	pha
	plb ; change bank address to 0

	rep #$20
	lda	6,s	; volume of sound
	tay
		sep #$20
	lda	8,s	; index of sound

	xba
	lda	#128
	xba
	ldx	#-1
	jmp	spcPlaySoundEx088

;----------------------------------------------------------------------
; a = index
; b = pitch
; y = vol (0-15)
; x = pan (0-15, 8=center)
;======================================================================
spcPlaySoundEx088:
;======================================================================
	sep	#10h			; push 8bit vol,pan on stack
	phy				;
	phx				;
;----------------------------------------------------------------------------
	rep	#30h			; um
	pha				;
;----------------------------------------------------------------------------
	and	#0FFh			; y = sound table index
	asl				;
	asl				;
	asl				;
	tay				;
;----------------------------------------------------------------------------
	pla				; a = rate
	xba				;
	and	#255			; clear B
	sep	#20h			;
;----------------------------------------------------------------------------
	cmp	#0			; if a < 0 then use default
	bmi	@use_default_pitch	; otherwise use direct
	sta.w	digi_pitch		;
	bra	@direct_pitch		;
@use_default_pitch:			;
	lda	[SoundTable], y		;
	sta.w	digi_pitch		;
@direct_pitch:				;
;----------------------------------------------------------------------------
	tax				; set transfer rate
	lda.l	digi_rates088, x ;lda	digi_rates088.w, x		; fixed by KunfuFurby 180210, tks !
	sta.w	digi_copyrate		;
;----------------------------------------------------------------------------
	iny				; [point to PAN]
	pla				; if pan <0 then use default
	bmi	@use_default_pan	; otherwise use direct
	sta.w	spc1
	bra	@direct_pan
@use_default_pan:
	lda	[SoundTable], y
	sta.w	spc1
@direct_pan:
;----------------------------------------------------------------------------
	iny				; [point to VOL]
	pla				; if vol < 0 then use default
	bmi	@use_default_vol	; otherwise use direct
	bra	@direct_vol
@use_default_vol:
	lda	[SoundTable], y
@direct_vol:
;----------------------------------------------------------------------------
	asl				; vp = (vol << 4) | pan
	asl				;
	asl				;
	asl				;
	ora.w	spc1			;
	sta.w	digi_vp			;
;----------------------------------------------------------------------------
	iny				; [point to LENGTH]
	rep	#20h			; copy length
	lda	[SoundTable], y		;
	sta.w	digi_remain		;
;----------------------------------------------------------------------------
	iny				; [point to SOURCE]
	iny				;
	lda	[SoundTable], y		; copy SOURCE also make +2 copy
	iny				;
	iny				;
	sta.w	digi_src		;
	ina				;
	ina				;
	sta.w	digi_src2		;
	sep	#20h			;
	lda	[SoundTable], y		;
	sta.w	digi_src+2		;
	sta.w	digi_src2+2		;
;----------------------------------------------------------------------------
	lda	#1			; set flags
	sta.w	digi_init		;
	sta.w	digi_active		;
;----------------------------------------------------------------------------
	plb
	plp 
	rtl

;============================================================================
spcProcessStream088:
;============================================================================
	rep	#20h			; test if there is data to copy
	lda.w	digi_remain		;
	bne	+			;
	sep	#20h			;
	stz.w	digi_active		;
	rts				;
+:	sep	#20h			;
;-----------------------------------------------------------------------
	lda.w	spc_pr+0		; send STREAM signal
	ora	#128			;
	sta	REG_APUIO0		;
;-----------------------------------------------------------------------
	ldx	#SPC_WDOG_INIT		; watchdog: X counts down (free here)
-:	bit	REG_APUIO0		; wait for SPC to ack the stream
	bmi	@stream_ready		;
	dex				;
	bne	-			;
	jmp	@stream_abort		; SPC never answered -> recover
@stream_ready:
;-----------------------------------------------------------------------
	stz	REG_APUIO1		; if digi_init then:
	lda.w	digi_init		;   clear digi_init
	beq	@no_init		;   set newnote flag
	stz.w	digi_init		;   copy vp
	lda.w	digi_vp			;   copy pan
	sta	REG_APUIO2		;   copy pitch
	lda.w	digi_pitch		;
	sta	REG_APUIO3		;
	lda	#1			;
	sta	REG_APUIO1		;
	lda.w	digi_copyrate		; copy additional data
	clc				;
	adc	#INIT_DATACOPY		;
	bra	@newnote		;
@no_init:				;
;-----------------------------------------------------------------------
	lda.w	digi_copyrate		; get copy rate
@newnote:
	rep	#20h			; saturate against remaining length
	and	#0FFh			;
	cmp.w	digi_remain		;
	bcc	@nsatcopy		;
	lda.w	digi_remain		;
	stz.w	digi_remain		;
	bra	@copysat		;
@nsatcopy:				;
;-----------------------------------------------------------------------
	pha				; subtract amount from remaining
	sec				;
	sbc.w	digi_remain		;
	eor	#0FFFFH			;
	ina				;
	sta.w	digi_remain		;
	pla				;
@copysat:				;
;-----------------------------------------------------------------------
	sep	#20h			; send copy amount
	sta	REG_APUIO0		;
;-----------------------------------------------------------------------
	sep	#10h			; spc1 = nn*3 (amount of tribytes to copy)
	tax				; x = vbyte
	sta.w	spc1			;
	asl				;
	clc				;
	adc.w	spc1			;
	sta.w	spc1			;
	ldy	#0			;
;-----------------------------------------------------------------------


@next_block:

	lda	[digi_src2], y
	sta.w	spc2
	rep	#20h			; read 2 bytes
	lda	[digi_src], y		;
	stz.w	spc_wdog		; arm (0; first dec wraps to FFFF; keeps A)
-:	cpx	REG_APUIO0		;-sync with spc
	beq	@block_ready		;
	dec.w	spc_wdog		;
	bne	-			;
	jmp	@stream_abort		; SPC stalled -> recover
@block_ready:
	inx				; increment v
	sta	REG_APUIO2		; write 2 bytes
	sep	#20h			;
	lda.w	spc2			; copy third byte
	sta	REG_APUIO1		;
	stx	REG_APUIO0		; send data
	iny				; increment pointer
	iny				;
	iny				;
	dec.w	spc1			; decrement block counter
	bne	@next_block		;
;-----------------------------------------------------------------------
	rep	#20h			; final wait, watchdogged
	stz.w	spc_wdog		;
-:	cpx	REG_APUIO0		; wait for spc
	beq	@fin_ok		;
	dec.w	spc_wdog		;
	bne	-			;
	jmp	@stream_abort		; SPC stalled -> recover
@fin_ok:
	sep	#20h			;
@stream_restore:
;-----------------------------------------------------------------------:
	lda.w	spc_pr+0		; restore port data
	sta	REG_APUIO0		;
	lda.w	spc_pr+1		;
	sta	REG_APUIO1		;
	lda.w	spc_pr+2		;
	sta	REG_APUIO2		;
	lda.w	spc_pr+3		;
	sta	REG_APUIO3		;
;-----------------------------------------------------------------------
	tya				; add offset to source
	rep	#31h			;
	and	#255			;
	adc.w	digi_src		;
	sta.w	digi_src		;
	ina				;
	ina				;
	sta.w	digi_src2		;
	sep	#20h			;
;-----------------------------------------------------------------------
	rts				;
;-----------------------------------------------------------------------
@stream_abort:				; SPC did not respond: drop effect, recover
	sep	#20h			;
	stz.w	digi_active		; stop re-entry (digi_remain left; gated by active)
	bra	@stream_restore		; share the port restore (digi_src fix-up is harmless)

digi_rates088:
	.db	0, 3, 5, 7, 9, 11, 13

; One queue command for one complete/partial burst; count0 cancels one player.
spcBurst088:
 php
 phb
 sep #$20
 lda #0
 pha
 plb
 rep #$20
 lda 8,s
 sep #$20
 sta.w spc1
 lda 6,s
 sta.w spc1+1
 lda #12
 jmp QueueMessage088

.ENDS

; no more compiled with current toolchain as tasm is only windows compatible
; and we never made some changes in the SPC-700 driver
.INCLUDE "src/spc088.inc"


