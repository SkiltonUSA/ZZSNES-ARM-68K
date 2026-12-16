# Changelog

## 1.0.2 Beta

- Replace the top tabs with a keyboard-friendly sidebar, a separate About icon and a persistent activity log.
- Keep the selected title and Launch visible across pages. Group display options and fit the Games page to compact screens.
- Reuse a sorted index during searches and batch identical preview colours. [Tests and limits](docs/sidebar-validation.md).
- Retain the existing players, system requirements, ROM compatibility and save formats.

## 1.0.1 Beta

- Give media folders labelled, purpose-specific icons instead of reusing the launcher logo.
- Save an icons-only Workbench drawer with aligned icons and a useful window size.
- Paint launch feedback immediately in an Intuition window, with refresh handling.

- Organise settings, players, guides, licences, logs and installation records under `Support`.
- Keep the launcher, README, licence and media folders in the main drawer.
- Preserve media paths and existing saves during same-volume upgrades; refuse collisions.
- Retain the validated player binaries and ARM payloads unchanged.
- [Installation layout](docs/installation-layout.md).


## 1.0.0 Beta

- Versioned Beta launcher and signed offline AmiPkg release; validated emulation players are retained byte-for-byte and identified separately.
- Include current README, licence, credits, changelog and documented compatibility limits. Existing settings, games and saves are preserved.


## Unreleased — video and input validation

- Require explicit recorded builds for ARM scrolling/high-resolution fixtures.
  Extend coverage to 448/478-line sources, both-axis scrolling, 1×/2×/3× windows,
  pixel formats and two-player chord combinations. Production player unchanged.
  [Results and limits](docs/validation/video-input-extension/README.md).

## Unreleased — offset-background renderer experiment

- Add an isolated mode/tile-size-specialized offset renderer and native differential
  tests. Default builds and state formats are unchanged.
- Nine hardware runs: Star Fox 2 core time improves 1.69%; the valid Stunt Race FX
  comparison is 0.53% slower. Exclude one thumbnail-refresh run from timing. Audio
  starvation remains; keep this experimental rather than replacing the release.
- [Native, ARM replay and physical evidence](docs/validation/offset-renderer/README.md).

## Unreleased — Super FX fetch experiments

- Add isolated derived-mask and ordinary-GSU pipeline-loop build options.
  Default builds, installed players and save-state formats are unchanged.
- Exact native/ARM replay and FX3 boundary checks pass. Eight physical Star Fox 2
  runs complete cleanly; the mask is 2.36% slower, while the separate loop reduces
  core time by 0.66% but does not resolve audio starvation. Neither is promoted.
- [Build identities, measurements and limitations](docs/validation/gsu-fetch/README.md).

## Unreleased documentation corrections

- Reconcile current features and remaining work with release/validation records;
  distinguish completed, experimental and parked work. Historical test results
  retain their original build identities.
- Documentation only: no executable, installed configuration or release archive
  changed. Published archives retain the README snapshot at their release tag.

## 0.7.13 Beta

- Integrate the portable flipped-tile clipping correction and validated row
  rendering into the normal release build, without dropping picture rows/audio.
- Rebuild matching launcher/player versions in an isolated output directory.
- [Validation and remaining limits](docs/candidate-0.7.13.md).

## Unreleased — build records

- Add fresh isolated output directories and actual artifact/input hashes after a
  successful build; exclude stale copied snapshot manifests. Existing tested
  binaries and published releases are unchanged.
- [Checks and limits](docs/validation/build-identities/README.md).

## Unreleased — register-dispatch compatibility

- Record 120-frame physical fixture runs at 800 MHz with clean teardown;
  guest assertions/state replay remain instruction-model checks.

- Add original self-modifying RAM cartridges, state replay and optional exhaustive
  register/flag checks. No core or release binary changed.
- [Validation and limits](docs/validation/ram-code/README.md).

## Unreleased — audio validation

- Compare seven Star Fox 2 frameskip settings without diagnostic overhead.
  Threshold 50 reduces starvation but does not eliminate it; defaults stay
  unchanged. [Results](docs/validation/starfox2-frameskip/README.md).

