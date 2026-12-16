"""Prepare the native ZZUAE-style console sidebar on the staged launcher."""
from pathlib import Path

def once(s, before, after):
    if s.count(before) != 1:
        raise ValueError('Unexpected launcher source: ' + before[:100])
    return s.replace(before, after, 1)

def prepare(lib):
    from about_art import build
    from prepare_clock_ui import prepare as clock_ui
    build(lib)
    p = lib/'library_mui.h'
    s = p.read_text()
    s = once(s, 'static char save_heading', '''#include "library_search.h"
static struct library_order game_order;
static Object *about_button,*game_context;
static char save_heading''')
    s = once(s, '#define LIB_WINDOW_TITLE ""', '#define LIB_WINDOW_TITLE LIB_TITLE " Library " LIB_VERSION')
    begin = s.index(' WindowContents,VGroup,UI_PAGE,')
    end = s.index('    Child,pages=VGroup,MUIA_Group_PageMode,TRUE,', begin)
    s = s[:begin] + r''' WindowContents,VGroup,UI_PAGE,MUIA_Font,ui_font(),MUIA_Background,(ULONG)UI_LIGHT_BACKGROUND,
  Child,HGroup,MUIA_Group_Spacing,4,
   Child,VGroup,MUIA_FixWidth,ui_compact?108:136,
    Child,TextObject,MUIA_Font,ui_title_font(),MUIA_Text_PreParse,(ULONG)"\33c\33b",MUIA_Text_Contents,(ULONG)LIB_TITLE,End,
    Child,ListviewObject,MUIA_CycleChain,1,MUIA_Listview_ScrollerPos,MUIV_Listview_ScrollerPos_None,
     MUIA_Listview_List,navigation=ListObject,MUIA_Font,ui_font(),InputListFrame,
     MUIA_List_AutoVisible,TRUE,MUIA_List_MinLineHeight,ui_compact?21:27,End,End,
    Child,HGroup,Child,HSpace(0),Child,save=manager_settings_save=ui_button("Save settings"),Child,HSpace(0),End,
   End,
   Child,VGroup,MUIA_Group_Spacing,4,
    Child,HGroup,MUIA_VertWeight,0,
     Child,heading=TextObject,MUIA_Font,ui_title_font(),MUIA_Text_PreParse,(ULONG)"\33b",MUIA_Text_Contents,(ULONG)"Games",End,
     Child,game_context=TextObject,MUIA_Text_SetMin,FALSE,MUIA_Text_PreParse,(ULONG)"\33r",End,
     Child,about_button=ui_about(),End,
''' + s[end:]
    s = once(s, '  End,\n   End,\n  End,\n  Child,ListviewObject,GroupFrameT("Activity"),',
        '''  End,
    Child,HGroup,MUIA_VertWeight,0,Child,TextObject,MUIA_Text_SetMin,FALSE,MUIA_Text_Contents,(ULONG)"F5 Save   F8 Load   F9 Capture",End,Child,exit=ui_button("Close"),Child,start=ui_launch_button(),End,
   End,
  End,
  Child,ListviewObject,''')
    s = once(s,'MUIA_FixHeight,ui_compact?52:70','MUIA_FixHeight,ui_compact?44:76')
    s = once(s, '  Child,HGroup,Child,start=ui_launch_button(),Child,save=manager_settings_save=ui_button("Save settings"),Child,exit=ui_button("Quit"),Child,HSpace(0),Child,textline(LIB_VERSION),',
        '  Child,HGroup,MUIA_VertWeight,0,Child,count_text=textline("Your game library"),Child,HSpace(0),Child,textline("Rev " LIB_VERSION),')
    s = once(s,'    Child,count_text=textline("Your game library"),\n','')
    s = once(s,'      Child,textline("F9: capture picture"),\n','')
    s = once(s,'Child,VGroup,GroupFrameT("Selected game"),MUIA_Weight,55,',
        'Child,VGroup,GroupFrameT("Selected game"),MUIA_FixWidth,ui_compact?241:332,')
    s = once(s,'Child,VGroup,GroupFrameT("Games"),MUIA_Weight,50,','Child,VGroup,GroupFrameT("Library"),MUIA_Weight,100,')
    s = once(s,'Child,art_button=ui_button("Artwork..."),Child,clear_art=ui_button("Clear artwork"),End,End,',
             'Child,HGroup,Child,art_button=ui_button("Artwork..."),Child,clear_art=ui_button("Clear"),Child,HSpace(0),End,End,End,')
    s = once(s,'MUIA_FixHeight,ui_compact?72:120','MUIA_VertWeight,100')
    s = once(s, '      Child,VSpace(0),\n     End,\n    End,', '     End,\n    End,')
    s = once(s,' set(title_edit,MUIA_String_Contents,(ULONG)title);',
             ' set(game_context,MUIA_Text_Contents,(ULONG)title);\n set(title_edit,MUIA_String_Contents,(ULONG)title);')
    s = once(s,'static int build(void)', '#include "library_sidebar.h"\nstatic int build(void)')
    s = once(s,'for(unsigned i=0;tabs[i];i++)DoMethod(navigation,MUIM_List_InsertSingle,(ULONG)tabs[i],MUIV_List_Insert_Bottom);',
        '''for(unsigned i=0;i<SIDEBAR_COUNT;i++)DoMethod(navigation,MUIM_List_InsertSingle,(ULONG)tabs[sidebar_pages[i]],MUIV_List_Insert_Bottom);
 notify(about_button,MUIA_Pressed,FALSE,700);''')
    s = once(s,'case ID_NAV:{ULONG n=value(navigation,MUIA_List_Active);if(n<7){set(pages,MUIA_Group_ActivePage,n);set(heading,MUIA_Text_Contents,(ULONG)tabs[n]);message(tabs[n]);}}break;',
        '''case ID_NAV:{ULONG n=value(navigation,MUIA_List_Active);if(n<SIDEBAR_COUNT)select_page(sidebar_pages[n]);}break;
   case 700:select_page(6);break;''')
    s = once(s,'case ID_SAVES:set(navigation,MUIA_List_Active,3);break;', 'case ID_SAVES:select_page(3);break;')
    s = once(s,'static void refresh(void){unsigned i;', 'static void refresh_list(int edited){unsigned i;')
    s = once(s,'visible_count=ui_visible(&model,0,q,visible);','visible_count=library_filter(&game_order,&model,q,visible,edited);')
    s = once(s,'static void search_poll(void){','static void refresh(void){refresh_list(1);}\nstatic void search_poll(void){')
    s = once(s,'if(search_ticks&&!--search_ticks)refresh();','if(search_ticks&&!--search_ticks)refresh_list(0);')
    s = once(s,'case ID_SEARCH:refresh();','case ID_SEARCH:refresh_list(0);')
    s = once(s,'free(visible);ui_dispose(&model);','free(game_order.rows);free(visible);ui_dispose(&model);')
    s = s.replace('ui_compact?0x534e5531:0x534e5530','ui_compact?0x534e5537:0x534e5536').replace('ui_compact?0x4e455531:0x4e455530','ui_compact?0x4e455537:0x4e455536')
    s = s.replace('return CycleObject,MUIA_Font,ui_font(),','return CycleObject,MUIA_FixWidth,ui_compact?170:210,MUIA_HorizWeight,0,MUIA_CycleChain,TRUE,MUIA_Font,ui_font(),')
    s = once(s,'LIB_VERSION " - Battery saves and game profiles",','LIB_VERSION " - Sidebar, faster searches and preview drawing",')
    s = once(s,'ui_wrap_text(wrapped,58)','ui_wrap_text(wrapped,50)')
    a = s.index('    Child,textline("Fullscreen: Xanxi FPGA.')
    b = s.index('    Child,textline("Top / bottom edge mask:',a)
    b = s.index('\n',b)
    s = s[:a] + """    Child,textline("F7 changes scanlines. Fullscreen uses FPGA and windows use Soft."),
    Child,ColGroup(2),GroupFrameT("Monitor and borders"),
     Child,TextObject,MUIA_Font,ui_font(),MUIA_FixWidth,ui_compact?105:180,MUIA_Text_Contents,(ULONG)"Monitor shape",End,Child,monitor=cycle(monitors),
     Child,textline("Border"),Child,theme=cycle(themes),
     Child,textline("Side mask"),Child,mask=cycle(masks),
     Child,textline("Top / bottom"),Child,vmask=cycle(masks),End,""" + s[b:]
    s = s.replace('Native keeps equal columns; Sharp/Smooth keep 4:3.', 'Native keeps equal columns. Sharp/Smooth keep 4:3.')
    s = s.replace('Child,textline("Audio output (all games)")', 'Child,textline("Device")')

    s = once(s, ' (19.10.2026)";', ' (16.12.2026)";')
    s = once(s, 'Child,textline("Active save slot:"),Child,slot=cycle(slots),Child,resume=ui_button("Resume chosen slot")',
             'Child,textline(ui_compact?"Slot":"Active save slot:"),Child,slot=cycle(slots),Child,resume=ui_button(ui_compact?"Resume":"Resume chosen slot")')
    s = once(s, 'save_title=textline("Save states: Select a game first")',
             'save_title=TextObject,MUIA_Font,ui_font(),MUIA_Text_SetMin,FALSE,MUIA_Text_Contents,(ULONG)"Save states: Select a game first",End')
    # Only the controller grid has two choices side by side.
    s = once(s, 'static Object *cycle(const char **items){return CycleObject,MUIA_FixWidth,ui_compact?170:210,',
             'static Object *cycle_width(const char **items,unsigned narrow){return CycleObject,MUIA_FixWidth,ui_compact?narrow:210,')
    s = once(s, 'MUIA_Cycle_Entries,(ULONG)items,End;}', 'MUIA_Cycle_Entries,(ULONG)items,End;}\nstatic Object *cycle(const char **items){return cycle_width(items,170);}')
    s = once(s, 'keymap[j][i]=cycle(ps_key_names)', 'keymap[j][i]=cycle_width(ps_key_names,134)')
    s = once(s, 'joymap[j][i]=cycle(ps_button_names)', 'joymap[j][i]=cycle_width(ps_button_names,134)')
    s = s.replace('textline("Port 2 / Player 1")', 'textline(ui_compact?"Port 2 / P1":"Port 2 / Player 1")').replace('textline("Port 1 / Player 2")', 'textline(ui_compact?"Port 1 / P2":"Port 1 / Player 2")')
    # Cartridge details must not force a horizontal scrollbar on small screens.
    s = once(s, 'MUIA_Font,ui_font(),MUIA_UserData,lines', 'MUIA_Font,ui_font(),MUIA_Text_SetMin,!ui_compact,MUIA_UserData,lines')
    for fmt, short in (("Header supported: %s, mapper %d", "%s  Mapper %d"), ("Header supported: %s %s", "%s  %s")):
        long_form = '"' + fmt + r'\nGameplay compatibility varies by title."'
        s = s.replace(long_form, 'ui_compact?"' + short + r'\nCompatibility varies by game.":' + long_form)
    p.write_text(s)
    p = lib/'library_manager.h'
    p.write_text(once(p.read_text(),'set(navigation,MUIA_Disabled,busy);','set(navigation,MUIA_Disabled,busy);set(about_button,MUIA_Disabled,busy);'))
    clock_ui(lib, once)
