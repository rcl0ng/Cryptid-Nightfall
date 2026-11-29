/* v1.0.2: sprite-only score glyphs, safe badges and explicit completion presentation. */
extern char popupGlyphs107,flameFrames107;
u8 popupBuffer107[256];u8 *scoreSources107[4];
u16 popupJob107=0,popupSent107[2],popupHave107[2]={65535,65535},flameHave107=65535;
void popupDraw107(void);void packScore107(u16 p);void overlayVblank107(void);
void badgeRender107(void);void bossFire107(u16 i);void advancePrompt107(void);void advanceHud107(void);

extern char badgeMini107;u16 badgeReady107=0;
