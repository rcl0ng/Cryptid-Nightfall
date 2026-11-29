.include "hdr.asm"
; Assets use upper LoROM mirrors, avoiding CPU WRAM banks 7e/7f.
.BASE $80
.section "scene0gfx" superfree priority 120
scene0:
.incbin "assets/scene0.pic"
scene0_end:
.ends
.section "scene0map" superfree
map0:
.incbin "assets/scene0.map"
pal0:
.incbin "assets/scene0.pal"
.ends
.section "scene1gfx" superfree priority 120
scene1:
.incbin "assets/scene1.pic"
scene1_end:
.ends
.section "scene1map" superfree
map1:
.incbin "assets/scene1.map"
pal1:
.incbin "assets/scene1.pal"
.ends
.section "scene2gfx" superfree priority 120
scene2:
.incbin "assets/scene2.pic"
scene2_end:
.ends
.section "scene2map" superfree
map2:
.incbin "assets/scene2.map"
pal2:
.incbin "assets/scene2.pal"
.ends
.section "scene3gfx" superfree priority 110
scene3:
.incbin "assets/scene3.pic"
scene3_end:
.ends
.section "scene3map" superfree
map3:
.incbin "assets/scene3.map"
pal3:
.incbin "assets/scene3.pal"
.ends
.section "scene4gfx" superfree priority 110
scene4:
.incbin "assets/scene4.pic"
scene4_end:
.ends
.section "scene4map" superfree
map4:
.incbin "assets/scene4.map"
pal4:
.incbin "assets/scene4.pal"
.ends
.section "scene5gfx" superfree priority 110
scene5:
.incbin "assets/scene5.pic"
scene5_end:
.ends
.section "scene5map" superfree
map5:
.incbin "assets/scene5.map"
pal5:
.incbin "assets/scene5.pal"
.ends
.section "scene6gfx" superfree priority 110
scene6:
.incbin "assets/scene6.pic"
scene6_end:
.ends
.section "scene6map" superfree
map6:
.incbin "assets/scene6.map"
pal6:
.incbin "assets/scene6.pal"
.ends
.section "scene7gfx" superfree priority 110
scene7:
.incbin "assets/scene7.pic"
scene7_end:
.ends
.section "scene7map" superfree
map7:
.incbin "assets/scene7.map"
pal7:
.incbin "assets/scene7.pal"
.ends
.section "scene8gfx" superfree priority 110
scene8:
.incbin "assets/scene8.pic"
scene8_end:
.ends
.section "scene8map" superfree
map8:
.incbin "assets/scene8.map"
pal8:
.incbin "assets/scene8.pal"
.ends
.section "scene9gfx" superfree priority 110
scene9:
.incbin "assets/scene9.pic"
scene9_end:
.ends
.section "scene9map" superfree
map9:
.incbin "assets/scene9.map"
pal9:
.incbin "assets/scene9.pal"
.ends
.section "scene10gfx" superfree priority 110
scene10:
.incbin "assets/scene10.pic"
scene10_end:
.ends
.section "scene10map" superfree
map10:
.incbin "assets/scene10.map"
pal10:
.incbin "assets/scene10.pal"
.ends
.section "scene11gfx" superfree priority 110
scene11:
.incbin "assets/scene11.pic"
scene11_end:
.ends
.section "scene11map" superfree
map11:
.incbin "assets/scene11.map"
pal11:
.incbin "assets/scene11.pal"
.ends
.section "scene12gfx" superfree priority 120
scene12:
.incbin "assets/scene12.pic"
scene12_end:
.ends
.section "scene12map" superfree
map12:
.incbin "assets/scene12.map"
pal12:
.incbin "assets/scene12.pal"
.ends
.section "scene13gfx" superfree priority 120
scene13:
.incbin "assets/scene13.pic"
scene13_end:
.ends
.section "scene13map" superfree
map13:
.incbin "assets/scene13.map"
pal13:
.incbin "assets/scene13.pal"
.ends
.section "scene14gfx" superfree priority 120
scene14:
.incbin "assets/scene14.pic"
scene14_end:
.ends
.section "scene14map" superfree
map14:
.incbin "assets/scene14.map"
pal14:
.incbin "assets/scene14.pal"
.ends
.section "scene15gfx" superfree priority 110
scene15:
.incbin "assets/scene15.pic"
scene15_end:
.ends
.section "scene15map" superfree
map15:
.incbin "assets/scene15.map"
pal15:
.incbin "assets/scene15.pal"
.ends
.section "scene16gfx" superfree priority 100
scene16:
.incbin "assets/scene16.pic"
scene16_end:
.ends
.section "scene16map" superfree
map16:
.incbin "assets/scene16.map"
pal16:
.incbin "assets/scene16.pal"
.ends
.section "scene17gfx" superfree priority 110
scene17:
.incbin "assets/scene17.pic"
scene17_end:
.ends
.section "scene17map" superfree
map17:
.incbin "assets/scene17.map"
pal17:
.incbin "assets/scene17.pal"
.ends
.section "scene18gfx" superfree priority 110
scene18:
.incbin "assets/scene18.pic"
scene18_end:
.ends
.section "scene18map" superfree
map18:
.incbin "assets/scene18.map"
pal18:
.incbin "assets/scene18.pal"
.ends
.section "scene19gfx" superfree priority 110
scene19:
.incbin "assets/scene19.pic"
scene19_end:
.ends
.section "scene19map" superfree
map19:
.incbin "assets/scene19.map"
pal19:
.incbin "assets/scene19.pal"
.ends
.section "scene20gfx" superfree priority 120
scene20:
.incbin "assets/scene20.pic"
scene20_end:
.ends
.section "scene20map" superfree
map20:
.incbin "assets/scene20.map"
pal20:
.incbin "assets/scene20.pal"
.ends
.section "scene21gfx" superfree priority 120
scene21:
.incbin "assets/scene21.pic"
scene21_end:
.ends
.section "scene21map" superfree
map21:
.incbin "assets/scene21.map"
pal21:
.incbin "assets/scene21.pal"
.ends
.section "scene22gfx" superfree priority 120
scene22:
.incbin "assets/scene22.pic"
scene22_end:
.ends
.section "scene22map" superfree
map22:
.incbin "assets/scene22.map"
pal22:
.incbin "assets/scene22.pal"
.ends
.section "scene23gfx" superfree priority 120
scene23:
.incbin "assets/scene23.pic"
scene23_end:
.ends
.section "scene23map" superfree
map23:
.incbin "assets/scene23.map"
pal23:
.incbin "assets/scene23.pal"
.ends
.section "scene24gfx" superfree priority 120
scene24:
.incbin "assets/scene24.pic"
scene24_end:
.ends
.section "scene24map" superfree
map24:
.incbin "assets/scene24.map"
pal24:
.incbin "assets/scene24.pal"
.ends
.section "scene25gfx" superfree priority 120
scene25:
.incbin "assets/scene25.pic"
scene25_end:
.ends
.section "scene25map" superfree
map25:
.incbin "assets/scene25.map"
pal25:
.incbin "assets/scene25.pal"
.ends
.section "scene26gfx" superfree priority 120
scene26:
.incbin "assets/scene26.pic"
scene26_end:
.ends
.section "scene26map" superfree
map26:
.incbin "assets/scene26.map"
pal26:
.incbin "assets/scene26.pal"
.ends
.section "scene27gfx" superfree priority 120
scene27:
.incbin "assets/scene27.pic"
scene27_end:
.ends
.section "scene27map" superfree
map27:
.incbin "assets/scene27.map"
pal27:
.incbin "assets/scene27.pal"
.ends
.section "scene28gfx" superfree priority 110
scene28:
.incbin "assets/scene28.pic"
scene28_end:
.ends
.section "scene28map" superfree
map28:
.incbin "assets/scene28.map"
pal28:
.incbin "assets/scene28.pal"
.ends
.section "scene29gfx" superfree priority 110
scene29:
.incbin "assets/scene29.pic"
scene29_end:
.ends
.section "scene29map" superfree
map29:
.incbin "assets/scene29.map"
pal29:
.incbin "assets/scene29.pal"
.ends
.section "scene30gfx" superfree priority 110
scene30:
.incbin "assets/scene30.pic"
scene30_end:
.ends
.section "scene30map" superfree
map30:
.incbin "assets/scene30.map"
pal30:
.incbin "assets/scene30.pal"
.ends
.section "scene31gfx" superfree priority 110
scene31:
.incbin "assets/scene31.pic"
scene31_end:
.ends
.section "scene31map" superfree
map31:
.incbin "assets/scene31.map"
pal31:
.incbin "assets/scene31.pal"
.ends
.section "scene32gfx" superfree priority 110
scene32:
.incbin "assets/scene32.pic"
scene32_end:
.ends
.section "scene32map" superfree
map32:
.incbin "assets/scene32.map"
pal32:
.incbin "assets/scene32.pal"
.ends
.section "scene33gfx" superfree priority 110
scene33:
.incbin "assets/scene33.pic"
scene33_end:
.ends
.section "scene33map" superfree
map33:
.incbin "assets/scene33.map"
pal33:
.incbin "assets/scene33.pal"
.ends
.section "scene34gfx" superfree priority 110
scene34:
.incbin "assets/scene34.pic"
scene34_end:
.ends
.section "scene34map" superfree
map34:
.incbin "assets/scene34.map"
pal34:
.incbin "assets/scene34.pal"
.ends
.section "scene35gfx" superfree priority 110
scene35:
.incbin "assets/scene35.pic"
scene35_end:
.ends
.section "scene35map" superfree
map35:
.incbin "assets/scene35.map"
pal35:
.incbin "assets/scene35.pal"
.ends
.section "scene36gfx" superfree priority 110
scene36:
.incbin "assets/scene36.pic"
scene36_end:
.ends
.section "scene36map" superfree
map36:
.incbin "assets/scene36.map"
pal36:
.incbin "assets/scene36.pal"
.ends
.section "sprites" superfree priority 110
sprites:
.incbin "assets/sprites.pic"
sprites_end:
spal:
.incbin "assets/sprites.pal"
.ends
.section "route0gfx" superfree priority 120
route0:
.incbin "assets/route0.pic"
route0_end:
.ends
.section "route1gfx" superfree priority 120
route1:
.incbin "assets/route1.pic"
route1_end:
.ends
.section "route2gfx" superfree priority 120
route2:
.incbin "assets/route2.pic"
route2_end:
.ends
.section "route3gfx" superfree priority 120
route3:
.incbin "assets/route3.pic"
route3_end:
.ends
.section "route4gfx" superfree priority 120
route4:
.incbin "assets/route4.pic"
route4_end:
.ends
.section "route5gfx" superfree priority 120
route5:
.incbin "assets/route5.pic"
route5_end:
.ends
.section "route6gfx" superfree priority 120
route6:
.incbin "assets/route6.pic"
route6_end:
.ends
.section "route7gfx" superfree priority 120
route7:
.incbin "assets/route7.pic"
route7_end:
.ends
.section "route8gfx" superfree priority 120
route8:
.incbin "assets/route8.pic"
route8_end:
.ends
.section "route9gfx" superfree priority 120
route9:
.incbin "assets/route9.pic"
route9_end:
.ends
.section "route10gfx" superfree priority 120
route10:
.incbin "assets/route10.pic"
route10_end:
.ends
.section "route11gfx" superfree priority 120
route11:
.incbin "assets/route11.pic"
route11_end:
.ends
.section "route12gfx" superfree priority 120
route12:
.incbin "assets/route12.pic"
route12_end:
.ends
.section "route13gfx" superfree priority 120
route13:
.incbin "assets/route13.pic"
route13_end:
.ends
.section "actor0gfx" superfree priority 120
actor0:
.incbin "assets/actor0.rle"
actor0_end:
.ends
.section "actor1gfx" superfree priority 120
actor1:
.incbin "assets/actor1.rle"
actor1_end:
.ends
.section "actor2gfx" superfree priority 120
actor2:
.incbin "assets/actor2.rle"
actor2_end:
.ends
.section "actor3gfx" superfree priority 120
actor3:
.incbin "assets/actor3.rle"
actor3_end:
.ends
.section "actor4gfx" superfree priority 120
actor4:
.incbin "assets/actor4.rle"
actor4_end:
.ends
.section "actor5gfx" superfree priority 120
actor5:
.incbin "assets/actor5.rle"
actor5_end:
.ends
.section "actor6gfx" superfree priority 120
actor6:
.incbin "assets/actor6.rle"
actor6_end:
.ends
.section "actor7gfx" superfree priority 120
actor7:
.incbin "assets/actor7.rle"
actor7_end:
.ends
.section "actor8gfx" superfree priority 120
actor8:
.incbin "assets/actor8.rle"
actor8_end:
.ends
.section "actor9gfx" superfree priority 120
actor9:
.incbin "assets/actor9.rle"
actor9_end:
.ends
.section "actor10gfx" superfree priority 120
actor10:
.incbin "assets/actor10.rle"
actor10_end:
.ends
.section "actor11gfx" superfree priority 120
actor11:
.incbin "assets/actor11.rle"
actor11_end:
.ends
.section "mask0gfx" superfree priority 100
mask0:
.incbin "assets/mask0.bin"
mask0_end:
.ends
.section "mask1gfx" superfree priority 100
mask1:
.incbin "assets/mask1.bin"
mask1_end:
.ends
.section "mask2gfx" superfree priority 100
mask2:
.incbin "assets/mask2.bin"
mask2_end:
.ends
.section "mask3gfx" superfree priority 100
mask3:
.incbin "assets/mask3.bin"
mask3_end:
.ends
.section "mask4gfx" superfree priority 100
mask4:
.incbin "assets/mask4.bin"
mask4_end:
.ends
.section "mask5gfx" superfree priority 100
mask5:
.incbin "assets/mask5.bin"
mask5_end:
.ends
.section "mask6gfx" superfree priority 100
mask6:
.incbin "assets/mask6.bin"
mask6_end:
.ends
.section "mask7gfx" superfree priority 100
mask7:
.incbin "assets/mask7.bin"
mask7_end:
.ends
.section "mask8gfx" superfree priority 100
mask8:
.incbin "assets/mask8.bin"
mask8_end:
.ends
.section "mask9gfx" superfree priority 100
mask9:
.incbin "assets/mask9.bin"
mask9_end:
.ends
.section "mask10gfx" superfree priority 100
mask10:
.incbin "assets/mask10.bin"
mask10_end:
.ends
.section "mask11gfx" superfree priority 100
mask11:
.incbin "assets/mask11.bin"
mask11_end:
.ends
.section "actorPalsgfx" superfree
actorPals:
.incbin "assets/actorPals.pal"
actorPals_end:
.ends
.section "bossPalsgfx" superfree
bossPals:
.incbin "assets/bossPals.pal"
bossPals_end:
.ends
.section "feedbackgfx" superfree
feedback:
.incbin "assets/feedback.pic"
feedback_end:
.ends
.section "chasePropsgfx" superfree priority 100
chaseProps:
.incbin "assets/chaseProps.pic"
chaseProps_end:
.ends
.section "roadtilesgfx" superfree
roadtiles:
.incbin "assets/roadtiles.pc7"
roadtiles_end:
; Keep the end pointer representable when the linker packs this section.
.db 0
.ends
.section "roadmapgfx" superfree priority 110
roadmap:
.incbin "assets/roadmap.mp7"
roadmap_end:
.ends
.section "roadpalgfx" superfree
roadpal:
.incbin "assets/roadpal.pal"
roadpal_end:
.ends
.section "roadPXgfx" superfree
roadPX:
.incbin "assets/roadPX.bin"
roadPX_end:
.ends
.section "roadPYgfx" superfree
roadPY:
.incbin "assets/roadPY.bin"
roadPY_end:
.ends
.section "roadModegfx" superfree
roadMode:
.incbin "assets/roadMode.bin"
roadMode_end:
.ends

