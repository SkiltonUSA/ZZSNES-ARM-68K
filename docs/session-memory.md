## 1.0.2 Beta production — 16 December 2026

The signed 1.0.2 AmiPkg passed fresh and repeat installs and a 1.0.1
production upgrade. The Workbench library opened and closed with the same
configuration checksum. The retained 0.7.13 player completed a muted
180-frame windowed startup check with Contra III. Core1 returned idle.
[Installation and runtime checks](validation/sidebar-102/production.md).

## 1.0.0 Beta production release

Versioned launcher and signed AmiPkg installed in the normal emulator drawer.
Fresh/repeat/production installation, preserved settings, package/executable
hashes and MUI open/close checks pass. Runtime players are retained byte-for-byte
from v0.7.13-beta; their original embedded build IDs remain intact.
[Release validation](validation/beta1/README.md). No new audio-listening,
game-compatibility or performance claim. Firmware/startup/global AHI unchanged.

Earlier entries are historical.

## 0.7.13 Beta installed — 25 November 2026

Matching launcher/player and signed AmiPkg installed in SD032G:Emulator/ZZSNES.
Fresh/repeat installs, preserved settings and final installed-player lifecycle
checks pass. Build identities and limits are in [release validation](validation/release-0.7.13/README.md).
Core1 idle, Core0 AGA inactive, KEEP 800 MHz unchanged. Listening deferred.
Heavy Super FX scene audio gaps remain unresolved.

Earlier entries below are historical.

## 0.7.3 Beta installed — 29 October 2026

## Super FX race correction — 29 October 2026

Installed ZZSNES0.7.4-dev in SD032G:Emulator/ZZSNES through the signed offline
installer. Fixed live PPU colour-window registers, two-bank Super FX RAM,
mirrored low-half execution and 8bpp transparency. ROM unchanged. Expanded/native
regressions and four-game save/reload replay pass; physical race checkpoint
matches at two ARM relocation addresses. A fresh3940-frame hardware race run
shows corrected colours and passes window/fullscreen, pause/save/load/resume/quit,
completePCM accounting, register/MMU/cache witnesses and owned-memory release.
No FPS or full-game/listening claim. Exact installed hashes match build; existing
Library/Controls/Session settings preserved. Private rollback and diagnostics:
workspace .context/amiga/stuntrace-1029. Removed private SD032G:Dev/ZZFX1029;
Core1 idle, bridge alive, AHI CRC725CE7DB and saved screenmode CRC9C80FBC5 unchanged.
See docs/stunt-race-fx.md and amiga/records/2026-10-29/stunt-race in the standalone
ZZSNES repository. ZZNES/ZZDosBox installations unchanged.

Installed matching 0.7.3-dev launcher/player package in SD032G:Emulator/ZZSNES
using the signed offline installer. Normal regional cadence, controls, snapshots,
save/load and window/fullscreen switching are retained. Automatic per-app AX AHI
output uses three immutable buffers and falls back to configured unit 0.
Includes limited register dispatch and a 32 MiB executable reserve; total owned
ZZ9000 allocation is 96 MiB, plus display and OS memory.

Builds, native audio tests, archive/signature checks and four physical player runs
across both emulators passed. Both installed launcher versions were visually
checked. Existing configurations remained byte-identical; ROMs and saves were
not changed. No global AHI, firmware or saved Workbench screenmode changes.
Core1 is idle, the bridge responds, and the private test drawer was removed.
The prior unexplained NES freeze and listening/long-session validation remain
open. Release functional checks are not new FPS measurements.

See [release validation](release-validation.md) and
[actions/evidence](../amiga/records/2026-10-29/ax-release/actions.md).
Private rollback files: workspace `.context/amiga/ax-release-1029/backup`.

## Additional options installed — 19 October 2026

Installed matched **0.6.5-dev** launcher, ZZSnes-ui and ZZSnes-FX in
SD032G:Emulator/ZZSNES. Previous executables/config are in Rollback-options-1019.
Library.cfg is byte-identical before installation and after new launcher startup.
ROMs and existing user saves were not changed. Core1 is free; new launcher open.
No firmware, startup, global AHI or saved Workbench display changes.

Adds SRAM .sav persistence on clean exit, per-game profiles, AHI-driven automatic
frameskip/threshold, low-pass strength, transparency, two-player input mapping
and per-game Game Genie/PAR cheats. A second physical controller is untested.
The original mapped-SRAM cheat call had reversed arguments; fixed and covered
by native, relocated ARM and physical SRAM persistence/reload checks.

SMW passed pause/save/load/F9/display switches/exit and fresh-process resume.
All final physical runs restored registers/cache witnesses and released memory;
audio gaps are recorded, so no new steady-FPS or gap-free-audio claim. Physical
compact MUI/profile/mapping tests passed. See docs/additional-options.md and
amiga/records/2026-10-19/options for checksums and results.
Private receipts: workspace .context/amiga/snes-options-1019.
Local changes only; no GitHub push or tagged release in this task.

## Expanded cartridges installed — 19 October 2026

Installed matched **0.6.4-dev** launcher, ZZSnes-ui and ZZSnes-FX in
SD032G:Emulator/ZZSNES. Previous executables and Library.cfg are in
Rollback-expanded-1019. The library was byte-identical before/after copying;
ROMs, existing saves, firmware, startup and saved Workbench mode were untouched.

SA-1/DSP-1/C4/S-DD1 gates, 6 MiB S-DD1/ExHiROM, version-3 chip saves and
Display emulation controls are enabled. The allocation is now 48 MiB.
High-resolution output is experimental; interlace is bob/line doubling.
C4/S-DD1 commercial games and commercial FX3 remain unverified.

Native fixtures, nine supplied-game 2400-frame replay checkpoints, relocated
ARM presentation/state checks and an old version-2 SMW state pass. Physical
Star Fox 2, Pilotwings and Kirby runs pass pause/save/load/F9/display switches,
exit and fresh-process resume. Original C4, 6 MiB S-DD1/ExHiROM and FX3 fixtures
pass physical transfer/render/teardown checks. Combined settings (skip 1 of 2,
low-pass, compatible emulated overclock, 640x480) pass the same lifecycle.
Audio gaps are recorded; these are functionality tests, not full-speed claims.
Post-install SMW/window and 640x480/fullscreen readback pass. Core1 is free,
the new launcher is open, and final Library.cfg remains byte-identical.

See [report](expanded-cartridges.md) and
[build/input hashes](../amiga/records/2026-10-19/expanded/build.json).
Private deployment receipts: workspace .context/amiga/snes-expanded-1019.
No GitHub push or tagged release update in this task. Rebuild explicitly with
make current-expanded; older default release targets remain unchanged.

## FPGA fullscreen / Soft window scanlines — 18 October 2026 UTC

Current installed development players use Xanxi FPGA controls in fullscreen,
Soft software filtering in a window. F7 cycles fullscreen modes / toggles window
Off/Soft. Alt+Return switches; normal exit disables global hardware scanlines.
No prior global mode is restored; no firmware capability readback exists.
Legacy Thin migrates to Soft. Controls/installer/source are bundled; the installer
adds missing tools and preserves existing SYS:Utilities/ZZScanlines or C: tools.
No firmware, startup or saved Workbench mode changes.

All three player host paths passed physical F7/pause/display-switch/readback/exit
checks with register/cache restoration. Optical acceptance of the FPGA effect
still requires the user or an HDMI capture. ARM payloads are unchanged. Installer
fresh/repeat/partial/existing-tool/error checks passed. Preferences and games are
untouched. Backups: Rollback-fpga-1018. Tagged releases remain unchanged.
[Report](fpga-scanlines-20261018.md) and
[installed hashes](../amiga/records/2026-10-18/fpga-scanlines/installed-build.json).

## F7 software scanlines — 18 October 2026 UTC

Installed the host/launcher update with F7 Off → Soft → Gradient → Classic → Off.
F7 is listed on the loading panel and controls page. Tested during play/pause,
window/fullscreen; SNES Thin exits with a surface resize. Key repeats ignored.
ARM payloads unchanged; session-only effect selection preserves saved defaults.
All physical tests returned exit0 with zero display faults and normal register/
cache witness restoration. Readback/interactive runs recorded audio gaps, so
these are functional checks, not speed or uninterrupted-audio claims.

Previous executables retained in Rollback-f7-1018 in each installed drawer.
ROMs, saves and library settings untouched; executable checksums verified.
See [report](scanline-key-20261018.md) and
[installed hashes](../amiga/records/2026-10-18/scanline-key/installed-build.json).
Versions remain 0.7.2-dev (NES) / 0.6.2-dev (SNES); tagged downloads unchanged.

