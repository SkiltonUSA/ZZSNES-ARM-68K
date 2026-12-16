# ZZSNES 1.0.2 Beta launcher checks

## Search

On a Mac, the median CPU time for 60 searches across 20,000 synthetic
entries fell from **273.2 ms to 183.2 ms** (33% less). The comparison used
five runs of the same test compiled with `cc -O2` against the staged
launcher headers. Each run measured the previous sorted-title implementation
and then the new filter with the order already built. This measures repeated
searches. It excludes library loading, the initial sort and MUI redraws.
Actual Amiga response time depends on hardware and collection size.

The order cache uses one integer per entry (about 78 KiB for 20,000 entries
on 68k). Edits invalidate the order. A failed allocation uses the original
filter. The tests compare the exact sequence of results for mixed-case titles,
duplicate names, paths, missing entries, renamed and replaced records and an
empty search. Both implementations returned 580,455 matches per run.

## Previews

All 65,536 RGB565 input values map to the same palette entries as before.
The test pattern required 1,038 drawing calls instead of 8,064 at 96×84
and 1,215 instead of 10,976 at 112×98. Each run of adjacent equal colours
uses one fill, preserving the same RGB565 sampling and palette. Busy images
may save fewer calls. A blank preview requires one fill.

Run `make test-launcher-work test-launcher-layout test-library-large` to
repeat the host checks. The staged-header test also passed AddressSanitizer
and UndefinedBehaviorSanitizer. [Five timed runs](validation/sidebar-102/search.txt)
and [build hashes](validation/sidebar-102/layout-build.json) are recorded separately.

The player binaries are unchanged. None of the launcher measurements
establishes a change to in-game frame rate or audio.

## Workbench

The A4000TX ran diagnostic builds in temporary RAM drawers on a 1920×800
Workbench. The probes constrained available space without switching the
monitor mode. Both used an existing library with a selected cartridge.

| Screen budget | Window | Pages checked | Horizontal page overflow |
| --- | --- | --- | --- |
| [640×480](validation/sidebar-102/640.txt) | 608×420 | 8 | None |
| [1024×768](validation/sidebar-102/1024.txt) | 900×540 | 8 | None |

The Games page fits without page scrolling at either size. Lists can still
scroll independently. Longer settings pages scroll vertically. The probes
checked navigation, the 200-message limit, audio output choices, resizing
down to 480×360 and the loading window. They did not exercise controller
hardware or start a game.

## Installer

The offline installer includes this report and the [launcher guide](current-guide.md)
in `Support/Docs`. Validation covers the catalogue signature, package contents,
documentation and launcher and runtime hashes. See the [production report](validation/sidebar-102/production.md) for installation checks on the Amiga.