.section "road_sky" superfree
roadsky: .incbin "assets/roadsky.pic"
roadskymap: .incbin "assets/roadsky.map"
roadskypal: .incbin "assets/roadsky.pal"
.ends

.section "v07_gamefont" superfree
gamefont:
.incbin "assets/gamefont.pic"
.ends

.section "v07_healthbars" superfree
healthbars:
.incbin "assets/healthbars.pic"
.ends

.section "v07_ui" superfree
uiPal:
.incbin "assets/ui.pal"
.ends

.section "v07_ufomark" superfree
ufomark:
.incbin "assets/ufomark.pic"
.ends

.section "v07_cover0" superfree
cover0:
.incbin "assets/cover0.pic"
.ends

.section "v07_cover1" superfree
cover1:
.incbin "assets/cover1.pic"
.ends

.section "v07_cover2" superfree
cover2:
.incbin "assets/cover2.pic"
.ends

.section "v07_cover3" superfree
cover3:
.incbin "assets/cover3.pic"
.ends

.section "v07_cover4" superfree
cover4:
.incbin "assets/cover4.pic"
.ends

.section "v07_cover5" superfree
cover5:
.incbin "assets/cover5.pic"
.ends

.section "v07_cover6" superfree
cover6:
.incbin "assets/cover6.pic"
.ends

