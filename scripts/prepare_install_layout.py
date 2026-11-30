"""Apply the installation path overlay after the current console UI overlays."""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[1]
def prepare(stage):
 stage=Path(stage)
 # Only native launcher sources are staged here. The accepted player/ARM stays intact.
 cfg=['Audio.cfg','InputRoute.cfg','Controller.cfg','Controller.tmp','Controller.bak','Controls.cfg','Controls.tmp','Library.cfg','Library.tmp','Library.bak','Library.pre-browser','Session.cfg']
 for f in stage.rglob('*.h'):
  s=f.read_text()
  for n in cfg:s=s.replace('PROGDIR:'+n,'PROGDIR:Support/Config/'+n)
  s=s.replace('PROGDIR:Cache','PROGDIR:Support/Cache')
  s=s.replace('PROGDIR:Profiles','PROGDIR:Support/Config/Profiles').replace('PROGDIR:States','PROGDIR:Support/States')
  for n in ['Player.ready','Player.exit']:s=s.replace('PROGDIR:'+n,'PROGDIR:Support/Runtime/'+n)
  s=s.replace('PROGDIR:Run-player','PROGDIR:Support/Cache/Run-player').replace('PROGDIR:Last-session.log','PROGDIR:Support/Logs/Last-session.log')
  s=s.replace('"ZZClock",sizeof tool','"Support/Runtime/ZZClock",sizeof tool')
  if f.name=='library_manager.h':
   s=s.replace('snprintf(source,sizeof(source),"PROGDIR:%s",manager_dirs[manager_phase]);','snprintf(source,sizeof(source),"PROGDIR:%s%s",manager_phase==0?"Support/":manager_phase==2?"Support/Config/":"",manager_dirs[manager_phase]);')
   s=s.replace('strcpy(source,"PROGDIR:");if(!AddPart(source,relative', 'strcpy(source,manager_phase==0?"PROGDIR:Support":manager_phase==2?"PROGDIR:Support/Config":"PROGDIR:");if(!AddPart(source,relative')
  if f.name=='library_launch.h':
   start=s.index('static Object*loading_window;');end=s.index('static void launch_poll',start)
   s=s[:start]+(ROOT/'distribution/layout/console_splash.h').read_text()+s[end:]
   s=s.replace('static void launch_poll(void){','static void launch_poll(void){if(zz_panel_poll()&&startup_ticks)startup_ticks=1;')
   s=s.replace('AddPart(script,"Run-player",','AddPart(script,"Support/Cache/Run-player",').replace('AddPart(exitfile,"Player.exit",','AddPart(exitfile,"Support/Runtime/Player.exit",')
  if f.name=='library_mui.h':
   s=s.replace('startup_ticks=20','startup_ticks=40')
   s=s.replace('#include "library_brand.h"','').replace('#include "library_launch.h"','#include "library_brand.h"\n#include "library_launch.h"')
   s=s.replace('AddPart(path,LIB_PLAYER,','AddPart(path,"Support/Runtime/" LIB_PLAYER,').replace('rom_fx?"ZZSnes-FX":LIB_PLAYER','rom_fx?"Support/Runtime/ZZSnes-FX":"Support/Runtime/" LIB_PLAYER')
   s=s.replace('AddPart(session,"Session.cfg",','AddPart(session,"Support/Config/Session.cfg",')
   pos=s.index('static int session_write(');end=s.index('#include "library_launch.h"',pos)
   section=s[pos:end];section=re.sub(r'ui_hex\(f,([^;)]+)\)',r'ui_hex(f,zz_absolute(\1))',section)
   s=s[:pos]+'#include "install_paths.h"\n'+section+s[end:]
   s=s.replace('if(!launch_child(command))','if(!zz_stage_settings()){message("Cannot prepare player settings.");return;}\n if(!launch_child(command))')
  f.write_text(s)
 (stage/'install_paths.h').write_text((ROOT/'distribution/layout/console_paths.h').read_text())

 (stage/'install_splash.h').write_text((ROOT/'distribution/layout/native_splash.h').read_text())
