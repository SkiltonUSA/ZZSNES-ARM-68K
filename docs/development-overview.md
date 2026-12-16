# ZZSNES development and performance history

Measurements below describe earlier player builds.

## Scanlines

**Soft scanlines and fullscreen are enabled by default.**

Fullscreen uses **[Xanxi’s FPGA scanline interface and tools](https://github.com/Xanxi-Amiga/zz9000-scanlines)**;
a Workbench window uses **our ARM Soft software routine**, shared with ZZDosBox.
The effects do not run together. **F7** cycles Off → Soft → Gradient → Classic
in fullscreen and toggles Off/Soft in a window.

Both downloads bundle **ZZScanlines**, **ZZScanlinesGUI**, **Install-Scanlines**,
source and GPL notices. Existing controls are preserved. **Compatible FPGA
scanline firmware is required**; installing tools does not add firmware support.
The emulator controls the interface directly, so the separate utility need not run.
Hardware scanlines are disabled on normal exit. [Controls and installation](scanline-install.txt).

F9 cannot capture hardware scanlines, which are applied after framebuffer readback.
These earlier gameplay captures show the **software** effect:

| Super Mario World | F-Zero |
| --- | --- |
| ![Super Mario World with Soft software scanlines](screenshots/scanlines/snes-smw.png) | ![F-Zero with Soft software scanlines](screenshots/scanlines/snes-fzero.png) |

## More games

320×240 gameplay captures from ZZSNES on the A4000TX/ZZ9000.

| Kirby Super Star | Star Fox — training | Axelay |
| --- | --- | --- |
| ![Kirby Super Star gameplay](screenshots/games/kirby-super-star.png) | ![Star Fox training](screenshots/games/star-fox.png) | ![Axelay first-stage gameplay](screenshots/games/axelay.png) |

## Performance

| Game / emulator | Measured steady emulation FPS |
| --- | ---: |
| Contra — ZZNES | **59.893** |
| Super Mario World — ZZSNES | **59.920** |

The current build includes the O2 core build, faster ARM presentation, guarded
NEON software dimming, optional NEON smooth scaling and audio-aware frameskip.
Plain copies retain the faster STMIA path. Earlier repeated 600-frame comparisons
measured **16.9% less ARM presentation time** with Soft software scanlines.

These are presentation-stage savings, not equivalent game-FPS gains or new
measurements of this release. [Measurements](current-development.md) ·
[Optimisation work](optimisation-20261018.md).
The FPS overlay counts emulated frames; frameskip can reduce distinct pictures shown.

![ZZSNES running in a Workbench window](screenshots/window.png)

## Translation and audio

[32 MiB register-JIT experiment](jit-register-experiment.md): the dispatch
regression is fixed in the tested Super Mario World workload—11.65% less ARM
core time than the earlier translator. This beta includes the limited register dispatch; it is not a full guest JIT.

Experimental audio handoff results are included in the same report.

[Controlled audio scheduling tests](fixed-presentation.md) found no repeatable gain; release scheduling stays unchanged.

[Fullscreen polling experiment](ack-polling.md) reduces reads of the flip acknowledgement register by about 90%, without a proven FPS gain. Original release polling remains unchanged.

[Pixel-conversion overlap tests](conversion-overlap.md) passed correctness checks but ran slower overall. Existing release scheduling remains the default.

[AHI and bitmap-lock profiling](host-service-profiling.md) led to the per-app AX backend below. Four-frame batching showed no FPS gain; the three-frame default stays.

[Per-app ZZ9000AX audio tests](ax-audio.md) measured **3.2% higher FPS for NES / 4.6% for SNES** in matched short runs. These are experimental, game-specific results. Normal builds follow configured AHI unit 0 so installing an AX driver does not redirect sound.

[Single-core raster experiments](ppu-profiling.md) found **0.54% less ARM
core time in Star Fox 2** from reusing PPU work. Combining sprite batching,
fixed-colour blending and PPU changes gave no core-time gain in the three tested
workloads. These variants remain experimental; the beta keeps those variants disabled.

## Development measurements

[RAM-code and register-dispatch validation](validation/ram-code/README.md):
self-modifying RAM, state replay and exhaustive arithmetic checks pass in the ARM
instruction model. Bounded physical launch/display/cleanup checks also pass; full hardware
state-replay and gameplay coverage remain pending.

[Normal-mode audio checks](validation/audio-without-verification/README.md)
separate diagnostic overhead from playback; Star Fox 2 still has an audio workload limit.

[Flipped-tile clipping correction](clipped-tiles.md): native and Cortex-A9
pixel/depth checks and a physical 120-frame smoke test pass; not included in the
published beta.

[Current-firmware optimisation checks](../amiga/records/2026-11-15/README.md):
matched workloads, save/cleanup checks and remaining audio limits.
These opt-in candidates are separate from the published beta.