.section "v07_actor12" superfree priority 120
actor12:
.incbin "assets/actor12.rle"
.ends

.section "v07_actor13" superfree priority 120
actor13:
.incbin "assets/actor13.rle"
.ends

.section "v07_actor14" superfree priority 120
actor14:
.incbin "assets/actor14.rle"
.ends

.section "v07_actor15" superfree priority 120
actor15:
.incbin "assets/actor15.rle"
.ends

.section "v07_actor16" superfree priority 120
actor16:
.incbin "assets/actor16.rle"
.ends

.section "v07_actor17" superfree priority 120
actor17:
.incbin "assets/actor17.rle"
.ends

.section "v07_mask12" superfree priority 100
mask12:
.incbin "assets/mask12.bin"
.ends

.section "v07_mask13" superfree priority 100
mask13:
.incbin "assets/mask13.bin"
.ends

.section "v07_mask14" superfree priority 100
mask14:
.incbin "assets/mask14.bin"
.ends

.section "v07_mask15" superfree priority 100
mask15:
.incbin "assets/mask15.bin"
.ends

.section "v07_mask16" superfree priority 100
mask16:
.incbin "assets/mask16.bin"
.ends

.section "v07_mask17" superfree priority 100
mask17:
.incbin "assets/mask17.bin"
.ends