- Separate periodic pixel-verification overhead from normal playback. Six
  900-frame checks complete: five have zero queue starvations; Star Fox 2 still
  exceeds the core-time budget. No production audio algorithm changed.
  [Measurements and limits](docs/validation/audio-without-verification/README.md).

## Unreleased — flipped-tile correction

- Correct discarded byte-swap results in portable horizontally flipped tile
  clipping, behind an isolated candidate build option.
- 25,344 native and 6,336 Cortex-A9 pixel/depth oracle cases pass. A physical
  120-frame synthetic run and five 900-frame game startup/intro runs exit
  cleanly. Interactive scrolling/race scenes and listening remain pending.
  [Game checks](docs/validation/clipped-tiles/games/README.md).
- Restore the released 666/800 MHz calibration policy in fresh builds.
  Published 0.7.12 binaries remain unchanged.
- [Cause, correction and checks](docs/clipped-tiles.md).

## 0.7.12 Beta

- Archive documentation refresh: include the current main README as readme.txt,
  plus about.txt and licence.txt in every installer/component LHA. Executable
  hashes and application versions are unchanged by this refresh.


Numbered AmiPkg release and rebuilt launcher, with optional clock controls.
Recorded core/player builds are retained. [Release notes](docs/release-notes.md).
[Publication checklist](docs/release-process.md).

## Unreleased — compact launcher

- Dedicated Sound page; ROM Manager replaces the duplicate Disks page.
- Search within Games; remove history/favourite filters, header logo and duplicate resume buttons.
- ZZ8-Bit-style top tabs, compact buttons and fonts, 780-pixel default window and no sidebar.
- Show the current display, controller, audio and other settings below the game preview.
- Add a current-action footer and expandable Details log; retain save-state actions on Save states.
- Clarify CD32 USB and Sega controller routes. [Details](docs/compact-interface.md).

## 0.7.11 Beta — shared audio publication

- Request 32 kHz AX output separately from the SNES source clock.
- Detect missing AX startup callbacks and fall back to configured AHI instead of filling the queue and exiting.
- Prefer Paula HiFi mixing when available, with regular 14-bit fallback.
- Rebuild ARM with noncacheable shared stereo PCM pages; keep synthesis buffers cached. Chrono Trigger: 46,129 differing samples reduced to zero across 641,658 samples.
- Re-prime audio after intentional pauses and save-state operations.
- Preserve the existing SNES mixer, sample rate and save-state format.
- Include the 0.7.9/0.7.10 controller options in the distribution.
- [Technical explanation and code](docs/arm-audio-publication.md).
- [Measurements and limitations](docs/audio-crackle.md).

## 0.7.10-dev — USB/CD32 controller selection

- Add an explicit Poseidon USB/CD32 source using the same lowlevel.library input route as ZZNES.
- Keep button remapping, controller testing, keyboard controls and library navigation available for USB/CD32.
- Retain native CD32, direct SN30 USB and passive-adapter Mega Drive modes without changing existing saved source values.
- Add generated-player regression coverage for button flags, directions, remapping and missing lowlevel.library.

## 0.7.9-dev — controller candidate

- Add player-1 SN30 Pro wired USB D-input and passive-adapter Mega Drive six-button sources, with automatic USB/fallback selection.
- Share decoding between the controller tester and player; retain existing Amiga/CD32 and keyboard mappings.
- Preserve the tested 0.7.8 ARM payload. Native tests, physical USB-absence and MUI layout checks pass; connected-controller testing remains pending.
- [Setup, mappings and validation limits](docs/controllers.md).

## 0.7.8 Beta

- Package documentation clarifies the heavily modified ARMv7 Cortex-A9, 32-bit, single-core implementation; executables are unchanged.

- Per-app Paula 14-bit output at 22.05 or 28 kHz; explicit configured AHI and ZZ9000AX choices. Auto preserves the configured output device.
- Three-buffer callback audio, nine-frame priming, twelve producer slots and starvation diagnostics; no global audio preference changes.
- Drain queued audio before automatic/manual screenshots and re-prime afterwards; capture deliberately pauses playback.
- Includes 1×/2×/3× Workbench windows and the previous audio scheduling improvements.
- Library thumbnails retain the corrected full-height picture.
- Preserve all 224/239 source rows during vertical scrolling; match high-detail row alignment and keep explicit overscan masks.
- [Investigation, upstream comparison and tests](docs/output-quality.md). Listening and the reported scrolling scene still need confirmation.