## Standard-player state restore fix — 18 October 2026 UTC

Installed 0.6.2-dev standard player with the existing compatibility-overlay
snapshot sprite-list rebuild. Fresh ARM builds now include it for standard
cartridges too; no cartridge gate or state format changes. Archived payloads
are unchanged. Super FX rebuilt byte-identically and was not replaced.

Previously failing and earlier-good SMW states each resumed for 300 physical
frames, zero gaps, exit zero and register/cache witness restoration. A new
interactive save passed three save/load cycles, F9, four display switches and
F10 (950 frames, three gaps), then fresh-process resume for 300 frames with
zero gaps. Native negative-control regression and both relocated ARM players
pass exact 30-frame video/PCM replay. Special-chip states remain incomplete.

See [restore report](state-restore-20261018.md) and
[build hashes](../amiga/records/2026-10-18/state-restore/tested-build.json).
Only the standard player changed; launcher/preferences/user saves remain.
Tagged releases unchanged; previous executable retained for rollback.

## Display defaults and stability follow-up — 18 October 2026 UTC

Installed fullscreen/Soft defaults and the F9 Screenshot loading reminder.
Sharp remains the default pixel scaling; saved choices still take priority.
ZZSNES now offers Sharp pixels / Smooth scrolling, matching ZZNES. The
standard and supplemental players were rebuilt and installed together. Library
preferences migrate to ZZSNESUI4 (restore the previous config on rollback).
Four physical readback cases, interleaved Sharp/Smooth timing and the Smooth
save/load/capture/display-switch/exit checks passed. An earlier state resumed,
but a newly captured state timed out before frame one in BOTH new and prior
players. The later restore fix above resolves that reproduced failure; the
original failed logs are retained.

See [follow-up report](stability-20261018.md) and
[build hashes](../amiga/records/2026-10-18/followup/tested-build.json).
Audio gap counts are retained; completion is not a claim of uninterrupted audio.
The earlier isolated SNES startup failure was not reproduced, not proven fixed.
Tagged releases are unchanged. Core1 is free and the library is closed after
checks; no firmware, global AHI or saved Workbench mode changes.

## Optimisation candidate — 18 October 2026 (UTC)

Installed and checksum-verified **0.6.2-dev**, with rollback copies of executables
and preferences. Tagged releases and default release rebuilds are unchanged.
See [measurements, failures and reproduction](optimisation-20261018.md) and
[tested binary/source hashes](../amiga/records/2026-10-18/optimisation/tested-build.json).

SNES uses row spans and GCC O2, including the supplemental Super FX player.
Thin scanlines and existing settings are retained. No new special-chip
compatibility or complete Super FX save-state support is claimed.

Both launchers opened and closed on hardware with library entries/settings
preserved. Final pause/save/load/snapshot/switch/exit and fresh-process resume
passed. The isolated early SNES interactive startup failure is retained in the
report; do not present this candidate as a tagged release or a universal FPS gain.
Core1 is free and the bridge/network remain running. No saved Workbench mode,
firmware or global AHI changes. Private receipts are in the workspace handoff.

## Red Launch and manual ROM scans — 16 October 2026

Launcher-only update installed in SD032G:Emulator/ZZSNES/ZZSNES.
MD5: `cbecb6868c2b7ad83108d70435f9c962` (214820 bytes).
The permanent bottom bar contains red Launch, Save settings and Quit.
Disks has a directory field, Browse requester and Scan once / Stop scan.
No startup, periodic or newly mounted-volume discovery remains. Legacy autoscan
preferences are ignored and saved as zero; the file format stays compatible.
Directory aliases are resolved before duplicate lookup. ROMs and players are
unchanged; the SNES Thin mode remains selected. Initial files/preferences are
retained in Rollback-launch-1016; the intermediate build is in Rollback-launch2-1016.
Published release assets have not been replaced.

Both pinned m68k builds, 20,000-entry and legacy-library sanitizer tests,
settings/presentation arithmetic tests, and explicit-scan sanitizer tests pass.
The scan tests cover idle inactivity, selected roots, recursion, aliases,
ZIP candidates, cancellation and DOS resource cleanup. Hash verification passes.

Physical UI checks: red Launch visible on Games and Display, Disks controls
visible, explicit ROM-directory scans complete without new duplicates. NES
Super Mario World (mapper 90) and SNES Aladdin launched from Display and returned
through F10 with Core1 released. The first SNES F10 was sent before the fullscreen
window appeared; waiting for its window and focusing it resolved the test.
The first scan test exposed a PROGDIR alias mismatch; fixed and regression-tested.
Only its 11 appended duplicate entries were removed, preserving the prior library.
No save-state or ROM deletion, player replacement or firmware changes.
Private evidence: workspace .context/amiga/launcher-controls/.

## Thin scanlines and FX3 core candidate — 16 October 2026

Installed at SD032G:Emulator/ZZSNES with transfer checksums and complete
preferences verification. Thin (640x480) is selected; all other settings and
library entries are retained. ROMs and existing saves are unchanged. Previous
launcher, players and Library.cfg are in Rollback-thin-1016. Restore settings
alongside the old executables if rolling back, because old UI rejects mode 4.

- ZZSNES: MD5 16851a8ecbe5edbddad95d30ea2455f4
- ZZSnes-ui: MD5 1454cf88306a0804a29609044a3704d6
- ZZSnes-FX: MD5 21f01ced3fb39ed61723cdc4d1053612

Build this installed development candidate with current-thin and
current-thin-superfx. Normal builds/published 0.6.1 release remain separate.
Thin renders intact logical rows with one-pixel black separators at 640x480;
all earlier modes retain 320x240. Window/fullscreen switching, capture and F10
passed. Physical fullscreen SMW 1200-frame run: post-warm-up loop mean16653us;
whole-run displayed45.56fps including startup/readback. No constant60fps claim.

Supplemental player includes experimental FX3 mapping/MMIO/MERGE/STOP and bounded
instruction slices, informed by MesenCE. Native sanitizers, relocated A9 tests,
ordinary-cartridge signature regressions and physical instruction fixture pass.
Physical frame600 hash08285dc5 matches the native checkerboard; pre-fix stays
blank. Star Fox2/Doom120-frame lifecycle checks pass. No commercial FX3 or
complete special-chip-state support claim. See docs/fx3-development.md,
docs/thin-scanlines.md and amiga/records/2026-10-16/fx3-thin/.

The bridge truncated a large direct Library.cfg write; verification caught it
before launcher restart. Recovered the entire file via HTTP and byte-compared
it with the intended single-field edit. Launcher restart requires Stack65536;
the first lower-stack attempt exited without opening, corrected restart passed.
Only launcher is open; no Core1 task/test player. No firmware changes.

---

## Super FX Play and advisory FX3 warning — 16 October 2026

Supersedes the blocking FX3 notice below. Play now launches ordinary Super FX
(including Star Fox 2 and Doom) and permits FX3 attempts with advisory text.
Header detection chooses supplemental ZZSnes-FX automatically. It uses the
previously tested compatibility timing/state overlay; FX3-specific instruction
extensions are NOT implemented. Standard games retain the normal ZZSnes-ui.

Installed in SD032G:Emulator/ZZSNES, checksum verified:
- ZZSNES: dcd11c7a3893c86d8bacd7073d11a95f
- ZZSnes-FX: 549bd6e5bdc8028bf2bdbf2a1237f6af

Previous launcher: ZZSNES.pre-fxplay. Library.cfg and normal ZZSnes-ui MD5s
unchanged. No ROM, firmware or published release changes. Build supplemental
player with make current-superfx; source gate in development/fx3-20261016.

Header/large-library sanitizer tests, native suite, two-base ARM presenter and
original FX3-header fixture state tests passed. Isolated physical library:
Doom, Star Fox 2 and original FX3-header fixture each launched via Play and
exited via F10 with clean register/cache witnesses and memory release. No full
FX3 instruction or special-chip state compatibility claim. First automated
Star Fox 2 click was too early during ROM inspection; corrected test passed.
No Core1 task or test library left running; DOSBox launcher left untouched.
Evidence: amiga/records/2026-10-16/superfx-launcher/.

## FX3 launcher warning — 16 October 2026

