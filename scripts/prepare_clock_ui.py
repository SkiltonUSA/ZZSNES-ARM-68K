"""Insert the board-wide clock page without changing existing page numbers."""
from pathlib import Path
import shutil

def prepare(lib, once):
    root = Path(__file__).resolve().parents[1]
    shutil.copytree(root/'amiga/common/zzclock', lib/'zzclock', dirs_exist_ok=True)
    p = lib/'library_mui.h'
    s = once(p.read_text(),'#define LIB_PAGE_COUNT 7','#define LIB_PAGE_COUNT 8')
    s = once(s,'#include "library_search.h"','#include "zzclock/mui.h"\n#include "library_search.h"')
    s = once(s,'"ROM Manager","About",NULL','"ROM Manager","About","Settings",NULL')
    s = once(s,' notify(about_button,',' zzclock_wire(app);\n notify(about_button,')
    s = once(s,'  activity_action(id);','  {const char *msg=zzclock_event(id,child_running||manager_mode||scan_active);if(msg){message(msg);id=0;}}\n  activity_action(id);')
    pos = s.index('  End,\n    Child,HGroup,MUIA_VertWeight,0,Child,TextObject,MUIA_Text_SetMin,FALSE,MUIA_Text_Contents,(ULONG)"F5 Save')
    p.write_text(s[:pos]+'   Child,VGroup,Child,zzclock_panel(),Child,VSpace(0),End,\n'+s[pos:])