.section "blank_oam" superfree
blankOam:
.incbin "assets/blankOam.bin"
.ends

.section "ufo_blast_palette" superfree
ufoBlast:
.incbin "assets/ufoBlast.pal"
.ends

.section "v08_actorBounds" superfree
actorBounds:
.incbin "assets/actorBounds.bin"
.ends

.section "v08_largeBounds" superfree
largeBounds:
.incbin "assets/largeBounds.bin"
.ends

.section "v08_bossBounds" superfree
bossBounds:
.incbin "assets/bossBounds.bin"
.ends

.section "v08_ufobanks" superfree
ufobanks:
.incbin "assets/ufobanks.pic"
.ends

.section "boss_icons_v08" superfree
bossIcons:
.incbin "assets/bossIcons.pic"
.ends

.section "fieldicons082" superfree
fieldIcons:
.incbin "assets/fieldIcons.pic"
.ends

.section "v085_hudWeapons" superfree
hudWeapons:
.incbin "assets/hudWeapons.pic"
.ends

.section "v085_rewardTiles" superfree
rewardTiles:
.incbin "assets/rewardTiles.pic"
.ends

.section "v085_growWide" superfree
growWide:
.incbin "assets/growWide.bin"
.ends

.section "v085_roadRewards0" superfree
roadRewards0:
.incbin "assets/roadRewards0.pic"
.ends

