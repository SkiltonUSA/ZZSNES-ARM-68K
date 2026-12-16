/* Regression and comparative host timing for launcher work. */
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <strings.h>
#include "ui_model.h"
#define PREVIEW_W 128
#define PREVIEW_H 112
#include "preview_runs.h"
static int fail;
static void *order_alloc(size_t n){ return fail ? NULL : malloc(n); }
#define malloc order_alloc
#include "library_search.h"
#undef malloc

static int original[20000], filtered[20000];
static struct library_order order;
static void compare(struct ui_model *m,const char *q,int edit){
 unsigned n=ui_visible(m,0,q,original);
 assert(n==library_filter(&order,m,q,filtered,edit));
 assert(!memcmp(original,filtered,n*sizeof(int)));
}
static void previews(unsigned width,unsigned height){
 unsigned char source[PREVIEW_H][PREVIEW_W*2], row[PREVIEW_W];
 for(unsigned i=0;i<PREVIEW_H;i++)for(unsigned j=0;j<PREVIEW_W;j++){
  unsigned v=(i/7)*113+(j/8)*197;
  source[i][2*j]=v>>8;source[i][2*j+1]=v;
 }
 unsigned runs=0;
 for(unsigned y=0;y<height;y++){
  unsigned char *line=source[y*PREVIEW_H/height];
  preview_row(line,width,row);
  for(unsigned x=0,end;x<width;x=end){
   end=preview_end(row,x,width);
   assert(end>x&&end<=width);runs++;
   for(unsigned k=x;k<end;k++){
    unsigned offset=k*PREVIEW_W/width*2;
    unsigned p=(line[offset]<<8)|line[offset+1];
    assert(row[x]==(((p>>14)&3)*16+((p>>9)&3)*4+((p>>3)&3)));
   }
  }
 }
 assert(runs < width*height);
 printf("PASS preview %ux%u: %u draws vs %u for test pattern\n",width,height,runs,width*height);
}
static void all_colours(void){
 unsigned char source[PREVIEW_W*2], row[PREVIEW_W];
 for(unsigned base=0;base<65536;base+=PREVIEW_W){
  for(unsigned x=0;x<PREVIEW_W;x++){
   source[x*2]=(base+x)>>8;
   source[x*2+1]=(unsigned char)(base+x);
  }
  preview_row(source,PREVIEW_W,row);
  for(unsigned x=0;x<PREVIEW_W;x++){
   unsigned p=base+x;
   assert(row[x]==(((p>>14)&3)*16+((p>>9)&3)*4+((p>>3)&3)));
  }
 }
 memset(row,7,sizeof row);
 assert(preview_end(row,0,PREVIEW_W)==PREVIEW_W);
 for(unsigned x=0;x<PREVIEW_W;x++)row[x]=x&1;
 for(unsigned x=0;x<PREVIEW_W;x++)assert(preview_end(row,x,PREVIEW_W)==x+1);
 puts("PASS all RGB565 colours, solid rows and alternating pixels");
}
int main(void){
 all_colours();
 struct ui_model m={0};ui_defaults(&m);char path[UI_PATH];
 compare(&m,"",1);
 for(int i=0;i<20000;i++){
  snprintf(path,sizeof path,"USB:Collection_%d/Game_%05d.zip",i%5,19999-i);
  assert(ui_add(&m,path)==i);
 }
 strcpy(m.entry[7].title,"Shared name");strcpy(m.entry[11].title,"Shared Name");
 compare(&m,"",1);
 const char *queries[]={"G","Ga","Gam","Game","Game 1","Game 19","Game 190","Game 19","shared","COLLECTION_3","missing",""};
 for(unsigned i=0;i<12;i++)compare(&m,queries[i],0);
 strcpy(m.entry[7].title,"000");compare(&m,"",1);
 ui_remove(&m,23);assert(ui_add(&m,"RAM:Another_game.zip")==19999);
 compare(&m,"",1);compare(&m,"Another",0);
 fail=1;compare(&m,"game",1);assert(!order.rows);fail=0;compare(&m,"game",0);
 unsigned checksum[2]={0};
 for(int cached=0;cached<2;cached++){
  clock_t start=clock();
  for(unsigned j=0;j<5;j++)for(unsigned i=0;i<12;i++){
   unsigned n=cached?library_filter(&order,&m,queries[i],filtered,0):ui_visible(&m,0,queries[i],filtered);
   checksum[cached]+=n;
  }
  printf("%s 60 searches: %.3f ms (%u matches)\n",cached?"Cached":"Original",1000.0*(clock()-start)/CLOCKS_PER_SEC,checksum[cached]);
 }
 assert(checksum[0]==checksum[1]);free(order.rows);ui_dispose(&m);
 previews(96,84);previews(112,98);
 puts("PASS identical order, title/path matches, rename, replace and allocation fallback");
}
