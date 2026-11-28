/* Exercise the generated production player with mocked Amiga input APIs. */
#define main transport_tests
#include "transport.c"
#undef main
static const ULONG JP_TYPE_MASK=0xf0000000,JP_TYPE_GAMECTLR=0x10000000,JP_TYPE_JOYSTK=0x20000000;
#define JPF_BUTTON_RED (1ul<<0)
#define JPF_BUTTON_BLUE (1ul<<1)
#define JPF_BUTTON_GREEN (1ul<<2)
#define JPF_BUTTON_YELLOW (1ul<<3)
#define JPF_BUTTON_FORWARD (1ul<<4)
#define JPF_BUTTON_REVERSE (1ul<<5)
#define JPF_BUTTON_PLAY (1ul<<6)
#define JPF_JOY_UP (1ul<<7)
#define JPF_JOY_DOWN (1ul<<8)
#define JPF_JOY_LEFT (1ul<<9)
#define JPF_JOY_RIGHT (1ul<<10)
#include "input_config.h"
static struct ps_controls fc_controls;
static unsigned fc_fire,buttons,reads[2];
static ULONG states[2];
static ULONG ReadJoyPort(unsigned port){assert(port<2);reads[port]++;return states[port];}
static ULONG us(void){return 1;}
#include "joystick.h"
int main(void){
 const ULONG flags[]={JPF_BUTTON_RED,JPF_BUTTON_BLUE,JPF_BUTTON_GREEN,JPF_BUTTON_YELLOW,JPF_BUTTON_FORWARD,JPF_BUTTON_REVERSE,JPF_BUTTON_PLAY};
 /* Same lowlevel input path for USB mapping and physical CD32. */
 ps_controls_default(&fc_controls);
 LowLevelBase=&library;
 for(unsigned mode=3;mode<=4;mode++){
  assert(pad_open(mode));
  for(unsigned i=0;i<7;i++){
   states[1]=JP_TYPE_GAMECTLR|flags[i];
   assert(fc_read_buttons()==(1u<<fc_controls.joy[0][i]));
  }
  const ULONG dirs[]={JPF_JOY_UP,JPF_JOY_DOWN,JPF_JOY_LEFT,JPF_JOY_RIGHT};
  for(unsigned i=0;i<4;i++){states[1]=JP_TYPE_GAMECTLR|dirs[i];assert(fc_read_buttons()==(16u<<i));}
  states[1]=JP_TYPE_JOYSTK|JPF_BUTTON_RED;assert(fc_read_buttons()==1);
  states[1]=JP_TYPE_JOYSTK|JPF_BUTTON_PLAY;assert(fc_read_buttons()==0);
  states[1]=0;buttons=8;assert(fc_read_buttons()==8);buttons=0;
  states[1]=0x30000000|JPF_BUTTON_RED;assert(fc_read_buttons()==0);
  assert(reads[0]==0); /* Never read the mouse port by default. */
  assert(!PsdBase&&!pad_binding&&!pad_pot&&claims==0);
 }
 fc_controls.joy[0][0]=8;states[1]=JP_TYPE_GAMECTLR|JPF_BUTTON_RED;
 assert(fc_read_buttons()==256); /* Custom SNES A mapping. */
 /* Both players must retain independent mappings and simultaneous chords. */
 ps_controls_default(&fc_controls);fc_controls.second=2;
 fc_controls.joy[1][0]=8;fc_controls.joy[1][1]=9;
 for(unsigned a=0;a<128;a++)for(unsigned b=0;b<128;b++){
  states[1]=states[0]=JP_TYPE_GAMECTLR;unsigned expected1=0,expected2=0;
  for(unsigned bit=0;bit<7;bit++){
   if(a&(1u<<bit)){states[1]|=flags[bit];expected1|=1u<<fc_controls.joy[0][bit];}
   if(b&(1u<<bit)){states[0]|=flags[bit];expected2|=1u<<fc_controls.joy[1][bit];}
  }
  assert(fc_read_buttons()==expected1);assert(fc_joy_second==expected2);
 }
 const ULONG dirs2[]={JPF_JOY_UP,JPF_JOY_DOWN,JPF_JOY_LEFT,JPF_JOY_RIGHT};
 for(unsigned a=0;a<16;a++)for(unsigned b=0;b<16;b++){
  states[1]=states[0]=JP_TYPE_GAMECTLR;
  for(unsigned bit=0;bit<4;bit++){if(a&(1u<<bit))states[1]|=dirs2[bit];if(b&(1u<<bit))states[0]|=dirs2[bit];}
  assert(fc_read_buttons()==(a<<4));assert(fc_joy_second==(b<<4));
 }
 unsigned mouse_reads=reads[0];fc_controls.second=0;states[1]=0;
 assert(fc_read_buttons()==0&&fc_joy_second==0&&reads[0]==mouse_reads);
 fc_controls.second=2;LowLevelBase=NULL;
 assert(fc_read_buttons()==0&&fc_joy_second==0);pad_close();
 puts("PASS two-player input: 16384 independent button pairs, 256 direction pairs, custom P2 mapping, disable/release and no-library fallback");
 puts("PASS player: USB/CD32 and native CD32 mappings, directions, two-button pads, keyboard, no mouse-port reads or USB claims");
}