.section "v085_roadRewards1" superfree
roadRewards1:
.incbin "assets/roadRewards1.pic"
.ends

.section "v085_roadRewards2" superfree
roadRewards2:
.incbin "assets/roadRewards2.pic"
.ends

.section "v085_growth0" superfree priority 100
grow0:
grow0mid:
grow0hi:
growB0:
.incbin "assets/grow100_0.rle"
.ends
.section "growthMask086_0" superfree
growmask0:
growmaskB0:
.incbin "assets/growmask0.bin"
.ends

.section "v085_growth1" superfree priority 120
grow1:
growB1:
.incbin "assets/grow100_1.rle"
.ends
.section "growthMask086_1" superfree
growmask1:
growmaskB1:
.incbin "assets/growmask1.bin"
.ends

.section "v085_growth2" superfree priority 120
grow2:
growB2:
.incbin "assets/grow100_2.rle"
.ends
.section "growthMask086_2" superfree
growmask2:
growmaskB2:
.incbin "assets/growmask2.bin"
.ends

.section "v085_growth3" superfree priority 120
grow3:
growB3:
.incbin "assets/grow100_3.rle"
.ends
.section "growthMask086_3" superfree
growmask3:
growmaskB3:
.incbin "assets/growmask3.bin"
.ends

.section "v085_growth4" superfree priority 120
grow4:
growB4:
.incbin "assets/grow100_4.rle"
.ends
.section "growthMask086_4" superfree
growmask4:
growmaskB4:
.incbin "assets/growmask4.bin"
.ends

