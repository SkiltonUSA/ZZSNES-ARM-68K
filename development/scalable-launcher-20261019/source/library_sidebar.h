/* GPL-3.0-or-later. Page numbers also drive controller and save-state logic.
 * Keep display order independent. About is reached through the info icon. */
static const unsigned sidebar_pages[] = {0, 5, 1, 4, 2, 3, 7};
#define SIDEBAR_COUNT (sizeof sidebar_pages/sizeof sidebar_pages[0])
static void select_page(unsigned page){
 if(page>=LIB_PAGE_COUNT)return;
 unsigned row=0;
 while(row<SIDEBAR_COUNT && sidebar_pages[row]!=page)++row;
 ULONG active=row<SIDEBAR_COUNT?row:(ULONG)MUIV_List_Active_Off;
 if(value(navigation,MUIA_List_Active)!=active)
  set(navigation,MUIA_List_Active,active);
 if(value(pages,MUIA_Group_ActivePage)==page)return;
 set(pages,MUIA_Group_ActivePage,page);
 set(heading,MUIA_Text_Contents,(ULONG)tabs[page]);
 message(tabs[page]);
}
