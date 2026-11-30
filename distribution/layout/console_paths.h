/* GPL-3.0-or-later. Explicit paths keep retained player binaries compatible. */
#include <strings.h>
static const char *zz_absolute(const char *input){
 static char resolved[UI_PATH];
 if(strncasecmp(input,"PROGDIR:",8))return input;
 snprintf(resolved,sizeof resolved,"%s",appdir);
 if(!AddPart(resolved,(STRPTR)(input+8),sizeof resolved))return "";
 return resolved;
}
/* Audio/controller preferences remain authoritative in Config. The old player
 * reads its local copies; replace them at each launch, never read them back. */
static int zz_stage_settings(void){
 static const char*files[]={"Audio.cfg","Controller.cfg","Controls.cfg","InputRoute.cfg"};
 for(unsigned i=0;i<sizeof files/sizeof *files;i++){
  char source[UI_PATH],dest[UI_PATH],temp[UI_PATH],bytes[512];size_t n;int ok=1;FILE*in,*out;
  snprintf(source,sizeof source,"PROGDIR:Support/Config/%s",files[i]);
  snprintf(dest,sizeof dest,"PROGDIR:Support/Runtime/%s",files[i]);
  snprintf(temp,sizeof temp,"PROGDIR:Support/Runtime/%s.tmp",files[i]);
  BPTR lock=Lock(source,ACCESS_READ);if(!lock){DeleteFile(dest);continue;}UnLock(lock);
  in=fopen(source,"rb");if(!in)return 0;out=fopen(temp,"wb");if(!out){fclose(in);return 0;}
  while((n=fread(bytes,1,sizeof bytes,in))>0)if(fwrite(bytes,1,n,out)!=n){ok=0;break;}
  if(ferror(in))ok=0;fclose(in);if(fclose(out))ok=0;
  if(!ok){DeleteFile(temp);return 0;}
  DeleteFile(dest);if(!Rename(temp,dest))return 0;
 }
 return 1;
}
