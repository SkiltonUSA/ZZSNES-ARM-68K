# High-resolution video and two-player input extension

The recorded 0.7.13 row-renderer player is unchanged. Tests now require an explicit
build directory, avoiding an obsolete hard-coded experimental player.
[Exact artifact and fixture identities](build-identities.json).

- **48 ARM high-resolution conversion cases:** 512-wide source patterns at
  448/478 lines, two scroll phases, 1×/2×/3× windows, two pixel byte orders and
  two relocated runtime addresses. Independent scalar pixels, row padding,
  output guard and MMU restoration pass. [Log](snes-hires.log).
- **48 ARM scrolling/conversion combinations:** six views, two addresses, two
  pixel formats and NEON/scalar paths, including SIMD/MMU restoration.
  [Log](snes-scroll.log).
- **Two-player input:** 16,384 independent seven-button chord pairs, 256
  direction pairs, custom player-2 mapping, disable/release and missing-library
  fallback. USB/CD32/Sega parser and transport tests also pass.
  [Log](snes-controllers.log).

The video tests inject source buffers; they validate conversion and bounds,
not a game's interlace timing or physical scanout. The controller tests mock
Amiga input APIs. Two connected controllers, high-resolution/interlaced games,
long sessions and Paula/AHI/AX listening remain physical acceptance work.
No audio implementation or release defaults changed in this round.

```sh
python3 scripts/test_window_hires_arm.py --build-dir /path/to/recorded-build
python3 scripts/test_scroll_arm.py --build-dir /path/to/recorded-build --output-dir .context/scroll-check
python3 scripts/test_controllers.py
```