Installed launcher-only update in SD032G:Emulator/ZZSNES/ZZSNES, MD5
`a67d4eab72cf083cb7b7f0961b523c67`. Prior launcher retained as ZZSNES.pre-fx3;
Library.cfg checksum unchanged. Player/ARM and published beta assets unchanged.
Selected valid FX3 header types 0x17/0x18 show an unsupported warning; launch
remains disabled. Plain/ZIP selection uses the existing normalized ROM loader.
Native sanitizer header tests, large-library tests, current build and hash
verification passed. No physical FX3 ROM/UI interaction or gameplay test.

# Super FX ROM timing candidate — 16 October 2026

The compatibility overlay now also initializes all Super FX ROM-bank timings.
This fixes zero-cycle fetches in low-bank ROM, which sent the next sound command
before the SPC driver cleared its ports. Native Star Fox 2 and Star Fox now
produce changing video and execute GSU code. Eleven cartridges completed
600/2400-frame sanitizer surveys; special-chip state failures remain. Doom's
replay passes both checkpoints; no general audio-state fix is claimed.

Original mapper/CPU timing regression passes; pre-fix control fails as expected.
Six standard/SA1 cartridge results are unchanged. A9 build/presenter model and
two-base original SuperFX-header fixture state replay pass. The fixture does
not execute GSU code. Full chip serialization/graphics accuracy remain pending.

Candidate tested separately at SD032G:Dev/FXTimingZZSNES/ZZSnes-ui: Star Fox 2,
Star Fox and Doom each completed 1200 no-input windowed frames with clean
register/cache witnesses and owned-memory release. Main 0.6.1 beta, library,
ROMs and states unchanged. Star Fox 2 intro captured in a second clean run.
No Core1 task remains; DOSBox launcher/idle ports were left as found.
No release and no firmware changes. See
compatibility-development.md and records/2026-10-16/superfx-timing/.

---

# Compatibility candidate — isolated, not a release

`development/compatibility-20261016/` adds explicit sprite-cache reconstruction
on restore. The two frame-600 replay failures (Imperium/Stunt Race FX) now pass
same/fresh-process checks. Longer replays still fail for multiple games; blank
Star Fox/Star Fox 2 checkpoints are not compatibility passes. Star Fox 2 is
waiting on sound ports before Super FX begins in the native diagnostic.

Candidate player tested in a separate development drawer: seven 600-frame
physical runs and Imperium paused save/load/snapshot/exit, clean ownership,
register/cache witnesses and teardown. Native sanitizers, two-base ARM state
model and presenter regressions passed within their stated scope. Main 0.6.1
installation/payload unchanged. See compatibility-development.md and logs.
Use explicit `build_current.py --arm --experimental-chips` for CLI chip tests;
`--compatibility` retains the normal gate. Neither flag changes the MUI gate.
Normal make current/current-arm still builds the release. No firmware changes.

---

# ZZSNES 0.6.1 Beta — EmuELEC border

Matching rebuilt launcher/player installed with checksums. Original files and
current settings retained in Rollback-border-1016. Preferences, ROMs, saves and
icon metadata retained. EmuELEC occupies existing theme ID 7, with a 9,632-byte
packed palette table. Allocation bounds and standard cartridge gate unchanged.

Native theme/geometry tests and relocated ARM presenter regression passed.
Physical ZIP session, pause/save/load/snapshot and display switching passed.
NES window focus needed a click before injected F10; exit then completed cleanly.
Current source/payload overlay: development/borders-20261016/.

Eleven supplied cartridge ZIPs were added to the local library. Five standard
cartridges passed bounded 120-frame physical checks. Native-only experiments
with a relaxed gate reached 600 frames for all eleven; three video replay
mismatches remain. Super FX and SA-1 are still rejected by the installed player.
See cartridge-survey.md; no special-chip hardware support is claimed.

---

# ZZSNES 0.6.0 Beta — direct ZIP loading

Installed the new launcher/player pair with checksum checks. Existing Library.cfg,
Library.bak, ROMs, saves and icon metadata were retained. Previous executables
and settings are in the application drawer's Rollback-zip-1016 directory.
Only the 68k launcher/player changed; ARM payload bytes are unchanged.

Plain/ZIP bounded runs, invalid-CRC rejection, paused save/load/snapshot and MUI
launch/return passed on A4000TX. Native ZIP, large-library, scanner and relocated
presenter checks passed. See zip-validation.md for evidence and limitations.
Current launcher/host sources: development/zip-20261016/. Use make current and
make test-zip. Expanded SNES hardware remains a separate task, pending cartridge.

---

# Release 0.5.3 Beta

Packaged the blank-title-bar update with the colour logo. Standalone rebuild
passed. Exact title-bar behavior was checked on hardware before this version
bump; the new package itself has not been redeployed. The installed launcher
still reports 0.5.2 Beta with the same title-bar change. ARM/player unchanged.

---

# Title-bar cleanup — 16 October 2026

Current launcher source removes the window title text. Version remains in the
footer and About. The published logo beta ZIP remains unchanged; this is a
subsequent local/source update. Previous installed launcher and settings are
in Rollback-title-1016. Player, icons and libraries are unchanged.
Both builds passed; the physical windows have blank title bars and close cleanly.

---

# Colour logo update: ZZSNES 0.5.2 Beta

Current launcher sources/artwork: development/logo-20261016/. New supplied
colour logo in the sidebar, startup/loading panels and Workbench icon.
Physical launcher appearance checked; icon.library colour-image round trip
and existing icon launch metadata checks passed. Standalone make current and
make verify-current passed. Player and ARM payload unchanged.

Installed with launcher/MakeIcon checksum checks and unchanged Library.cfg.
Previous files and icon retained in Rollback-logo-1016. Initial installed
library opening was slow; do not infer startup performance from this visual
update. The isolated empty-library launchers opened normally.

---

# Large-library update: ZZSNES 0.5.1 Beta

Launcher-only update: dynamic library storage, path indexes and sorting.
No fixed ROM-count cap. Player binary/ARM payload unchanged. Source and prepared
launcher inputs: `development/library-20261016/`. `make test-library-large`
validates large collections and failure recovery. Physical 20,000-entry MUI
load/save and live-search checks passed; see the 16 October records.
Installed under the existing Emulator drawer with executable checksum checks.
Previous launcher and preferences retained in `Rollback-1016`; existing library
bytes were unchanged by installation. No player, ROM or save files replaced.

---

# Current beta: ZZSNES 0.5.0

Current editable sources and exact build inputs: `development/beta-20261015/`.
Artifacts: `artifacts/beta-0.5.0/`. `make current-arm` rebuilds the complete
pair; `make test-current` runs native/model checks. Physical results are in
`amiga/records/2026-10-15/refresh/`. See `current-development.md` for the selected
optimisations and rejected alternatives. Native/model tests are not hardware proof.

The shared sidebar, mounted-drive discovery, asynchronous startup/loading panels,
window/fullscreen switching, FPS and software scanlines are enabled. Preserve
existing ROM paths and library/save files when upgrading. Only one Core1 task;
retain runtime mapping, cache witnesses and reset-before-free on every path.

Installed and checksum-verified on the A4000TX. Previous executables, icon and
library preferences are retained in `Rollback-1015` under the application drawer.
The installer preserved the existing library files; no original ROM/state files
were changed. Test ROM copies were used in a separate development drawer.

---

# Current Beta handoff — 12 October 2026

Current: ZZSNES 0.4.0 Beta, `SD032G:Emulator/ZZSNES/ZZSNES`;
player `ZZSnes-ui`. Exact installed binaries in `artifacts/beta-0.4.0/`.
Current sources/build inputs in `development/beta-20261012/`. This supersedes
the installation and performance statements in the historical entries below.

See the main README for steady versus whole-loop frame rates, picture omission
and audio scheduling results. The installed Beta includes accepted cadence,
PAL handling, current MUI tabs, simplified About credits and per-game saves.
Both libraries were visually checked and closed cleanly after migration.
Old Dev folders are recovery copies; final observed machine state was Workbench,
with no library/player/Core1 task. During backup review, three NES ROM filenames were corrected to retain `(E)`
PAL tags; current settings and ROM bytes were preserved. No emulator was
launched and no new FPS measurement was performed. See the PAL path-fix record.

[Build/backup scope](beta-backup.md) and
[installed validation](../amiga/records/2026-10-12/emulator-beta/).

---

# ZZSNES development handoff

## Latest: MUI library and thumbnail saves