.section "v085_growth5" superfree priority 120
grow5:
growB5:
.incbin "assets/grow100_5.rle"
.ends
.section "growthMask086_5" superfree
growmask5:
growmaskB5:
.incbin "assets/growmask5.bin"
.ends

.section "v085_growth6" superfree priority 120
grow6:
growB6:
.incbin "assets/grow100_6.rle"
.ends
.section "growthMask086_6" superfree
growmask6:
growmaskB6:
.incbin "assets/growmask6.bin"
.ends

.section "v085_growth7" superfree priority 120
grow7:
growB7:
.incbin "assets/grow100_7.rle"
.ends
.section "growthMask086_7" superfree
growmask7:
growmaskB7:
.incbin "assets/growmask7.bin"
.ends

.section "v085_growth8" superfree priority 120
grow8:
growB8:
.incbin "assets/grow100_8.rle"
.ends
.section "growthMask086_8" superfree
growmask8:
growmaskB8:
.incbin "assets/growmask8.bin"
.ends

.section "v085_growth9" superfree priority 120
grow9:
growB9:
.incbin "assets/grow100_9.rle"
.ends
.section "growthMask086_9" superfree
growmask9:
growmaskB9:
.incbin "assets/growmask9.bin"
.ends

.section "v085_growth10" superfree priority 120
grow10:
growB10:
.incbin "assets/grow100_10.rle"
.ends
.section "growthMask086_10" superfree
growmask10:
growmaskB10:
.incbin "assets/growmask10.bin"
.ends

.section "v085_growth11" superfree priority 120
grow11:
growB11:
.incbin "assets/grow100_11.rle"
.ends
.section "growthMask086_11" superfree
growmask11:
growmaskB11:
.incbin "assets/growmask11.bin"
.ends

.section "v085_growth12" superfree priority 120
grow12:
growB12:
.incbin "assets/grow100_12.rle"
.ends
.section "growthMask086_12" superfree
growmask12:
growmaskB12:
.incbin "assets/growmask12.bin"
.ends

.section "v085_growth13" superfree priority 120
grow13:
growB13:
.incbin "assets/grow100_13.rle"
.ends
.section "growthMask086_13" superfree
growmask13:
growmaskB13:
.incbin "assets/growmask13.bin"
.ends

.section "v085_growth14" superfree priority 120
grow14:
growB14:
.incbin "assets/grow100_14.rle"
.ends
.section "growthMask086_14" superfree
growmask14:
growmaskB14:
.incbin "assets/growmask14.bin"
.ends

.section "v085_growth15" superfree priority 120
grow15:
growB15:
.incbin "assets/grow100_15.rle"
.ends
.section "growthMask086_15" superfree
growmask15:
growmaskB15:
.incbin "assets/growmask15.bin"
.ends

.section "v085_growth16" superfree priority 120
grow16:
growB16:
.incbin "assets/grow100_16.rle"
.ends
.section "growthMask086_16" superfree
growmask16:
growmaskB16:
.incbin "assets/growmask16.bin"
.ends

.section "v085_growth17" superfree priority 120
grow17:
growB17:
.incbin "assets/grow100_17.rle"
.ends
.section "growthMask086_17" superfree
growmask17:
growmaskB17:
.incbin "assets/growmask17.bin"
.ends

.section "growthBounds086" superfree
growBounds:
.incbin "assets/growBounds.bin"
.ends

.section "title086gfx" superfree priority 120
scene38:
.incbin "assets/scene38.pic"
scene38_end:
.ends
.section "title086map" superfree
map38:
.incbin "assets/scene38.map"
pal38:
.incbin "assets/scene38.pal"
.ends

.section "road_curves086" superfree
roadCurves086:
.incbin "assets/roadCurves086.bin"
roadBends086:
.incbin "assets/roadBends086.bin"
.ends

.section "effects090_palette" superfree
effects090: .incbin "assets/effects090.pal"
.ends

; v0.9.2 ending and second-form assets (small sections fit LoROM banks).
.section "v092_form_meta" superfree
formPal:
.incbin "assets/form.pal"
formBounds:
.incbin "assets/formBounds.bin"
dialogFill:
.incbin "assets/dialogFill.pic"
.ends

.section "road_offsets092" superfree
roadOffsets092:
.incbin "assets/roadOffsets092.bin"
.ends

.section "v095_paleBoss" superfree
paleBoss: .incbin "assets/paleBoss.pal"
.ends

.section "v095_roadside" superfree
roadside: .incbin "assets/roadside.pic"
.ends

