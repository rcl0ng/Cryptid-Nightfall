/* Flat branches avoid the compiler's nested mixed-boolean short-circuit bug. */
void ammoHud101(u16 p){u16 n=ammo[p];if(weapon[p])n=rounds[p];if(weapon[p]==2){if(burstLeft[p]){if(hudAmmo082[p]!=65535)return;}}if(hudAmmo082[p]==n)return;hudAmmo082[p]=n;hudAmmoDraw088(p,n);}
void worldRect101(s16 x,s16 y,u16 w,u16 h){u16 n=worldCount101;if(n>=19)return;if(x>=256||x+(s16)w<=0)return;if(y>=200||y+(s16)h<48)return;worldX101[n]=x;worldY101[n]=y;worldR101[n]=x+w;worldB101[n]=y+h;worldCount101++;}
u16 actorDepthReference105(u16 i){return worldDepth101(foes[i].x,foes[i].y,64,64,floorDepth103(i));}
void bossDepth101(void){u8 *b;if(!worldCount101)return;if(frameShown==NO_FRAME)return;if(stage==5&&state==BOSSDEATH)return;b=poseBounds098(frameShown>>6,frameShown&63);applyBossDepth101(by-40+b[3]);}
u16 poolFree101(s16 x,s16 y){u16 j;s16 xx,yy;for(j=0;j<8;j++){if(crate[j]>=2)continue;xx=supplyWX[j];yy=supplyWY[j];if(x>xx-32&&x<xx+64&&y>yy-12&&y<yy+44)return 0;}for(j=0;j<8;j++){xx=coverWX[j];yy=coverY[j];if(x>xx-48&&x<xx+48&&y>yy-36&&y<yy+20)return 0;}return 1;}
void drawPools101(void){u16 i;if(stage!=2)return;if(section)return;if(boss)return;for(i=0;i<3;i++){if(poolAge101[i]>=180)continue;poolAge101[i]+=logicStep;if(poolWX101[i]-(s16)camera<16)continue;if(poolWX101[i]-(s16)camera>240)continue;waterWave063(i);}}