New independent Workbench app: `SD032G:Dev/ZZSnesLibrary/ZZSnesLibrary`
(91,040 bytes, MD5 89358045e6941538fbdc601e5546291e), TOOL icon stack65536.
Player `ZZSnes-ui` (642,752 bytes, MD5 4fc02f99b9fcc8808c3696090f39fbca),
PocketSNES/Snes9x2002 core; previous Mesen/NES/SMW-preview apps unchanged.
MUI tabs Library/Display/Controllers/Save slots, favourites/recent games,
ROM/folder selection, 4:3/16:9 monitor, black/white or original SNES purple,
Super Famicom and charcoal console bezels, optional8/16px edge masks.

F5 saves selected slot; F8 restores (including paused); Resume slot starts a
new core from disk. Five slots per ROM, two content hashes normalized after a
512-byte copier header; embedded128x112 RGB565 thumbnail, verified temp write,
previous .bak rotation. Version2 state686196 bytes on A9 includes SRAM, PPU,
SPC/DSP, fractional audio phase, mixer/echo/filter history and current picture.
No standalone battery .srm persistence. Conservative standard NTSC LoROM/HiROM
<=4MiB, types0–2 only; no enhancement chips, PAL or high-resolution output.

Physical SMW save/load/pausedload/fresh-processresume and independent original
32KiB fixture saves pass; both thumbnails inspected in MUI. Native sanitizers
and relocatedA9models reproduce30frames+stereoPCM exactly, including newbase;
corruptedthumbnail/wrongROM rejected. Runtime pointers rebuilt afterload.
32MiB Exec-owned layout: tables100000..11c000, witness120000, video130000,
audio170000, mailbox180000, ROM200000..600000, states600000..700000,
BSS700000 onwards, final192KiB stack. These are allocation offsets, NEVER
static board addresses. Existing runtime mapping, Core1 guard, cache/MMU
teardown retained;16384alignmentmodel and stereoAHIstate-drain model pass.

Final cached-bezel600frame scriptedStart hardware test52.447FPS, meanARM
presentation3.320ms,600flips/zero faults,320813PCM pairs completed/error0.
AHIlate-link83 remains; no claim of flawless audio or sustained60FPS.
Earlier plainpreview54.933FPS/2.272ms; newscale/bezel adds work. All hardware
runsRET1/registermismatch0/witness0 and releaseownedRAM. Source/buildguide
`amiga/pocketsnes/library/README.md`; builder`scripts/build_pocketsnes_library.py`.
Evidence `amiga/records/2026-10-10/pocketsnes-library/`. Do not commit ROMs or
save-state files. New app's coordination port `ZZSNES_LIBRARY`; child uses existing single
Core1 guard. Use MCP HTTP only; never a second raw bridge connection.
Final optimized binary also passes fresh-processresume, F5overwrite (previous
686196-byte .bak present), F8reload and exit0. UI left open on SMW Save slots;
Workbench only, no Core1 task, Roadie/bridge alive. Documentation and build
manifest installed in drawer. Local deployment HTTP55031 stopped after checks.

## Earlier milestones
# ZZSNES development handoff

## Separate PocketSNES core test — 10 October 2026 (historical)

Installed `SD032G:Dev/ZZSnes-Pocket/ZZSnes-Pocket-Bench`, 542,084 bytes,
MD5 `78a67d1434e85d6b304916333514e262`, plus README/build metadata and
`benchmark.log`. Standalone CLI: `Stack 65536`, then run it with output
redirected. No Workbench button or game loading added. Mesen System/MUI and
both NES library/player binaries retain their prior verified MD5s.

Actual tested core is libretro/snes9x2002 (formerly PocketSNES), pinned
`6ffbf9ef4f0063e1f1b78a40d10c50fc52f2524c`, portable C CPU/PPU/SPC/DSP path.
This is not a DrPocketSNES assembly-CPU measurement. Earlier ARMSNES/DrPocket
assembly paths remain untested. No frame skipping, idle shutdown, game speed
patches, audio mute, VFP or NEON. Snes9x noncommercial license retained;
no emulator code copied into Mesen. See `amiga/pocketsnes/README.md`.

Same original 32 KiB checkerboard, six startup frames per sample. Ten measured
batches after one warm-up: **4.6166 ms/frame**, range 4.6047–4.6297 ms.
Previous Mesen scalar-word baseline 39.945 ms: about 8.65x fixture throughput.
Cross-core caveats: PocketSNES returns cropped 256x224 RGB565 and 3,208 stereo
samples at 32,040 Hz; Mesen returns 256x239 SNES-colour pixels and 3,119 samples.
Startup frame boundaries differ. Silent headless fixture only, not game FPS,
real sound output or a 60 Hz compatibility claim. Video validation is outside
the timed interval; PCM hashing is inside the callback.

Pixel oracle and signatures match native ASan/UBSan reference: video67711dc5,
PCM77d82d05; SPC700 AA/BB boot-ROM handshake verified. ARM model passes two
relocation bases, palette-corruption rejection and cancellation. Initial Thumb
model experiment failed and was not deployed; verified executable is ARM mode.
Physical run passed active cancellation (134 ms), RET1, all14 registers,
MMU/cache restoration, witness and owned-memory release. No crash/reboot.
Common ARM and MCP smoke suites passed. Evidence:
`amiga/records/2026-10-10/pocketsnes/`.

Uses 24 MiB Exec-owned runtime-probed ZZ9000 allocation, including bounded
18 MiB heap. Generated MMU copies change image/table/mailbox offsets only;
private inner WB/WA, outer/mailbox NC, data XN and single-Core1 rules persist.
No observed address becomes a static allocation. Layout passes all16,384
64-byte alignments. Final Workbench only, no ARM task; Roadie, bridge,
ZZTemperature, NES/Mesen MUI still live. No firmware/AHI/startup changes.
Temporary HTTP55031 stopped after transfer; GitHub backup is this standalone ZZSNES-ARM-68K repository.

## First real-cartridge reference (native only)

Super Mario World, SHA256 0838e531fe22c077528febe14cb3ff7c492f1f5fa8de354192bdff7137c27f5b, passed 600 startup/menu frames with active PCM after the test-only BRR signed-shift patch. No new ARM build or hardware run. See amiga/records/2026-10-10/pocketsnes-smw-native/. Cartridge bytes are local-only.

## ROM Manager and package-manager pilot — 18 October 2026

Current development launcher adds ROM Manager (bulk recursive import, confirmed
duplicate-entry cleanup, verified save/battery/snapshot backups) and read-only
ZZ9000 temperature beside the version. Duplicate matching compares decoded ROM
bytes; first entry retained, favourite/history merged; no ROM/save deletion.
Native sanitizers and 20,000-entry tests passed. Both physical launcher fixtures
removed three duplicates (raw copy, ZIP copy, canonical alias), retained one
different and one missing entry, imported two nested ROMs, and verified all five
backup files. Fixture ROM/save bytes remained identical. NES confirmation Cancel
left Library.cfg byte-identical. Temperature displayed 58.0 C alongside the
separate sensor monitor; independent ONCE sample was 57.7 C later in the session.

Installed launcher 247,460 bytes, SHA256
`5eb2ad5c38252a4be028c04ae91f71d70cb1da3fbc898873ab2bc40e365f85c9`. Previous launcher and Library.cfg are in the local
Rollback-manager-1018 drawer. Deployment preserved live Library.cfg byte-for-byte.
ARM players and firmware unchanged; no game launches in this UI test. Actual
USB media backup was not exercised; mounted paths use normal AmigaDOS I/O.

The amipkg package builder bundles Xanxi tools and automatically runs the
install-missing helper. Physical isolated amipkg pilot passed with the local
0.7.11-zztest1 recipe-origin fix; stock 0.7.11 fails custom-repo recipes. See
docs/package-manager.md. No public feed or new tagged release was created.


## SNES regional pacing — 18 October 2026

Installed the 0.6.2-dev region update: header destination/code and target beside
the game preview; PAL 20,000 us (50 fps), NTSC 16,689 us (59.92 fps). The standard
and supplemental FX players share that output period with audio generation.
Removed two-frame host lookahead; small jitter is corrected on the timeline,
stalls over one frame rebase. ROM/state formats and firmware unchanged.

Chaos Engine header 0x02 is PAL; previous build already detected it correctly
at about 50.32 fps. No 60-fps PAL misclassification was reproduced. Original
strict-per-frame experiment was rejected because it accumulated timer jitter.
Final physical checks: Chaos Engine 600 frames fullscreen and windowed; SMW
NTSC 600 fullscreen; supplemental FX player 300 PAL standard-cartridge frames.
All completed audio/display delivery, cache/register restoration and release.
Gap counters 5/1/1/0; do not claim gap-free playback or infer steady FPS from
startup-inclusive timings. Both relocated ARM players pass regional PCM/state
checks, and standard presentation NEON/fallback checks pass.