## 0.7.7-dev — audio scheduling and window sizes

- Add 1× (320×240), 2× (640×480) and 3× (960×720) Workbench windows; fit smaller screens automatically and remember the window size across fullscreen switches.
- Scale on the ARM into an allocated, locked Picasso96 bitmap; retain 320×240 library snapshots.
- Remove repeated Workbench copies of unchanged pictures. Allow up to three omitted display updates at 2× and five at 3×; emulation and audio frames are retained.
- Notify the AHI worker as soon as a complete batch is ready; keep configured unit 0 output.
- Recover short cadence stalls before rebasing the clock; retain normal regional timing.
- Keep complete enlarged pixel readbacks in explicit verification mode; ownership and mapping checks remain active during play.
- [Hardware measurements and remaining listening check](docs/audio-window.md).

## 0.7.6-dev — configured audio output

- Restore configured AHI unit 0 for normal playback; an installed ZZ9000AX driver no longer redirects audio away from Paula.
- Keep the current ARM payload and core fixes unchanged. AX remains an explicit development experiment.

## 0.7.5-exp — isolated timed Super FX experiment

- Add Legacy / Timed (experimental) selection, with Legacy still the default.
- Bound GSU work per scanline; model fetch/cache and instruction costs, carrying excess cycles forward.
- Preserve timing state and per-game settings; retain existing FX3 behavior.
- Validate native output, relocated ARM replay, physical A4000TX completion and compact MUI controls.
- [Results and limitations](docs/timed-superfx.md). The published 0.7.4 Beta is unchanged.

## 0.7.4 Beta — Super FX race graphics

- Correct stale PPU colour-window registers that caused cyan-tinted race graphics.
- Expose both Super FX RAM banks and accept mirrored low-half ROM execution.
- Correct 8-bit pixel transparency selection. Game ROMs are unchanged.
- Add synthetic regressions and save/load replay checks; retain regional pacing, AX audio and register dispatch.
- [Investigation and validation](docs/stunt-race-fx.md).

## 0.7.3 Beta — ZZ9000AX audio and register dispatch

- Select ZZ9000AX 16-bit stereo through per-app AHI; use configured unit 0 if AX is unavailable. Global preferences remain unchanged.
- Include the tested limited ARM register dispatch with a 32 MiB executable reserve (96 MiB total runtime allocation).
- Keep normal regional pacing, ROM input, save/load, screenshots and fullscreen/window switching.
- Package matching launcher/player versions and the offline amipkg installer with bundled scanline tools.
- Matched short audio tests measured NES +3.2% / SNES +4.6% FPS; these are not all-title or long-session audio-quality claims.

## 0.7.2-dev — experimental register dispatch and audio

- Add opt-in per-app ZZ9000AX AHI output with unit-0 fallback, immutable buffers and hardware timing/lifecycle evidence; global audio preferences unchanged.
- Use eight generated register handlers through the core's existing opcode tables, resolving the measured lookup-path regression.
- Add isolated AHI/bitmap-call profiling and four-frame batch tests; preserve original audio defaults after matched hardware comparisons.
- Add isolated serial/overlap presentation tests with pinned render locks; hardware checks pass, but no performance gain. Defaults unchanged.
- Add opt-in 250 µs fullscreen ACK polling and phase profiling; roughly 90% fewer register reads, no useful counter-free FPS gain.
- Separate timing from recurring pixel verification; complete 16 fixed-presentation hardware comparisons without a repeatable earlier-audio gain.
- Retain the requested 32 MiB executable reservation and 96 MiB owned runtime.
- Add opt-in batch-ready audio notification; retain original release scheduling.
- [Matched results and limitations](docs/jit-register-experiment.md).

## 0.6.5 Beta — packaged release

- Publish the matched, physically tested 0.6.5-dev launcher and players.
- Include compact layouts, ROM Manager, temperature and fullscreen FPGA/windowed software scanlines.
- Add a complete offline amipkg installer with MUI/Picasso96/AHI/ZZ9000 checks and automatic install-missing scanline tools.
- Include a manual ZIP alternative, checksums and current feature/specification documentation.
- Incorporate the development changes below; no additional FPS gain is claimed by packaging.

