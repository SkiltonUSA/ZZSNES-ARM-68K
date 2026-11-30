#include "install_splash.h"
static struct Window *loading_window;
static int child_running;
static unsigned startup_ticks,child_poll_ticks;
static struct Window *splash_create(int loading){
 static const char *const keys[]={"Alt + Return   Fullscreen / window","F10 or Esc     Return to library","P              Pause","F5 / F8        Save / load state","F7             Scanlines","F9             Screenshot"};
 static const char *const start[]={"Cortex-A9 emulation","Native Amiga interface"};
 return zz_panel_open(loading?"LOADING":LIB_TITLE,LIB_VERSION " / AmigaOS / ZZ9000",loading?"Starting game...":"Starting launcher...",loading?keys:start,loading?6:2,console_font,splash_body,splash_colours,SPLASH_DEPTH,!loading);
}
static void splash_close(void){zz_panel_close();loading_window=NULL;}