Production Library.cfg remained byte-identical; previous launcher and players
are in Rollback-region-1018. ROMs and saves were not replaced. UI physically
verified PAL/Europe/0x02/50 and NTSC/USA-Canada/0x01/59.92 beside preview.
Development package: artifacts/development/region-20261018/ZZSNES-0.6.2-dev-region.zip.
Tagged beta unchanged. See docs/region-pacing.md and recorded checks.

- ZZSNES: 248,636 bytes, SHA256 `e64154aac5c1b9fa968ecb25940b36d27c75f3a3d5bcf68530d3863d23cfe246`.

- ZZSnes-ui: 1,007,836 bytes, SHA256 `24b01d66e0c4e891f360d52ad3d950da6188fae239750c4e84f007d1b96234ef`.

- ZZSnes-FX: 1,038,980 bytes, SHA256 `200520e995c74e11991a5f54a739fef3b0193336186a797d146769df82e12451`.


## Scalable launcher — 19 October 2026

Installed ZZSNES 0.6.3-dev, 256396 bytes, SHA256
`12e2160971ccf1ab3bc4d621daf1985c88247632da969009182d872315a104c2`. Previous launcher and Library.cfg retained in
Rollback-layout-1019 inside the existing emulator drawer. Config checksums match
before/after replacement and startup. Players, ROMs, saves and firmware unchanged.
Launcher reopened; no Core1 player active.

All seven pages, scroll bounds, loading cards and actual window resizes passed
with 640×480 / 800×600 / 1024×768 budgets on the existing physical desktop.
No actual Workbench resolution change. Initial remembered-size regression fixed
by first-open clamp and retested larger-to-smaller on both launchers.
Sources: development/scalable-launcher-20261019. Artifacts, screenshots,
layout logs and complete development ZIP: artifacts/development/scalable-launcher-20261019.
Published beta tags unchanged. See docs/scalable-launcher.md.


## Duplicate-scan progress — 19 October 2026

Installed launcher-only follow-up in SD032G:Emulator/ZZSNES; same development
version. Source overlay now includes library_manager.h. Rollback-scan1019 holds
previous executable/settings. Live Library.cfg preserved; launchers reopened.
Progress panel 310x122 passed a compact 640x480 budget test on the current
Workbench, filename-before-read, cancellation/restart and cleanup. SNES ZIPs
read successfully; NES probe exercised unreadable handling. No actual mode change
or game execution. See artifacts/development/duplicate-splash-20261019.
SHA256 21bae9d7b25675763808f306764bb4bfc105d2c50497b56387fc257c4e78b952; 259152 bytes. Published packages unchanged.


## 0.6.5 Beta distribution — 19 October 2026

Packaged the recorded 0.6.5-dev executables without changes, with the full offline
amipkg installer and manual ZIP. README/features/specifications and user guide
now describe the current build. Dependency helper checks MUI/P96/AHI/ZZ9000 and
closed launcher/Core1 ownership; no automatic system-library or firmware changes.
Signed archive/member/executable checks passed; see docs/release-validation.md.
No hardware install or launch was performed during this packaging task. Existing
installed state is unchanged. Source and release assets are prepared for GitHub.

## Controlled scheduling follow-up — 29 October 2026

All 16 fixed-presentation console tests pass (660 frames each, 60 warmup/600
measured, ABBA order per console/mode). No repeatable earlier-audio advantage;
keep original defaults. Earlier VERIFY/snapshot-heavy elapsed times were not
normal-play performance. See fixed-presentation.md and its raw records.
No installed player, ROM, save, firmware or saved display preference changed.
The previously reported NES freeze remains unexplained.

## Fullscreen ACK polling — 29 October 2026

Optional --ack-poll-us 250 reduces pending ACK reads by about 90%, but the
counter-free NES/SNES pairs show no useful frame-rate or audio gain. Release
defaults stay unchanged. Existing lock/ACK/timeout/reset rules remain intact.
Twenty physical runs complete cleanly; 16 accepted comparison logs are archived
(the first four NES profiling logs were overwritten by a harness naming error,
then repeated). Native actual-host mocks pass retirement and cancellation cases.
See ack-polling.md for phase/blocking details and the next conversion-overlap
investigation. Private SD test drawer removed; bridge up, Core1 idle, saved
screenmode CRC 9C80FBC5 unchanged. Installed players and user data untouched.

## Pixel conversion overlap — 29 October 2026

Added isolated --presentation-test serial/overlap builds. Old PAN ACKs retain a
render pin; after conversion the host drains, unlocks for input, then relocks and
rejects relocation before queuing the next flip. PCM stays before PRESENT, with
full-ring waits still unlocked. Original ARM image/MMU/audio/ACK contracts remain.

Native fault/lock/audio and existing pixel/SIMD checks pass; both fresh full builds
pass. Two 120-frame hardware readback runs, eight 660-frame ABBA timing runs and
two readiness-gated UI lifecycle checks pass. Two earlier NES UI attempts sent
input too soon but exited cleanly; logs retained. 14 physical runs total.
Mean 600-frame time is 2.64% longer NES / 1.46% longer SNES. No promotion.
See conversion-overlap.md and its raw records; late audio links remain nonzero.
Installed players/releases unchanged. Private test drawer removed; Core1 idle,
bridge alive, saved screenmode CRC 9C80FBC5 unchanged. Earlier NES freeze remains
unexplained. Local MCP remains running.

## AHI servicing and bitmap locks — 29 October 2026

Added --host-service-test profile/batch4, requiring --presentation-test serial
and the register-experiment build. Histogram costs are elapsed calls, not task
CPU usage; do not add overlapping worker/main-task intervals. Mean per 600
frames: NES SendIO 1896 ms, lock/unlock 643 ms, worker copy 51 ms; SNES 1652/465/81.
Six profiling runs, four accepted (initial SNES copy instrumentation missed the
stereo expression, then was corrected and repeated).

Read-only AHI discovery: ENV unit 0 mode 0002000c = Paula Fast 8-bit mono at
8000 Hz. Music unit 255 mode cafe0001 = ZZ9000AX 16-bit stereo at 32000 Hz. Both
players open device unit 0; their input PCM remains NES 32000 mono/SNES 32040 stereo.
No global preferences changed. Next candidate: per-app AX output backend, with
unit 0 fallback; not implemented or benchmarked in this round.

Four-frame batching (six-frame prebuffer, NES 8 KiB / SNES 16 KiB AHI buffers) passes
actual-worker sanitizer tests including state/short flushes. Eight ABBA runs
show mean frame time +1.07% NES/+0.57% SNES; no default promotion. Both candidates
pass readiness-gated pause/window/fullscreen/quit checks. All 16 runs finish PCM,
restore state and release owned memory. Fresh full builds and input equivalence
checks pass. See host-service-profiling.md and raw records.

Removed SD032G:Dev/ZZCost1029; Core1 idle, bridge alive, MCP left running. Saved
screenmode CRC 9C80FBC5 and live AHI preferences CRC 725CE7DB unchanged. Installed
players/releases and ROM/save libraries untouched. Earlier NES freeze unresolved.

## Per-application AX audio — 29 October 2026

Added isolated --ax-audio-test, requiring --presentation-test serial and the
register experiment, incompatible with host-service/batch4/earlier-audio/ACK
variants. Low-level AHI mode discovery selects registered ZZ9000AX16-bit stereo;
allocation failure uses original unit0. No global prefs changes. Same source PCM
and 3-frame batches, but three immutable dynamic buffers plus silence; IRQ hook
only retires/schedules/signals. Bounded indices, worker-only copies and synchronous
controller teardown before memory/signal release. SNES feedback adjusts to active
backend capacity. Release players and installed applications stay unchanged.

Native queue/actual-worker/API-adapter sanitizer tests pass, including fault and
state/short-drain cases. Four silent physical probes (initial two-buffer then
improved three-buffer, mono/stereo) complete96000frames each. Two exploratory
120-frame runs pass; final code is tested in eight matched660-frame ABBA runs
and two save/load/pause/window/fullscreen/quit lifecycles. All12 player runs complete
PCM and restore/release owned ARM resources. Earlier NES freeze remains unresolved.