.section "v095_roadsidePal" superfree
roadsidePal: .incbin "assets/roadsidePal.pal"
.ends




.section "v095_morphBounds" superfree
morphBounds: .incbin "assets/morphBounds.bin"
.ends

.section "v095_gameover" superfree
gameover: .incbin "assets/gameover.pic"
.ends

.section "v095_scene40" superfree priority 110
scene40: .incbin "assets/scene40.pic"
scene40_end:
.ends
.section "v095_map40" superfree
map40: .incbin "assets/scene40.map"
pal40: .incbin "assets/scene40.pal"
.ends

.section "v095_scene41" superfree priority 110
scene41: .incbin "assets/scene41.pic"
scene41_end:
.ends
.section "v095_map41" superfree
map41: .incbin "assets/scene41.map"
pal41: .incbin "assets/scene41.pal"
.ends

.section "v095_highwayMoth" superfree
highwayMoth: .incbin "assets/highwayMoth.rle"
.ends

.section "v095_highwayMothMask" superfree
highwayMothMask: .incbin "assets/highwayMothMask.bin"
.ends

.section "v095_highwayMothBounds" superfree
highwayMothBounds: .incbin "assets/highwayMothBounds.bin"
.ends

.section "v096_packedMorph0" superfree priority 110
packedMorph0: .incbin "assets/packedMorph0.rle"
.ends

.section "v096_packedMorph1" superfree priority 110
packedMorph1: .incbin "assets/packedMorph1.rle"
.ends

.section "v096_packedMorph2" superfree priority 110
packedMorph2: .incbin "assets/packedMorph2.rle"
.ends

.section "v096_packedMorph3" superfree priority 110
packedMorph3: .incbin "assets/packedMorph3.rle"
.ends

.section "asset096_highwaySaucer" superfree
highwaySaucer: .incbin "assets/highwaySaucer.rle"
.ends

.section "asset096_highwaySaucerMask" superfree
highwaySaucerMask: .incbin "assets/highwaySaucerMask.bin"
.ends

.section "asset096_highwaySaucerBounds" superfree
highwaySaucerBounds: .incbin "assets/highwaySaucerBounds.bin"
.ends

.section "asset096_highwaySaucerPal" superfree
highwaySaucerPal: .incbin "assets/highwaySaucer.pal"
.ends

.section "asset096_hudTail096" superfree
hudTail096: .incbin "assets/hudTail096.pic"
.ends

.section "asset096_deathIcons096" superfree
deathIcons096: .incbin "assets/deathIcons096.pic"
.ends

.section "asset096_entrancePal096" superfree
entrancePal096: .incbin "assets/entrance096.pal"
.ends

.section "asset096_entrance096_0" superfree
entrance096_0: .incbin "assets/entrance096_0.pic"
.ends

.section "asset096_entrance096_1" superfree
entrance096_1: .incbin "assets/entrance096_1.pic"
.ends

.section "asset096_entrance096_2" superfree
entrance096_2: .incbin "assets/entrance096_2.pic"
.ends

.section "asset096_entrance096_3" superfree
entrance096_3: .incbin "assets/entrance096_3.pic"
.ends

.section "asset096_entrance096_4" superfree
entrance096_4: .incbin "assets/entrance096_4.pic"
.ends

.section "asset096_entrance096_5" superfree
entrance096_5: .incbin "assets/entrance096_5.pic"
.ends

.section "asset096_entrance096_6" superfree
entrance096_6: .incbin "assets/entrance096_6.pic"
.ends

.section "gameoverPalette096" superfree
gameoverPal096: .incbin "assets/gameoverPal096.pal"
.ends

.section "red_splatter062" superfree
redBurst062: .incbin "assets/redBurst062.pal"
.ends

.section "rotated_bursts062" superfree
fieldIcons062_0: .incbin "assets/fieldIcons062_0.pic"
fieldIcons062_1: .incbin "assets/fieldIcons062_1.pic"
fieldIcons062_2: .incbin "assets/fieldIcons062_2.pic"
.ends

