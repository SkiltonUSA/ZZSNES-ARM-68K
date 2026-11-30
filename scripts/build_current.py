#!/usr/bin/env python3
"""Standalone beta rebuild. No deployment or hardware access.
Default rebuilds 68k/MUI around the verified ARM image; --arm recompiles it.
"""
import argparse,hashlib,importlib.util,json,os,re,shutil,subprocess
from pathlib import Path
from prepare_ppu_experiment import MODES as PPU_MODES
ROOT=Path(__file__).resolve().parents[1]
COMMANDS=[]
def run(a):
 command=list(map(str,a));subprocess.run(command,cwd=ROOT,check=True);COMMANDS.append(command)
def main():
 p=argparse.ArgumentParser()
 p.add_argument("--output-dir",type=Path,help="Fresh isolated output directory inside this repository")
 p.add_argument("--clipped-flip-test",action="store_true",help="Isolated portable flipped-tile clipping correction; requires --release-ax")
 p.add_argument("--gsu-fetch-loop-test",action="store_true",help="Isolated ordinary GSU pipeline specialization; requires --release-ax and --output-dir")
 p.add_argument("--gsu-fetch-test",action="store_true",help="Isolated derived GSU program-fetch mask; requires --release-ax and --output-dir")
 p.add_argument("--gsu-counter-test",action="store_true",help="Isolated legacy GSU budget experiment; requires --release-ax")
 p.add_argument("--core-profile",action="store_true",help="Isolated GSU/PPU/mixer hardware profiling build")
 p.add_argument('--timed-superfx-experiment',action='store_true',help='Isolated Legacy/Timed Super FX candidate; requires --release-ax');p.add_argument('--ppu-test',choices=PPU_MODES,help='Isolated raster experiment; requires --release-ax');p.add_argument('--release-ax',action='store_true',help='Build the current beta with configured AHI output and matching launcher');p.add_argument('--ax-audio-test',action='store_true',help='Isolated per-app ZZ9000AX AHI backend; unit 0 fallback');p.add_argument('--host-service-test',choices=('profile','batch4'),help='Isolated 68k cost profiling or four-frame AHI batch test');p.add_argument('--presentation-test',choices=('serial','overlap'),help='Isolated every-frame presentation test; periodic readbacks and automatic capture disabled');p.add_argument('--ack-poll-us',type=int,choices=(0,250),default=0,help='Experimental bounded fullscreen ACK register polling');p.add_argument('--audio-early',action='store_true',help='Experimental batch-ready AHI handoff before presentation');p.add_argument('--jit-registers',action='store_true',help='Experimental register-only A9 translation; 32 MiB executable cache');p.add_argument('--expanded',action='store_true');p.add_argument('--arm',action='store_true');p.add_argument('--optimisation',action='store_true');p.add_argument('--core-o2',action='store_true');p.add_argument('--superfx',dest='fx3',action='store_true');p.add_argument('--thin-scanlines',action='store_true');p.add_argument('--experimental-chips',action='store_true');p.add_argument('--compatibility',action='store_true');p.add_argument('--reuse-arm-from',type=Path,help='Historical option, rejected for releases requiring rebuilt ARM audio mapping');a=p.parse_args()
 if a.clipped_flip_test and (not a.release_ax or a.ppu_test or a.core_profile or a.gsu_counter_test or a.timed_superfx_experiment):p.error("--clipped-flip-test requires --release-ax without other core experiments")
 if a.core_profile and (not a.release_ax or a.ppu_test or a.timed_superfx_experiment):p.error("--core-profile requires --release-ax without other core experiments")
 if a.gsu_counter_test and (not a.release_ax or a.core_profile or a.timed_superfx_experiment):p.error("--gsu-counter-test requires --release-ax without timing/profile experiments")
 if a.gsu_fetch_loop_test and a.gsu_fetch_test:p.error("Choose one GSU fetch experiment")
 if (a.gsu_fetch_test or a.gsu_fetch_loop_test) and (not a.release_ax or not a.output_dir or a.gsu_counter_test or a.timed_superfx_experiment or a.core_profile):p.error("GSU fetch experiments require --release-ax and --output-dir without other GSU experiments")
 if a.reuse_arm_from:p.error('Current release requires rebuilt ARM audio mapping; historical ARM reuse is not supported')
 if a.timed_superfx_experiment and (not a.release_ax or a.ppu_test):p.error('--timed-superfx-experiment requires --release-ax without --ppu-test')
 if a.ppu_test and not a.release_ax:p.error('--ppu-test requires --release-ax')
 if a.ppu_test=='offset' and not a.output_dir:p.error('--ppu-test offset requires --output-dir')
 if a.release_ax:
  if a.ax_audio_test or a.presentation_test or a.host_service_test or a.audio_early or a.ack_poll_us:p.error('release build cannot include diagnostic options')
  a.arm=a.optimisation=a.jit_registers=True
  a.expanded=True
 if a.expanded:a.arm=a.optimisation=a.core_o2=a.fx3=True
 if a.optimisation:a.thin_scanlines=True
 if (a.experimental_chips or a.compatibility or a.fx3) and not a.arm:p.error('compatibility experiments require --arm')
 compatibility=a.experimental_chips or a.compatibility or a.fx3
 if a.thin_scanlines and not a.arm:p.error('thin scanlines require --arm')
 m=json.loads((ROOT/'docs/current-build.json').read_text());snap=ROOT/m['snapshot_dir'];source=snap/'source';out=ROOT/('.context/fx3-build'if a.fx3 else'.context/compatibility-build'if compatibility else'.context/current-build');stage=out/'player';lib=out/'library'
 if a.thin_scanlines:
  out=ROOT/('.context/thin-fx3-build' if a.fx3 else '.context/thin-build');stage=out/'player';lib=out/'library'
 if a.core_o2 and not a.optimisation:p.error('--core-o2 requires --optimisation')
 if a.optimisation:
  if not a.arm:p.error('optimisation candidate requires --arm')
  out=ROOT/('.context/optimisation-fx-build' if a.fx3 else '.context/optimisation-build');stage=out/'player';lib=out/'library'
 if a.core_o2:out=ROOT/('.context/optimisation-o2-fx-build' if a.fx3 else '.context/optimisation-o2-build');stage=out/'player';lib=out/'library'
 if a.optimisation:m['version']='0.6.2-dev'
 if a.expanded:
  out=ROOT/'.context/expanded-build';stage=out/'player';lib=out/'library';m['version']='0.6.5-dev'
 if a.jit_registers:
  if not a.arm or not a.optimisation or not a.expanded:p.error('JIT requires current ARM optimisation expanded build')
  out=ROOT/'.context/jit-dispatch32-build';stage=out/'player';lib=out/'library';m['version']='0.7.2-dev'
 if a.audio_early:
  if not a.jit_registers:p.error('--audio-early requires the isolated register build')
  out=out.with_name(out.name+'-audio');stage=out/'player';lib=out/'library'
 if a.ack_poll_us:
  if not a.jit_registers:p.error('--ack-poll-us requires the isolated register build')
  out=out.with_name(out.name+'-ack250');stage=out/'player';lib=out/'library'
 if a.presentation_test:
  if not a.jit_registers or a.audio_early or a.ack_poll_us:p.error('--presentation-test requires the isolated register build with original audio and ACK polling')
  out=out.with_name(out.name+'-present-'+a.presentation_test);stage=out/'player';lib=out/'library'
 if a.ax_audio_test:
  if a.presentation_test!='serial' or a.host_service_test:p.error('--ax-audio-test requires --presentation-test serial without host service profiling/batch4')
  out=out.with_name(out.name+'-ax-audio');stage=out/'player';lib=out/'library'
 if a.host_service_test:
  if a.presentation_test!='serial':p.error('--host-service-test requires --presentation-test serial')
  out=out.with_name(out.name+'-service-'+a.host_service_test);stage=out/'player';lib=out/'library'
 if a.release_ax:
  m['version']=json.loads((ROOT/'development/ax-audio-20261029/release.json').read_text())['version']
  out=ROOT/'.context/ax-release-build';stage=out/'player';lib=out/'library'
 if a.ppu_test:
  out=ROOT/('.context/ppu-'+a.ppu_test+'-build');stage=out/'player';lib=out/'library'
 if a.timed_superfx_experiment:
  from prepare_timed_superfx import VERSION
  out=ROOT/'.context/timed-superfx-build';stage=out/'player';lib=out/'library';m['version']=VERSION
 if a.core_profile:
  out=ROOT/".context/core-profile-build";stage=out/"player";lib=out/"library"
 if a.gsu_counter_test:out=out.with_name(out.name+"-gsu-counter");stage=out/"player";lib=out/"library"
 if a.clipped_flip_test:out=ROOT/".context/clipped-flip-build";stage=out/"player";lib=out/"library";m["version"]+=" clipped tile test"
 if a.output_dir:
  out=a.output_dir.resolve() if a.output_dir.is_absolute() else (ROOT/a.output_dir).resolve()
  if not out.is_relative_to(ROOT) or out==ROOT or out.exists():p.error('--output-dir must be a new directory inside the repository')
  stage=out/'player';lib=out/'library'
 # A failed rebuild must not leave a previous success manifest behind.
 (out/'build.json').unlink(missing_ok=True)
 for stale in out.rglob('next-build.json'):stale.unlink()
 shutil.copytree(snap/'build-inputs/player',stage,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'));library_snap=ROOT/m['library_snapshot_dir']
 shutil.copytree(library_snap/'build-inputs',lib,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
 for header in (library_snap/'source').glob('*.h'):shutil.copy2(header,lib/header.name)
 shutil.copytree(library_snap/'source/zip',lib/'zip',dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
 shutil.copytree(ROOT/m['host_snapshot_dir'],stage,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
 shutil.copytree(ROOT/m['player_overlay_dir'],stage,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
 if a.thin_scanlines:
  thin=ROOT/'development/thin-scanlines-20261016'
  shutil.copytree(thin/'host',stage,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
  shutil.copytree(thin/'player',stage,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
  shutil.copytree(thin/'source',lib,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
 if a.optimisation:
  overlay=ROOT/'development/optimisation-20261018'
  shutil.copytree(overlay/'player',stage,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
  if (overlay/'source').exists():shutil.copytree(overlay/'source',lib,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
  if (overlay/'host').exists():shutil.copytree(overlay/'host',stage,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
  shutil.copytree(ROOT/'development/scalable-launcher-20261019/source',lib,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
  header=lib/'library_mui.h';header.write_text(header.read_text().replace('0.6.1 Beta','0.6.2-dev'))
 if a.expanded:
  expanded=ROOT/'development/expanded-20261019'
  for name,dest in [('player',stage),('host',stage),('source',lib)]:shutil.copytree(expanded/name,dest,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
  for dest in (stage,lib):shutil.copytree(expanded/'common',dest,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
 shutil.copy2(library_snap/'source/icon.c',lib/'icon.c')
 (lib/'icon.c').write_text((lib/'icon.c').read_text().replace('DOSBox icon',m['console']+' icon'))
 if m['console']=='ZZNES':
  p=lib/'library_mui.h';s=p.read_text();s=s.replace('"Header supported: NTSC, mapper %d\\nGameplay compatibility varies by title.",mapper','"Header supported: %s, mapper %d\\nGameplay compatibility varies by title.",fc_rom_pal(p,n,model.entry[selected].path)?"PAL":"NTSC",mapper').replace('NTSC mapper 0 or 90, without trainer or battery.','mapper 0/1/2/4/5/90; no trainer or battery.');p.write_text(s)
 if a.jit_registers:
  h=lib/'library_mui.h';h.write_text(re.sub(r'#define LIB_VERSION "[^"]+"','#define LIB_VERSION "'+m['version']+'"',h.read_text()))
 if a.timed_superfx_experiment:
  from prepare_timed_superfx import prepare_launcher
  prepare_launcher(lib)
 snes=m['console']=='ZZSNES';rel=lambda p:str(p.relative_to(ROOT));inside=lambda p:os.environ.get('ARM_CONTAINER_ROOT','/work')+'/'+rel(p)
 if a.release_ax:
  from prepare_audio_window import prepare
  prepare(stage,lib,snes)
 if a.arm:
  core=out/'core';objects=[]
  shutil.copytree(source/'core',core,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
  if compatibility:
   shutil.copytree(ROOT/'development/compatibility-20261016/core',core,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
  # Derived sprite lists must be rebuilt for normal players too. This single
  # restore fix does not enable the experimental cartridge compatibility path.
  if snes:shutil.copy2(ROOT/'development/compatibility-20261016/core/src/snapshot.c',core/'src/snapshot.c')
  if a.fx3:
   shutil.copytree(ROOT/'development/fx3-20261016/core',core,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
   for dest in [stage,core]:shutil.copy2(ROOT/'development/fx3-20261016/cartridge.h',dest/'cartridge.h')
  if a.experimental_chips:
   header=(stage/'cartridge.h').read_text()
   header=header.replace('(map==0x20+i||map==0x30+i||contra)&&type<=2','(((map==0x20+i||map==0x30+i||contra)&&type<=2)||(!i&&map==0x20&&(type==0x13||type==0x14||type==0x15||type==0x1a))||(!i&&map==0x23&&(type==0x34||type==0x35)))')
   (stage/'cartridge.h').write_text(header);(core/'cartridge.h').write_text(header)
  if a.expanded:
   shutil.copytree(expanded/'core',core,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
   for dest in (core,stage):shutil.copytree(expanded/'common',dest,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
  if a.optimisation and snes:
   shutil.copy2(stage/'region.h',core/'region.h')
   run(['patch','-p1','-d',core,'-i',ROOT/'development/optimisation-20261018/region-clock.patch'])
  if a.timed_superfx_experiment:
   from prepare_timed_superfx import prepare,options
   prepare(core);options(stage)
   m['arm_sources'] += [str((core/'src'/name).relative_to(ROOT)) for name in ('timed_fx.c','fxinst_timed.c')]
  if a.ppu_test or a.release_ax:
   from prepare_ppu_experiment import prepare
   prepare(core,a.ppu_test or "rows")
  if a.gsu_fetch_loop_test:
   from prepare_gsu_fetch import prepare_loop
   prepare_loop(core)
  if a.gsu_fetch_test:
   from prepare_gsu_fetch import prepare
   prepare(core)
  if a.gsu_counter_test:
   from prepare_gsu_counter import prepare
   prepare(core)
  if a.release_ax or a.clipped_flip_test:
   from prepare_clipped_tiles import prepare
   prepare(core)
  if a.core_profile:
   from prepare_core_profile import prepare
   prepare(core)
  if a.jit_registers:
   from prepare_console_jit import prepare
   jit_begin=prepare(core,stage,snes,dispatch=True)
  if a.release_ax:
   from prepare_audio_publication import prepare
   prepare(core)
   from prepare_output_quality import prepare_rows
   prepare_rows(stage)
  if snes:
   prefix=json.loads(os.environ.get('ARM_BUILD_COMMAND','[]'))
   flags=[('-O2' if f=='-Os' and a.core_o2 else f) for f in m['arm_flags']];flags=[f for f in flags if not f.startswith('-I')];flags=[inside(source/'amiga/pocketsnes/libc_config.h')if f=='/work/amiga/pocketsnes/libc_config.h'else f for f in flags]
   if a.expanded:flags=[f.replace('0x2000000','0x3000000') for f in flags]
   includes=[stage,core,*[source/'amiga'/d for d in ['mesen_nes','mesen_bench','arm_debug','arm_debug/zz9000']],core/'src',core/'libretro',core/'libretro/libretro-common/include']
   flags+=['-DEM_SNES']+['-I'+(inside(d)if prefix else str(d))for d in includes]
   if not prefix:flags=[str(source/'amiga/pocketsnes/libc_config.h')if f==inside(source/'amiga/pocketsnes/libc_config.h')else f for f in flags]
  else:
   prefix=[];flags=['--target=arm-none-eabi','-mcpu=cortex-a9','-marm','-mfloat-abi=soft','-mno-unaligned-access','-ffreestanding','-fno-builtin','-fPIC','-fvisibility=hidden','-fno-stack-protector','-O3','-g','-fwrapv','-DFC_ARM','-DDINGUX','-DFC_STATES','-DNES_PLAYER','-DNES_DIRECT','-DZZ_BLOCK_SIZE=0x400000','-DZZ_CONTROL=0x80000','-DMB_MMU','-DMB_DCACHE','-DMB_ALLOCATION=0x400000u','-Wno-deprecated-register','-Wno-writable-strings','-Wno-non-c-typedef-for-linkage']
   flags+=['-I'+str(d)for d in [stage,core,*[source/'amiga'/d for d in ['fceux_bench','mesen_nes','mesen_bench','arm_debug','arm_debug/zz9000']]]]
  if a.jit_registers:
   flags=[f.replace('0x3000000','0x6000000') if snes else f.replace('0x400000','0x3000000') for f in flags]
   flags+=['-DCJ_BEGIN='+hex(jit_begin)]
  build_headers=hashlib.sha256(b''.join(p.read_bytes() for d in [stage,core] for p in sorted(d.rglob('*.h')) if p.name!='zz_payload.h')).digest() if a.expanded and not a.reuse_arm_from else b''
  for i,relpath in enumerate([] if a.reuse_arm_from else m['arm_sources']):
   src=ROOT/relpath
   if src.is_relative_to(source/'core'):src=core/src.relative_to(source/'core')
   if src.parent==snap/'build-inputs/player':src=stage/src.name
   if a.expanded and src.name=='runtime.c' and 'pocketsnes' in str(src):src=core/'runtime.c'
   obj=stage/f'{i}.o';objects.append(obj);cpp=src.suffix=='.cpp';cc=('arm-none-eabi-g++'if cpp else'arm-none-eabi-gcc')if snes else os.environ.get('CLANG','clang')
   args=flags+(['-std=c++14','-fno-exceptions','-fno-rtti']+([]if snes else['-nostdinc++'])if cpp else[])
   command=prefix+[cc,*args,'-c',inside(src)if prefix else src,'-o',inside(obj)if prefix else obj]
   fingerprint=hashlib.sha256(build_headers+src.read_bytes()+repr(command).encode()+b''.join(p.read_bytes() for p in sorted((core/'src').glob('*emu.c')))+(core/'src/cpuops.c').read_bytes()).hexdigest() if a.expanded else ''
   stamp=obj.with_suffix('.build-sha256')
   if not a.expanded or not obj.exists() or not stamp.exists() or stamp.read_text()!=fingerprint:
    run(command)
    if a.expanded:stamp.write_text(fingerprint)
  elf=stage/('pocket.elf'if snes else'fceux.elf');path=inside if prefix else str
  if a.reuse_arm_from:
   from reuse_release_arm import header
   (stage/'zz_payload.h').write_text(header(a.reuse_arm_from.read_bytes()))
   print('PASS preserved recorded 0.7.8 ARM payload')
  else:
   if snes:
    gcc=prefix+['arm-none-eabi-gcc','-mcpu=cortex-a9','-marm','-mfloat-abi=soft','-print-libgcc-file-name'];libgcc=subprocess.check_output(gcc,cwd=ROOT,text=True).strip()
    run(prefix+['arm-none-eabi-ld','-shared','-Bsymbolic','--gc-sections','--exclude-libs=ALL','--no-undefined','-T',path(core/'payload.ld'),*map(path,objects),'--start-group',path(core/'libc.a'),libgcc,'--end-group','-o',path(elf)])
   else:run([os.environ.get('LD_LLD','ld.lld'),'-shared','-Bsymbolic','--no-undefined','-T',core/'payload.ld',*objects,'-o',elf])
   spec=importlib.util.spec_from_file_location('pack',core/'elf.py');pack=importlib.util.module_from_spec(spec);spec.loader.exec_module(pack);image,relocs,entry=pack.unpack(elf.read_bytes())
   previous=(stage/'zz_payload.h').read_text();mapping=re.search(r'static const unsigned char zz_mapping_probe\[\]=\{[^}]+\};',previous).group()
   (stage/'zz_payload.h').write_text(f'#define ZZ_ENTRY {entry}u\nstatic const unsigned char zz_image[]={{'+','.join(map(str,image))+'};\n'+mapping+'\nstatic const unsigned long zz_relocations[]={'+','.join(map(str,relocs))+'};\n')

 if a.ack_poll_us:
  from prepare_ack_poll import prepare
  prepare(stage)
 if a.presentation_test:
  from prepare_conversion_overlap import prepare_test
  prepare_test(stage,overlap=a.presentation_test=='overlap')
 if a.release_ax:
  from prepare_output_quality import prepare_audio
  prepare_audio(stage)
  from prepare_runtime_clock import prepare as prepare_clock
  prepare_clock(stage)
  from prepare_controllers import prepare_player
  prepare_player(stage)
 # Historical isolated AX experiment; release output is selected per app above.
 if a.ax_audio_test:
  from prepare_ax_audio import prepare
  prepare(stage)
 if a.host_service_test:
  from prepare_host_service import prepare
  prepare(stage,a.host_service_test)
 if a.core_profile:
  from prepare_core_profile import host
  host(stage)
 runtime=json.loads(os.environ.get('BETA_CONTAINER_COMMAND','["podman","--connection","nuflix-converter-root","run","--rm","--platform","linux/amd64"]'))
 cc=runtime+['-v',str(ROOT)+':/work','-w','/work',m['image'],'m68k-amigaos-gcc','-std=c99','-noixemul','-m68020','-O2','-g','-Wall','-Wextra','-Werror','-Wno-unused-function','-Wno-misleading-indentation']
 block,control=('0x2000000','0x180000')if snes else('0x400000','0x80000')
 if a.expanded:block='0x3000000'
 if a.jit_registers:block='0x6000000' if snes else '0x3000000'
 defs=['ZZ_HEADLESS_BENCH','ZZ_RELEASE','ZZ_NES','ZZ_BLOCK_SIZE='+block,'ZZ_CONTROL='+control,'ZZ_APP_NAME="'+m['console']+'"','ZZ_APP_VERSION="'+m['version']+'"','ZZ_MIN_STACK=65536','MB_ALLOCATION='+block+'u','MB_MMU','MB_DCACHE','ZZ_HEADLESS_MMU','ZZ_HEADLESS_ICACHE','NES_PLAYER','NES_DIRECT','NES_FULLSCREEN']
 if a.jit_registers:defs+=['CJ_BEGIN='+hex(jit_begin)]
 if a.audio_early:defs+=['EM_AUDIO_EARLY']
 run(cc+['-D'+d for d in defs]+['-I'+rel(stage)]+['-I'+rel(source/'amiga'/d)for d in ['mesen_nes','mesen_bench','arm_debug','arm_debug/zz9000']]+[rel(source/'amiga/arm_debug/zz9000/launcher.c'),rel(stage/'host.c'),rel(stage/'zip/puff.c'),'-lamiga','-o',rel(out/('ZZSnes-FX'if a.fx3 else m['player']))])
 if a.release_ax:
  from prepare_install_layout import prepare as prepare_layout
  prepare_layout(lib)
 for src,dst in [('launcher.c',m['console']),('icon.c','MakeIcon')]:run(cc+[rel(lib/src)]+([rel(lib/'zip/puff.c')]if src=='launcher.c'else[])+['-lamiga','-o',rel(out/dst)])
 if a.expanded:shutil.copy2(out/'ZZSnes-FX',out/m['player'])
 if a.optimisation:
  from build_scanlines import build
  build(out)
 from build_clock_helper import build as build_clock
 build_clock(ROOT,out,m['image'])
 from build_identity import record_build
 record_build(ROOT,out,m['console'],m['version'],[m['console'],'ZZSnes-FX' if a.fx3 else m['player'],'MakeIcon','ZZClock','player/zz_payload.h']+([m['player']] if a.expanded else []),COMMANDS)
 print('PASS: rebuilt',m['console'],'with preserved release ARM payload'if a.reuse_arm_from else'ARM recompiled'if a.arm else'with verified ARM payload','at',out)
if __name__=='__main__':main()