## 0.6.5-dev — Additional options

- Automatic cartridge SRAM persistence on clean exit, with verified writes and previous-file backup.
- Per-game display/emulation/control/cheat profiles, separate from global defaults.
- AHI-buffer-driven automatic frameskip and configurable threshold.
- Adjustable 5–95% low-pass strength and transparency toggle.
- Two-player keyboard/gamepad mapping; second physical port remains opt-in.
- Bounded Game Genie / Pro Action Replay entry and enable control.
- Profiles and controller settings included in ROM Manager backups.
- Retains existing state compatibility; see [details and validation](docs/additional-options.md).

## 0.6.4-dev — expanded cartridges

- Enable SA-1, DSP-1, C4 and S-DD1 cartridge families.
- Add 6 MiB S-DD1/ExHiROM loading and correct non-power-of-two ROM mirroring.
- Extend special-chip save states; fix Super FX drawing-buffer cache invalidation.
- Add experimental high-resolution output, frameskip, audio filtering and emulated CPU timing controls.
- Increase the owned ARM allocation to 48 MiB; retain version-2 standard save loading.
- Preserve existing compact navigation, controls and scanline integration.

[Implementation, validation and limits](docs/expanded-cartridges.md).

## 0.6.3-dev — scalable launcher

- Compact layout for smaller Workbench screens, with independently scrollable pages.
- Smaller previews/loading cards, two-column save cards and a compact controller diagram.
- Keep navigation, Launch and settings controls visible during page scrolling.
- Preserve current player binaries, settings format, ROM Manager and scanline integration.

## Development — SNES region and pacing

- Show destination code, region and frame-rate target beside the game preview.
- Cap PAL at 50 fps and NTSC at 59.92 fps in both standard and Super FX players.
- Share output timing with PCM generation; retain 32,040 Hz stereo AHI output.
- Remove the two-frame pacing lead; compensate small timer jitter and rebase long stalls.
- Preserve ROM bytes, existing state format and display/scanline controls.

## Development — ROM Manager and temperature

- Bulk import from a selected directory or mounted SD/USB drive, including subfolders.
- Confirmed duplicate library-entry removal using decoded ROM content; files and saves kept.
- Verified save-state, battery-save, snapshot and library backups into new folders.
- Live read-only ZZ9000 Zynq temperature beside the version number.
- Experimental amipkg LHA/recipe builder with automatic install-missing Xanxi controls.
  Custom repositories require the documented local amipkg 0.7.11 recipe fix.

## Scanline backend development update

- Fullscreen: Xanxi FPGA Classic/Soft/Gradient; window: Soft software filtering.
- F7 cycles fullscreen modes or toggles windowed Off/Soft; no double filtering.
- Hardware effect disabled when entering a window and on normal exit.
- Legacy Thin setting migrates to Soft; fullscreen uses the low-resolution mode.
- Both packages bundle Xanxi controls, source/license and an install-missing helper.
- Existing control tools, firmware and startup files are preserved.


## Unreleased — F7 scanline control

- F7 cycles Off, Soft, Gradient (smooth), Classic (hard) during play or pause.
- Show F7 Scanlines on the loading panel and in the controls guide.
- Retain saved defaults; ignore key-repeat and apply changes after pending flips.


## Unreleased — save-state restoration

- Rebuild derived sprite lists after loading standard-player states, fixing a
  fresh-process resume failure. Existing save files keep the same format.
- Add original-ROM regression and relocated ARM checkpoint replay checks.

## Unreleased — display defaults

- Fullscreen with software scanlines for new libraries.
- Loading panel labels F9 as Screenshot.
- Sharp pixels / Smooth scrolling selector matches ZZNES; horizontal NEON
  interpolation supports NTSC/PAL, borders and all software scanline modes.


## 0.6.2-dev — optimisation candidate (not a tagged release)

