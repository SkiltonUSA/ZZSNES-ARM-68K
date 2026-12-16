# ZZSNES — 1.0.2 Beta

<!-- current-release -->

<img src="docs/screenshots/logo.png" width="160" alt="ZZSNES logo">

Play Super NES games on an Amiga with a ZZ9000. The native Workbench launcher
manages your library and the Cortex-A9 runs PocketSNES / Snes9x2002 through
[Xanxi’s XACP platform](https://github.com/Xanxi-Amiga/XACP-ZZ9000).

**1.0.2 Beta** brings ZZUAE’s sidebar and activity log to the library.
Searches reuse the title order while you type. In a 20,000-entry host test,
60 searches used 33% less CPU time. Previews draw adjacent pixels of
the same colour together.
The 0.7.13 player build and existing save formats are unchanged.

[Changes](CHANGELOG.md) · [Release notes](docs/release-notes.md) · [Launcher checks](docs/sidebar-validation.md)

![ZZSNES Games page on Workbench](docs/screenshots/sidebar-102.png)

## Installation

1. [Download the 1.0.2 Beta AmiPkg](https://github.com/SkiltonUSA/ZZSNES-ARM-68K/releases/download/v1.0.2-beta/ZZSNES-1.0.2-beta-amipkg.lha) and extract `ZZSNES-1.0.2-beta-amipkg.lha`. [Release notes and checksums](https://github.com/SkiltonUSA/ZZSNES-ARM-68K/releases/tag/v1.0.2-beta)
2. Open the extracted drawer and double-click **Install**. Choose a writable destination. Keep the [Support folders](docs/installation-layout.md) together.
3. Open **ZZSNES**. Choose **Add** for a game or **ROM Manager → Import ROMs** for a folder. Select a game and click **Launch**.

The offline installer checks dependencies, preserves settings and saves,
and adds missing scanline tools. Supply your own ROMs, firmware and system
libraries. See the [installer guide](docs/package-manager.md) for upgrades.

## Using the library

- **Games** shows the library, preview and current settings. Type to search, or focus the list and press a letter to jump to a title.
- **ROM Manager** imports folders, removes duplicate entries and backs up saves. **Delete** on Games asks for confirmation before removing the ROM or entire ZIP, its saves and its snapshot.
- **Display**, **Sound** and **Controllers** configure playback. Use **Save settings** under the sidebar to keep changes.
- **Save states** shows slots for the selected game. **Settings** contains optional board clock controls. The **i** icon opens About.
- **Launch** and the last 200 activity messages stay accessible across pages. During play, use **F5** to save, **F8** to restore, **F7** for scanlines, **F9** for a screenshot and **Alt+Return** for window or fullscreen.

## Requirements

- Zorro III Amiga, ZZ9000 with compatible XACP firmware and 96 MiB of allocatable board memory, plus display and AmigaOS allocations.
- AmigaOS 3.x, 68020 instruction support, MUI 3.8+, Picasso96 API v2+ and AHI v4+ with a configured unit 0.
- A writable drawer, `C:lha` and `C:IconX`. Run one Core1 application at a time. A TF4060 is optional.

## Features

- Load .sfc, .smc and single-ROM ZIP archives directly.
- Search above the game list, captured artwork, Add, Rename and confirmed Delete.
- Scan a selected folder, SD card or USB drive once to import ROMs.
- No fixed library-entry cap. Tested with 20,000 entries.
- ROM Manager supports bulk import, duplicate cleanup with cancellation and verified backups to disk or USB. Duplicate cleanup keeps ROM files and saves.
- Fullscreen or 1×/2×/3× Workbench windows, with **Alt+Return** switching during play.
- **F7** changes scanlines. Fullscreen uses Xanxi FPGA effects and windows use Soft software filtering.
- Optional FPS overlay, aspect correction, border artwork, overscan masks and **F9** screenshots.
- Choose Auto, configured AHI, Paula 14-bit at 22.05/28 kHz, or explicit ZZ9000AX. System preferences stay unchanged.
- Five save-state slots per game, with save, load, resume and delete.
- Joystick testing, [USB, CD32 and Mega Drive support](docs/controllers.md) and live board temperature.
- ROM region and target beside the preview: PAL **50 fps**, NTSC **59.92 fps** pacing.
- Save-state thumbnail previews and automatic SRAM battery-file persistence on clean exit.
- Per-game display, emulation, controller and cheat profiles.
- Fixed or automatic frameskip, adjustable audio low-pass filtering, transparency and emulated CPU timing settings.
- Two-player keyboard/gamepad mapping and up to 32 Game Genie / Pro Action Replay codes per game.
- Expanded SA-1, DSP-1, C4, S-DD1 and Super FX support. Experimental FX3 and 512-pixel high-resolution output.

## Specifications

| Component | Specification |
| --- | --- |
| Core | PocketSNES / Snes9x2002 — heavily modified for ARMv7 Cortex-A9, 32-bit, single core |
| Emulation processor | ZZ9000 Cortex-A9 / ARMv7-A, application-owned Core1 via XACP |
| Host processor | 68020 instruction set. AmigaOS, files, input, display coordination and AHI |
| Allocated ZZ9000 RAM | 96 MiB including a 32 MiB executable reserve, plus display and OS allocations |
| ROM formats | .sfc / .smc. Single-ROM .zip |
| Audio | 32,040 Hz stereo, selectable AHI/Paula/ZZ9000AX output |
| Display | Picasso96 fullscreen or Workbench window. Optional scaling, borders and FPS |
| Scanlines | Fullscreen FPGA Classic / Soft / Gradient. Windowed ARM Soft |
| ROM size | Up to 6 MiB. Above 4 MiB requires supported S-DD1 or ExHiROM mapping |
| Save states | Version 3 with expanded chip state. Version-2 standard states remain readable |


## Compatibility

Special-chip support varies by title. SA-1 and DSP-1 have game tests. C4 and
S-DD1 integration has synthetic regression coverage. FX3 and high-resolution
output remain experimental. Interlace uses bob/line doubling. No full-speed or
universal compatibility claim is made for these families.
[Expanded cartridges and validation](docs/expanded-cartridges.md) ·
[Profiles, SRAM, input and cheats](docs/additional-options.md).

Battery SRAM saves on **clean exit**, not periodically. New option-bearing states
require the new player. The second physical controller still needs gameplay
validation. Recorded functional tests include some audio gaps.

## Super FX compatibility

Super FX cartridge emulation runs on the ZZ9000 Cortex-A9. **0.7.4 Beta** fixed
Super FX RAM mapping, instruction execution, pixel transparency and colour-window
handling, correcting the missing geometry and distorted race colours in
**Stunt Race FX** without modifying the ROM.

The race, save/load and window/fullscreen switching were checked on the A4000TX.
Star Fox 2 and Doom also passed native save/load replay checks. Compatibility
varies by title. **FX3 remains experimental**.
[Fix details and validation](docs/stunt-race-fx.md).

An opt-in [Timed Super FX experiment](docs/timed-superfx.md) adds scanline
cycle budgets. Legacy remains the default. The timed variant is separate from the default beta.

![Stunt Race FX — corrected race graphics captured on the A4000TX](docs/screenshots/stunt-race-fixed.png)


## More games

320×240 gameplay captures from ZZSNES on the A4000TX/ZZ9000.

| Kirby Super Star | Star Fox — training | Axelay |
| --- | --- | --- |
| ![Kirby Super Star gameplay](docs/screenshots/games/kirby-super-star.png) | ![Star Fox training](docs/screenshots/games/star-fox.png) | ![Axelay first-stage gameplay](docs/screenshots/games/axelay.png) |


### PCM audio rate

Fresh installations default to **Paula 14-bit / 22.05 kHz** output. Higher-rate Paula and ZZ9000AX PCM options remain selectable in Sound. Existing saved output choices are retained. Native sound-chip synthesis and save-state formats are unchanged.

Settings includes ZZOverclock with 666.7 MHz or experimental 800 MHz. Standard-speed operation does not require the custom clock service. [Clock settings](docs/clock-settings.md).

## Documentation

- [User guide](docs/current-guide.md) and [offline installer](docs/package-manager.md)
- [Scanline setup](docs/scanline-install.txt) and [performance measurements](docs/development-overview.md)
- [Remaining work](docs/roadmap.md) and [release process](docs/release-process.md)

## Credits and source

Development used Codex assistance and Amiga-Bridge MCP. The launcher uses MUI.
Thanks to **Xanxi** for XACP and the FPGA scanline tools, and the **PocketSNES / Snes9x2002**
contributors for the emulation core. ZIP loading uses Mark Adler’s **puff** from
zlib. The offline installer uses **[amipkg](https://github.com/thomas-luebker/amipkg)**,
with the documented local fixes originally used by ZZDosBox.

The Snes9x core is non-commercial. Component licences, source pins and notices are included.
[Release build inputs](docs/installer-refresh-inputs.json) · [Third-party notices](THIRD_PARTY.md).
