#define STB_VORBIS_NO_PUSHDATA_API
#include "stb_vorbis.c"
/* Windows headers also declare speaker-position names with these labels. */
#undef PLAYBACK_LEFT
#undef PLAYBACK_RIGHT
#undef PLAYBACK_MONO
#undef L
#undef C
#undef R
typedef struct {short *pcm;unsigned frames;int channels;} NativeClip;
typedef struct {unsigned clip,pos,active;float gain,pan;} NativeVoice;
static NativeClip cn_music[14],cn_effects[24];static NativeVoice cn_voices[32];
static unsigned cn_music_pos,cn_audio_loaded;static int16_t cn_audio_buffer[800*2];
static const char *cn_tracks[14]={"forest","bridge","swamp","desert","conspiracy","chase","lab","boss","clear","gameover","finalboss","vesperoth","menu","clear-dark"};
static const char *cn_fx_names[24]={"pistol","hurt","reload","growl","shotgun","machinegun","rocket","pickup","empty","hurt-female","bat","spit","explosion","huge","deathroar","splash","shotgun","laser","ufo","growl","wolf","hiss","alien","impact"};
static void cn_clip_load(NativeClip *c,const char *name,int fx){char path[4352];int channels=0,rate=0;snprintf(path,sizeof(path),"%s/music/%s%s.ogg",native_asset_root,fx?"sfx-":"",name);int frames=stb_vorbis_decode_filename(path,&channels,&rate,&c->pcm);if(frames<=0||rate!=48000||channels<1||channels>2){free(c->pcm);memset(c,0,sizeof(*c));native_failed_assets++;if(native_log.log)native_log.log(RETRO_LOG_ERROR,"Missing/invalid Plus audio: %s\n",path);return;}c->frames=frames;c->channels=channels;}
static void cn_audio_init(void){if(cn_audio_loaded)return;for(int i=0;i<14;i++)cn_clip_load(cn_music+i,cn_tracks[i],0);for(int i=0;i<24;i++)cn_clip_load(cn_effects+i,cn_fx_names[i],1);cn_audio_loaded=1;cn_music_pos=0;}
static void cn_audio_free(void){for(int i=0;i<14;i++){free(cn_music[i].pcm);memset(cn_music+i,0,sizeof(cn_music[i]));}for(int i=0;i<24;i++){free(cn_effects[i].pcm);memset(cn_effects+i,0,sizeof(cn_effects[i]));}memset(cn_voices,0,sizeof(cn_voices));cn_audio_loaded=0;}
static void native_music_start(unsigned n){native_music=n<14?n:0;cn_music_pos=0;}
static void native_effect(unsigned n,unsigned p){
 if(n<24)native_effect_counter[n]++;if(!cn_audio_loaded||!sfxOn)return;unsigned clip=n;if(clip==4&&stage>=3)clip=17;if(clip==3)clip=stage==0?20:stage==2||stage==3?21:stage==4||stage==6?22:stage==5?18:3;if(clip>=24)clip=3;
 unsigned v=32;for(unsigned i=0;i<32;i++)if(!cn_voices[i].active){v=i;break;}if(v==32){unsigned age=0;v=0;for(unsigned i=0;i<32;i++)if(cn_voices[i].pos>age){age=cn_voices[i].pos;v=i;}}
 cn_voices[v]=(NativeVoice){clip,0,1,n==5?.55f:.75f,players==2?(p?0.30f:-0.30f):0};
}
static void native_audio(void){
 if(stage==6&&boss&&vesperForm&&(state==PLAY||(state==TRANSFORM&&morphDone)||(state==REVEAL&&resumeForm106))&&native_music!=11)native_music_start(11);
 NativeClip *music=native_music<14?cn_music+native_music:NULL;
 for(unsigned f=0;f<800;f++){
  float left=0,right=0;
  if(music&&music->frames){if(cn_music_pos>=music->frames){if(native_music!=9)cn_music_pos=0;}
   if(cn_music_pos<music->frames){unsigned pos=cn_music_pos*music->channels;if(musicOn){left=music->pcm[pos]*.42f;right=music->pcm[pos+(music->channels>1)]*.42f;}cn_music_pos++;}}
  for(unsigned i=0;i<32;i++)if(cn_voices[i].active){NativeVoice *v=cn_voices+i;NativeClip *c=cn_effects+v->clip;if(!c->frames||v->pos>=c->frames){v->active=0;continue;}unsigned pos=v->pos*c->channels;if(sfxOn){left+=c->pcm[pos]*v->gain*(1-v->pan);right+=c->pcm[pos+(c->channels>1)]*v->gain*(1+v->pan);}v->pos++;}
  /* Smooth limiting protects co-op bursts without hard-clipping the mix. */
  float l=left/32768.0f,r=right/32768.0f;l=l/(1+fabsf(l)*.35f);r=r/(1+fabsf(r)*.35f);cn_audio_buffer[f*2]=(int16_t)cn_clamp((int)(l*32767),-32768,32767);cn_audio_buffer[f*2+1]=(int16_t)cn_clamp((int)(r*32767),-32768,32767);
 }
 if(audio_batch_cb)audio_batch_cb(cn_audio_buffer,800);else if(audio_cb)for(unsigned f=0;f<800;f++)audio_cb(cn_audio_buffer[f*2],cn_audio_buffer[f*2+1]);
}