.section "pickups_effects063" superfree
fieldIcons063_0: .incbin "assets/fieldIcons063_0.pic"
fieldIcons063_1: .incbin "assets/fieldIcons063_1.pic"
fieldIcons063_2: .incbin "assets/fieldIcons063_2.pic"
fieldIcons063_3: .incbin "assets/fieldIcons063_3.pic"
bossIcons063_0: .incbin "assets/bossIcons063_0.pic"
bossIcons063_1: .incbin "assets/bossIcons063_1.pic"
bossIcons063_2: .incbin "assets/bossIcons063_2.pic"
bossIcons063_3: .incbin "assets/bossIcons063_3.pic"
.ends

.section "v097_scene42" superfree priority 110
scene42: .incbin "assets/scene42.pic"
scene42_end:
.ends
.section "v097_map42" superfree
map42: .incbin "assets/scene42.map"
pal42: .incbin "assets/scene42.pal"
.ends

.section "v097_scene43" superfree priority 110
scene43: .incbin "assets/scene43.pic"
scene43_end:
.ends
.section "v097_map43" superfree
map43: .incbin "assets/scene43.map"
pal43: .incbin "assets/scene43.pal"
.ends

.section "v097_effect_data" superfree
bossTargets097: .incbin "assets/bossTargets097.bin"
smokePal097: .incbin "assets/smoke097.pal"
.ends

.section "entry098_1" superfree
entry098_1: .incbin "assets/entry100_1.rle"
.ends

.section "entryMask098_1" superfree
entryMask098_1: .incbin "assets/entry098_1.bin"
.ends

.section "entryBounds098_1" superfree
entryBounds098_1: .incbin "assets/entryBounds098_1.bin"
.ends

.section "entry098_3" superfree
entry098_3: .incbin "assets/entry100_3.rle"
.ends

.section "entryMask098_3" superfree
entryMask098_3: .incbin "assets/entry098_3.bin"
.ends

.section "entryBounds098_3" superfree
entryBounds098_3: .incbin "assets/entryBounds098_3.bin"
.ends

.section "entry098_14" superfree
entry098_14: .incbin "assets/entry100_14.rle"
.ends

.section "entryMask098_14" superfree
entryMask098_14: .incbin "assets/entry098_14.bin"
.ends

.section "entryBounds098_14" superfree
entryBounds098_14: .incbin "assets/entryBounds098_14.bin"
.ends

.section "entry098_16" superfree
entry098_16: .incbin "assets/entry100_16.rle"
.ends

.section "entryMask098_16" superfree
entryMask098_16: .incbin "assets/entry098_16.bin"
.ends

.section "entryBounds098_16" superfree
entryBounds098_16: .incbin "assets/entryBounds098_16.bin"
.ends

.section "roadRewards098laser" superfree
roadRewards3: .incbin "assets/roadRewards3.pic"
.ends

 ; v0.9.82 executes and addresses ROM through $80..$ff mirrors.
; $fe/$ff are readable ROM; retain guards only for legacy SlowROM builds.
.ifndef FASTROM
; LoROM banks7e/7f are CPU WRAM mirrors; never place code/data there.

.bank 126 slot 0
.org 0
.section "reserved_cpu_wram_126" force
.dsb 32768,0
.ends

.bank 127 slot 0
.org 0
.section "reserved_cpu_wram_127" force
.dsb 32768,0
.ends
.endif
.section "scene44gfx082" superfree priority 110
scene44: .incbin "assets/scene44.pic"
scene44_end:
.ends
.section "scene44map082" superfree
map44: .incbin "assets/scene44.map"
pal44: .incbin "assets/scene44.pal"
bossBeam082: .incbin "assets/bossBeam082.pic"
.ends

.section "water_frames087" superfree
waterFrames087: .incbin "assets/water087.pic"
.ends

.include "src/data100.inc"

.include "src/data102.inc"
.bank 128 slot 0
.org 0
.section "extended_boot_mirror102" force
.dsb 32768,0
.ends

.include "src/arenaData102.inc"

.include "src/data103.inc"

.section "offset_zero103" superfree
 offsetZero103: .dsb 2048,0
.ends

.section "badge_rings106" superfree
badgeRings106: .incbin "assets/badgeRings106.pic"
.ends
.section "score_glyph107" superfree
popupGlyphs107: .incbin "assets/popupGlyphs107.pic"
.ends
.section "boss_flame107" superfree
flameFrames107: .incbin "assets/flameFrames107.pic"
.ends

.section "badge_mini107" superfree
badgeMini107: .incbin "assets/badgeMini107.pic"
.ends

.section "badge_full108" superfree
badgeFull108: .incbin "assets/badgeFull108.pic"
.ends