Mean600-frame time: NES10.492331->10.1625435s, FPS57.1846->59.0403 (+3.245%);
SNES10.6325635->10.1691615s, FPS56.4304->59.0019 (+4.557%). This changes output
configuration AND scheduling; do not attribute all gain to one component or sum
with previous results. Short tests, no listening/latency or long-run-quality claim.
AX silence schedules NES14/16 and SNES8/13 include startup/end; incomparable to
unit0 late-link counts. Normal release defaults unchanged, no package promotion.

Fresh full builds pass and match host/backend and recorded ARM/MMU inputs; current
native/model checks pass after restoring LLVM PATH. See docs/ax-audio.md and raw
records. Private SD032G:Dev/ZZAX1029 removed; Core1 idle, bridge alive, live AHI
CRC725CE7DB and saved screenmodeCRC9C80FBC5 unchanged. Firmware, startup, installed
players, libraries/saves and global preferences untouched. Local MCP left running.
Next gate: listened longer sessions and comparison against unit0 already set toAX.

## Single-core raster profiling — 29 October 2026

Added isolated `--release-ax --ppu-test baseline/profile/fixed/sprite/ppu/all`
builds and `make test-ppu`. Corrected 0.7.4 is the baseline; its ARM payload
matches the baseline experiment byte-for-byte. Normal release builds stay unchanged.
Sprite changes reuse horizontal setup; fixed-colour changes specialise full
addition/subtraction; PPU changes reuse sprite renderer selection and avoid
ineffective clip invalidations while retaining register-write rendering flushes.

Sanitizer comparisons pass 8,192 PPU writes and 2,048 sprite cases per variant,
plus 3,600 video/stereo-PCM frames each for Stunt Race FX, Super Mario World,
Star Fox 2 and Doom. Native core, expanded cartridge/options and Super FX
colour/state regressions pass. Combined ARM output matches 30 resumed frames at
two model bases for three games; individual variants also match the race state.

25 physical 660-frame runs complete with matching sampled core hashes, full PCM
retirement, zero flip faults and successful register/MMU/cache-witness restoration.
Combined ARM core time changes: Stunt Race FX +0.04%, SMW +0.94%, Star Fox 2 +0.17%
(positive is slower). PPU-only Star Fox 2 repeats about 0.54% less core time;
no general or displayed-FPS gain is established. AX scheduled silence remains;
these were not listening tests. Keep candidates opt-in, no release promotion.
See docs/ppu-profiling.md and amiga/records/2026-10-29/ppu.

Removed SD032G:Dev/ZZPPU1029. Core1 idle, bridge alive. Installed launcher/player
remain 0.7.4-dev; live AHI CRC725CE7DB and saved screenmode CRC9C80FBC5 unchanged.
Libraries, saves, firmware and startup untouched. Model Star Fox 2 checkpoint
creation needed a larger bounded instruction budget; this was not a hardware fault.

## Isolated timed Super FX — 29 October 2026

Added `--release-ax --timed-superfx-experiment`, matching 0.7.5-exp launcher and
players in `.context/timed-superfx-build`. Display → Emulation → Super FX selects
Legacy (default) / Timed (experimental); persists globally/per game. Separate
opcode tables keep per-instruction timing accounting out of Legacy. Timed uses
nominal 1364 master clocks per scanline, instruction/cache costs and overrun debt;
GO/R15 writes no longer grant extra slices. FX3 keeps its old bounded path.
Option bit23 and reserved v3 header bytes72–83 save timing mode/debt/cache tags.
Older players can resume Legacy candidate states but reject Timed states.

Native sanitizer fixtures pass. Four games ×3600 video/PCM frames match baseline
in Legacy; all four also complete Timed runs and 60-frame save/load replay.
A9 model checks at two bases pass for Stunt, Star Fox2 and SMW, including Legacy
state compatibility with the prior player and fresh-instance Timed replay.
Physical tests: Stunt Legacy + Timed, SF2 Timed and SMW control, 660 frames each;
all PCM delivered, no flip faults, full register/MMU/cache/memory teardown.
Physical/model first timed frame hashes match. Real compact MUI probe passes
seven pages, resizing, per-game Timed save/reload/reset and Legacy defaults.
See docs/timed-superfx.md and amiga/records/2026-10-29/timed-superfx.

No visual/listening acceptance or FPS improvement claimed. Timing is scanline
approximate, not exact bus arbitration. No clock multiplier yet. Installed and
published beta stays 0.7.4; temporary SD032G:Dev/ZZTimedFX1029 removed. Core1 idle,
bridge alive, live AHI and saved screenmode checksums unchanged. Retain private
local ROM/checkpoint inputs for reproduction; no commercial data committed.

## Paula audio routing fix — 29 October 2026

ZZSNES 0.7.6-dev restores configured AHI unit 0 (Paula on this machine).
Automatic AX routing caused silence at the connected RCA output. ARM payload
unchanged; native generated-worker tests and 180-frame physical routing/cleanup
check pass. Installed in SD032G:Emulator/ZZSNES. ROMs/saves/settings and global
AHI unchanged. Listening confirmation pending. Source build flag remains
`--release-ax` for compatibility; only `--ax-audio-test` selects AX directly.
See amiga/records/2026-10-29/paula-routing. Published release unchanged.

## Audio scheduling and integer windows — 29 October 2026

Installed ZZSNES 0.7.7-dev in SD032G:Emulator/ZZSNES, matching launcher/player hashes
in docs/release-build.json. Older executable siblings retained as .pre-window;
prior .before-paula backups retained too. Library/Controls/Session checksums
unchanged. Live AHI CRC725CE7DB, saved screenmode CRC9C80FBC5 unchanged. Existing
open launchers still need reopening to use the new display choices.

Configured AHI unit 0 remains the output (Paula here). Batch-ready notification,
NES six-frame startup prebuffer and SNES short-stall recovery reduce late links
in matched 1x runs (NES14->7, SNES94->16 over two1800-frame runs per variant).
Listening confirmation remains pending. New 2x/3x windows render on ARM into
owned P96 bitmaps; no repeated blit when a picture is omitted. Larger windows
use bounded presentation omission (2x up to3,3x up to5), never skip CPU/APU work.
Final600-frame normal-detail 2x/3x runs on both emulators have zero late links.
No general FPS/audio-quality guarantee. Pause/snapshot/save/load/3x-fullscreen-3x
and clean teardown pass. Native sanitizers, relocated pixel/guard/cancellation
checks, four physical VERIFY frames per size and compact MUI checks pass.

SNES hires3 initially exceeded50ms PRESENT deadline. Coordinate caching outside
the pixel loop now passes all relocated pixel checks and360physical frames with
capture/cleanup, but still81late audio links: not audio-qualified. Keep normal
detail for smooth3x audio. Normalize hires/window captures once; saved pixels
match native snapshot tests. See docs/audio-window.md and raw records/actions.

Chrono Trigger horizontal tear is reported in fullscreen with core options0;
new window scaling is not active. On/off FPGA scanline1800-frame comparisons
finish with zero late links, clean first-frame verification and restoration.
No visible tear-free confirmation. Firmware PAN ACK is not a physical scanout
fence. Earlier blanking-gate variants timed out and remain withdrawn; no firmware
or Workbench mode change. See ZZSNES docs/chrono-trigger-display.md. Published
release assets remain unchanged; these are installed development builds.

## Output quality release — 30 October 2026

Installed ZZSNES 0.7.8-dev through the signed offline installer in
SD032G:Emulator/ZZSNES. Release tag v0.7.8-beta; source/build hashes and asset
checksums are in docs/release-build.json and docs/release-validation.md.
Same-disk executable/icon rollback copies use .pre-quality; previous backups
remain. Original library/session data and ROMs/saves are unchanged. Launcher
open/quit creates Audio.cfg with Auto (0); other absent optional settings stay
absent. Both installed launchers were closed normally after checking them.

Auto detects configured Paula unit 0 and requests per-app uncalibrated 14-bit
stereo at 22.05 kHz (actual 22030 here). Configured AHI, Paula 28 kHz and explicit
AX are selectable in Display. Nine-frame prime, twelve producer slots, three
immutable callback buffers; source PCM unchanged. Capture drains at an idle,
unlocked frame boundary and re-primes: a deliberate pause, not continuous sound.

Native/relocated pixel tests and physical PAL/NTSC/output/window/lifecycle runs
are recorded in amiga/records/2026-10-30/output-quality. Zero starvation in
steady comparison runs does not establish listening acceptance; pause/switch
stress includes shortages. See docs/output-quality.md for upstream comparisons.
SNES preserves all 224/239 rows and corrects high-detail row alignment; the exact
Chrono Trigger scrolling scene still needs a visual check. Heavy Stunt Race FX
race audio remains below real time with the tested frameskip choices.