- Remove per-pixel region tests from ARM presentation by processing contiguous spans.
- Add a measured `-O2` core build, retaining soft float and existing numerical rules.
- Preserve Thin scanlines and the separate Super FX player.
- Faster large-library sorting, metadata writing and token parsing.
- Add native, relocated ARM and physical validation; see [measurements](docs/optimisation-20261018.md).

## Unreleased launcher navigation

- Label the existing effect Software scanlines; explain that ZZScanlines is not required.

- Add a red Launch button to the permanent bottom bar, visible on every page.
- Replace automatic mounted-drive discovery with Disks / Browse / Scan once.
- Keep Continue and save-state actions separate from starting a game.

## Unreleased display and FX3 candidates

- Add Thin scanlines at 640×480: retain every image row and insert one-pixel
  black separators, improving small-text detail compared with Classic at 320×240.
- Retain the existing modes; support Thin in windows and fullscreen, with FPS
  overlay, switching and clean library snapshots.
- Implement experimental FX3 register/memory mapping, MERGE framebuffer clears,
  STOP behaviour and bounded scheduling in PocketSNES, informed by MesenCE.
- Add original native/A9 instruction fixtures and ordinary-cartridge regressions.
  Commercial FX3 compatibility and complete special-chip states remain unverified.

## Unreleased launcher changes

- Allow Super FX games, including Star Fox 2 and Doom, to launch with Play.
- Route these cartridges to the timing-corrected experimental player.
- FX3 warnings are advisory; Play remains enabled, including for ZIP cartridges.
- FX3 support remains experimental; successful gameplay is not promised.

## Unreleased compatibility research

- Fix zero-cycle Super FX ROM-bank timings in the candidate. Star Fox 2 now
  completes sound startup and executes Super FX; Star Fox also produces video.
- Add an original mapper/CPU timing regression, with a failing pre-fix control.

- Candidate: rebuild derived sprite lists after state restore; resolves the
  frame-600 Imperium and Stunt Race FX video replay failures without a format change.
- Add longer, fresh-process replay diagnostics and isolated A9 chip builds.
- Record remaining Super FX/SA-1, raster and audio failures; normal cartridge
  support and the published 0.6.1 Beta are unchanged.

## 0.6.1 Beta

- Add EmuELEC side-panel theme to both display modes.
- Keep viewport geometry, overscan and scanlines independent.
- Compact 16-colour artwork table; existing memory layout retained.
- Cartridge support and emulation core unchanged.

## 0.6.0 Beta

- Load single-cartridge ZIPs directly in the library and player.
- Discover ZIP cartridges through Add, Folder and mounted-drive scanning.
- Stored/deflate support, bounded decompression and CRC checks before ARM use.
- Preserve member filenames for NES PAL detection; no temporary ROM files.
- Explicit whole-archive deletion confirmation.
- Existing ARM core, cartridge limits and save formats retained.

## 0.5.3 Beta

- Remove launcher title-bar text; keep version in the footer and About.

## 0.5.2 Beta

- New colour logo in the sidebar, startup and loading screens.
- Matching palette-mapped Workbench icon with transparency.
- Existing icon position and launch settings preserved when updating.

## 0.5.1 Beta

- Remove the 128-ROM cap; library and display storage grow with available memory.
- Hash-based duplicate detection and faster sorting for large collections.
- Live search with a short typing delay on MUI.
- Graceful allocation failure; retain discovered entries and existing settings.
- Existing preferences, favourites, history and save paths remain compatible.

## 0.5.0 Beta

- Sidebar MUI launcher, original branding and Workbench icon.
- Startup/loading panels; loading ends after the first completed frame.
- Fullscreen/window switching, optional FPS and three software scanline styles.
- Guarded NEON row stores and fused byte dimming; scalar fallback and comparison.
- Add, rename and confirmed deletion; incremental mounted-volume ROM discovery.
- Existing cadence, AHI batching, mapper/region handling and save formats retained.

## 0.4.0 Beta

- Regional cadence and accepted four-slot C0 fullscreen presentation.
- PAL/NTSC, standard cartridge compatibility, SRAM and screenshot save slots.
- Interactive MUI library and About page.

## 0.2.0 development

- PocketSNES MUI library, thumbnail save states and fullscreen integration.

Historical build records retain the detailed intermediate experiments.