Global AHI CRC725CE7DB and saved screenmode CRC9C80FBC5 are unchanged. Core1 is
idle and the bridge responds. An early standalone AHI Probe failed before device
open and was suspended; corrected query ordering is tested. Reboot once before
normal use to clear the suspended Probe. Private SD032G:Dev/ZZQuality1030 staging
is retained until that reboot; do not treat it as an installed app or publish its
ROM/state contents. No firmware or startup changes.

## Release packaging — 30 October 2026

ZZSNES 0.7.8 Beta packages refreshed with ZIP, signed offline amipkg installer,
build receipt and SHA256SUMS. See docs/release-validation.md. No additional
hardware changes during packaging. Documentation-only refresh; all executables remain byte-identical.

## Controller candidate — 30 October 2026

Installed matching 0.7.9-dev launcher, ZZSnes-ui and ZZSnes-FX in
SD032G:Emulator/ZZSNES. Original 0.7.8 executables remain as .pre-controller
rollback copies. Library.cfg, Session.cfg, Controls.cfg and Audio.cfg checksums
are unchanged. An absent Controller.cfg selects the existing Amiga/CD32 path;
select Auto on Controllers to enable SN30 USB / Mega Drive fallback.

The ARM image, mapping probe and relocation table are byte-identical to 0.7.8.
Build hashes and native/physical evidence are under
amiga/records/2026-10-30/controllers. Published 0.7.8 packages are unchanged.
Read docs/controllers.md for mappings and the experimental validation status.

The Bluetooth-model SN30 Pro is not attached. Poseidon is present; a USB-only
absence probe returned no input and released its resources. Seven-page MUI
layout and source selectors pass at a 640×480 budget. Actual USB reports,
hotplug and the passive 5/7-adapter Mega Drive pad remain untested on hardware.
ZZUAE remains open; no gameport polling, Core1 session, global configuration,
firmware or startup change was performed. Bridge responds. Private test drawer
SD032G:Dev/ZZPads1030 contains only diagnostic/candidate executables and logs.

## USB/CD32 source — 30 October 2026

Installed matching 0.7.10-dev launcher and both players in SD032G:Emulator/ZZSNES.
New source 4, USB / CD32 (Poseidon), shares the ZZNES lowlevel.library input route;
source 3 remains native Amiga/CD32, sources 0–2 retain their meanings. Mapping
controls and library navigation work in both lowlevel modes. No device claims
or direct Sega polling in USB/CD32 mode. Existing settings/checksums unchanged.
Choose Controllers → USB / CD32 (Poseidon), then Save settings.

Player/decoder/transport sanitizer and 20,000-entry library tests pass. Physical
640x480 MUI probe passes five source choices, seven pages and resizing without
input polling. Both players retain the exact recorded 0.7.8 ARM payload.
ZZNES USB CD32 and Sega success is user-reported; ZZSNES button testing pending.
Rollback binaries: .pre-usb-cd32. Evidence/hashes: amiga/records/2026-10-30/usb-cd32
in the standalone repository. ZZUAE left open; no Core1 test or global settings
change. Published v0.7.8-beta package remains unchanged.

## Audio investigation — 30 October 2026

0.7.11-dev built, not installed/released. AX source/device clock separated; startup
callback check falls back to configured AHI. Isolated Chrono 600-frame fallback
passes; standalone AX produces no callbacks in this session. Paula 1200-frame
run passes counters; remaining crackling is not resolved. Bridge disconnected
during the final 3000-frame run; do not count it as a pass. Cold-boot AX and
listening checks pending. No global audio/firmware changes. Exact ARM payload
preserved. See docs/audio-crackle.md and amiga/records/2026-10-30/audio-crackle.
Private work: parent .context/amiga/audio-crackle-1030; SD032G:Dev/ZZCrackle.
Installed application versions unchanged.


Audio follow-up: reboot restored AX. Both emulators completed 3000 frames on
AX and Paula with clean teardown. HiFi 22 kHz substantially improved Chrono
but did not eliminate NES Super Mario World/Contra title noise. User approved
Paula 4.33 comparison: installed with verified 4.23 backup and rollback script;
reboot completed and resident 4.33 confirmed. AHI/AX versions and ENV/ENVARC
preferences unchanged. Chrono popping then reported absent, some tones off;
NES popping persists and is audible in raw pre-AHI PCM played on the Mac.
Isolated NES quality 0/1 core tests are underway; HQ save-state integration
is still required before promotion. App candidates
0.8.8/0.7.11 remain private, not installed or released. See audio-crackle.md.

NES quality-1 test: cleaner by listening, but 3000 frames/60.567 s and
474 audio starvations. Clean restoration/free; not accepted for release.
Core1 returned; next profile HQ filter and integrate state history.


## ZZSNES 0.7.11 audio publication — 30 October 2026

Installed matching ZZSNES, ZZSnes-ui and ZZSnes-FX in SD032G:Emulator/ZZSNES
using the signed offline installer. Backup verified at SD032G:Dev/SnesPre0711.
Library.cfg, Library.bak, Session.cfg, Audio.cfg, Controls.cfg and Controller.cfg
CRCs preserved. No global AHI/firmware/ROM/state changes.

Generated core/mmu_plan.h now maps all pages intersecting PCM +0x170000..+0x171000
as normal inner/outer noncacheable, shareable, XN. Core buffers remain cached.
This is the actual compiled core header, not the unused player copy. Release
build rejects historical ARM reuse. Standard/FX players are identical;
all products 0.7.11-dev. SNES synthesis/state format unchanged.

Chrono600 stereo capture: 641658 individual samples. Before mapping fix46129
samples differ from the exact ARM reference;46101 match the preceding frame.
After fix every sample matches. Both runs zero starvation and clean lifecycle.
The earlier source-core diagnosis was based on a post-transfer recording.
No specific silicon erratum or FPS improvement is claimed.

Release player: Chrono1800 Paula fullscreen paused save/load +120fresh resume;
SMW1800 AX32k 2x window +120older v3 state Paula. All PCM completed,zero starvation,
clean registers/MMU/cache witnesses and memory release. Fresh relocated ARM
state replay and native/core/worker/controller/layout/installer checks pass.
Listening confirmation on the new SNES build remains pending.

Private captures/hardware staging: parent .context/amiga/snes-audio-1030 and
SD032G:Dev/SnesAudio011. First uncompressed4MiB staging checksum timed out;
bridge remained responsive, ZIP retry verified. Rebuilt reference ELF used;
stale ELF left from historical host-only builds was correctly rejected.
Source/report: scripts/prepare_audio_publication.py, docs/arm-audio-publication.md,
development/audio-publication-20261030, amiga/records/2026-10-30/audio-publication.
Player SHA25686c38fd75ce8582f09085af9d5b043b16254551a2ea229e89229642fe6996ac5;
launcher SHA2569e12e7638345d913646d82790cf527544e72bd0f1d31379dd86772ac6c8cc957.

## Star Fox 2 audio follow-up — 30 October 2026

User confirmed 0.7.11 works well generally, but Star Fox 2 stutters at Normal;
Maximum was tried afterward and is not the original cause. Private tests under
SD032G:Dev/ZZCrackle reproduce deadline misses at Normal. Standard and explicit
Paula backends both starve; automatic frameskip helps elapsed time but does not
eliminate gaps. Timed Super FX rebuilt with current audio mapping passes native
and relocated model/state checks but is slower in this physical boot sequence;
it is not promoted. Installed executables and all saved settings remain unchanged.

Star Fox 2 Normal600 pre-AHI PCM matches the exact ARM model:641658 individual
samples,zero mismatches. Delivery starvation remains. This is not an original
SNES accuracy comparison. See standalone docs/starfox2-audio.md and
amiga/records/2026-10-30/starfox2-audio. Private harness/results in parent
.context/amiga/starfox-audio-1030; no commercial ROM/audio capture committed.

Star Fox 2 threshold50 test:1200frames/24.549s,194starvations,1013pictures skipped;
not accepted as a fix/default. All seven physical runs including PCM capture
completed cleanly; postflight bridge responsive and Core1 idle. No install or
settings changes, no new release. Report/raw logs retained locally.

## Star Fox 2 stage profiling and tile rendering — 30 October 2026

Opt-in --release-ax --core-profile measures read-only A9 timer boundaries:
1200 cold Normal/Paula frames: GSU31.78%, PPU39.22%, PCM mixer1.73%, rest27.27%.
Profiling source/scripts, native fixtures and opt-in --ppu-test row/clip/rows
added in standalone ZZSNES. Default release and installed0.7.11 unchanged.

Row ordinary-tile snapshots: checkpoint660 ABAB mean core9.759962s ->9.266535s,
5.06% reduction. Clip span candidate: cold1200 core25.759/25.761s,2.22% saving.
Combined rows bypasses clipping for full tiles (96.94% of sampled opening calls):
cold1200 repeat core25.482074/25.481647s vs26.346503s release,3.28% less.
Checkpoint660 combined core9.202805s vsbaseline mean9.759962s,5.71% less (one run).
All candidates still audio-starve; no sound-fix or general FPS claim. Normal
opening combined core21.23ms/frame remains over16.69ms NTSC before host costs.

Combined passes ASan/UBSan raster/depth fixtures,3600 video/stereo-PCM frames each
StarFox2/StuntRaceFX/SMW, and60 checkpoint frames each at two ARM relocations.
Physical PCM retirement, registers/MMU/cache witnesses and memory release clean.
Postflight bridge responsive,Core1 idle; saved settings and firmware unchanged.
No production promotion, new release or push. See standalone docs/starfox2-audio.md,
amiga/records/2026-10-30/starfox2-profile. Private hardware harness SD032G:Dev/ZZCrackle;
local logs parent .context/amiga/starfox-profile-1030. PinnedGCC15.3.1 used.

Separate graphics follow-up: portable C SWAP_DWORD returns value but clipped HFlip
call sites discard it. Preserve inherited flipped partial-span output in these
cost-only experiments; do not silently change graphics. Next profiling targets:
DrawBackgroundOffset and GSU fx_run dispatch/register/memory helpers.

## Super FX audio upstream review — 30 October 2026

Read-only review of pinned current Snes9x, Snes9x GX, Snes9x-Z and MesenCE.
See docs/superfx-audio-upstream-review.md and source-hash manifests under
amiga/records/2026-10-30/fx-audio-review. Local source snapshots in parent
.context/amiga/fx-audio-review-1030. No physical tests or deployment this review.
Modern cores bound GSU work and synchronize SPC/DSP to guest clocks; GX uses
prefilled DMA ring plus hysteretic +/-0.5% resampling. Existing Timed GSU already
derives from the reviewed Snes9x revision and was slower physically. MesenCE
still submits collected PCM at frame end; frame-end submission alone is not a bug.
Potential next isolated experiment: inexpensive bounded GSU instruction budget,
with guest timing/IRQ/handshake/state checks. Queue drift correction follows
throughput improvements; incremental PCM needs synthesis chronology changes.

## 2026-10-30 — compact launcher installed

Launcher-only update at `SD032G:Emulator/ZZSNES/ZZSNES`; 329008 bytes,
MD5 `93a3e0166923b854873605854c84b0d1`. Rollback `SD032G:Dev/UI1030SNES/Before-compact/ZZSNES`.
Current player/version unchanged. `prepare_compact_ui.py` is called by
prepare_audio_window, so launcher/full builds include this UI.
Sound replaces Disks; ROM Manager owns import. Remove header logo, filters,
sidebar scrollbar and duplicate resume buttons. Smaller MUI fonts match ZZUAE,
1100px screen-bounded default, live settings summary and RAM-only activity log.
[Details](compact-interface.md); [checks](../amiga/records/2026-10-30/compact-ui/README.md).
No release, commit or push performed for this interface update.

### Narrower launcher follow-up

Default width reduced from1100 to900 pixels (height500), as requested.
640×480 screen fitting unchanged; users can still resize the window.
Both launcher builds and native layout checks pass.
Installed and reopened at900×500; MD5 `60d272dcda077499c8139e836ddcda4e`.
Backup `SD032G:Dev/UI1030SNES/Before-narrow/ZZSNES`; settings/player checksums preserved.

## 2026-11-11 — renderer/GSU optimisation investigation

Installed release players and user settings unchanged; physical tests used private
SD032G:Dev/ZZCrackle and SD032G:Dev/R11Chrono drawers. Postflight checks confirm
both NES/SNES player CRCs match release builds, bridge responds and Core1 is free.
No firmware, global AHI or startup changes; no release or GitHub push.

Rows renderer: repeated Star Fox 2 checkpoint ABBA comparison, 660 frames/run,
Paula, window scale2, scanlines2, core0. Mean ARM core time 9.7596935s ->
9.202514s (5.709% less). Starvation 129–130 ->106–108, still present.
Chrono Trigger 1200-frame opening: 9.207992s ->9.207110s, no material gain;
zero starvation and clean teardown in both builds.

New --gsu-counter-test is opt-in and requires --release-ax. Keeps legacy GSU
budget in a local ARM register, preserving STOP and exhausted-budget state.
Rows/counter/counter/rows hardware: 9.2032895s ->9.184053s mean core time
(0.209% less than rows). Small result, not an audible fix or general FPS claim.
All four runs complete 352913 PCM frames and clean display/register/MMU/cache
restoration and memory release. Do not promote by default yet.

Native renderer comparisons cover six additional games for1200 frames; GSU
video/PCM/state comparisons cover Star Fox2, Stunt RaceFX and Doom for3600frames.
33280 budget/STOP boundary cases pass. Relocated ARM video/PCM/GSU state matches
30frames for StarFox2 and Stunt at two addresses. Native suite/verify pass.

Chrono monitoring suffered intermittent PORTS timeouts; fresh read-only checks
recovered completed logs and proved cleanup before another launch. No forced
stop or reboot. Earlier malformed ZIP/tag/save-path setup attempts excluded.
Builds: .context/ppu-rows-build and .context/ppu-rows-build-gsu-counter.

See [report](renderer-gsu-review.md) and [records](../amiga/records/2026-11-11/renderer-gsu/README.md).

## 2026-11-11 — ZZ8-Bit launcher styling

Both console launchers now use six top tabs, the supplied ZZ8-Bit [i] About
icon, light grey panels, narrow selectors, blue active tabs and a red Launch
button. Search stays over the library; preview/settings sit at the right.
Details expands/collapses the bounded activity history. Full and launcher-only
builds use prepare_console_style.py after the compact UI overlay. ImageMagick
packs the About icon at build time; the bitmap is embedded in the launcher.

Native layout checks and both physical seven-page MUI probes pass. Includes
640x480 layout budget and 480/608/768x360 resizing, selectors and Details.
Workbench mode unchanged. MUI ShowMe getter remained 1 while hidden; the probe
instead checks that expanding reduces page height and collapsing restores it.

Installed launcher-only builds under SD032G:Emulator/ZZNES and ZZSNES; rollback
copies in SD032G:Dev/UI1111NES/Before-ZZ8-style and UI1111SNES/Before-ZZ8-style.
Player/config checksums unchanged. Release player optimisations remain separate.
No new GitHub publication or release. See docs/compact-interface.md and
amiga/records/2026-11-11/zz8-interface for source/build/hardware evidence.

### Narrower Games panel

Follow-up: reduce the normal window width from 900 to 780 pixels, preserving
compact-screen font selection. Games now uses a virtual group directly rather
than an outer Scrollgroup; the ROM list and settings list retain their own
scrollbars. Longer configuration pages still scroll. The [i] icon remains.
Native layout tests and both seven-page hardware probes pass, including the
640x480 budget and 480/608/768x360 resizing. Launcher-only deployment; no player,
ROM or saved-settings changes.

## 2026-11-15 — current firmware regression

Additional SNES candidate hardware and state checks are recorded in
[the 15 November report](../amiga/records/2026-11-15/README.md).
XX19d-RIX/XACP1.8; installed players and settings unchanged. No listening claim.

Follow-up: the private candidate passed 6,000 frames with save/load, snapshot,
window/fullscreen transitions and a 120-frame fresh-process state resume.
See the report's `lifecycle/` directory. F10 exit is not established: an
unattended focus check failed on NES, and a delayed-activation experiment was
not retained. Installed players, defaults and releases remain unchanged.

## 0.7.13 candidate integration — 2026-11-25

Only NES/SNES work is active. The normal release build now includes the changes
in [candidate notes](candidate-0.7.13.md); exact local/native/ARM checks are in
[validation](validation/release-0.7.13/README.md). Public/installed versions are
unchanged. Signed AmiPkg candidates are staged privately, not published.

The physical Stunt Race FX run lost bridge responses during a screenshot request.
The shared gateway is paused; cleanup is unverified and the existing lease is
retained. Do not launch another Core1 test until the target is inspected and
idle is verified. No clock, firmware or other emulator changes were made.
