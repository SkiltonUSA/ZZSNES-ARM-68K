# ZZSNES extended audio delivery checks

Unchanged 0.7.13 Beta production player on A4000TX/ZZ9000, existing 800 MHz
KEEP setting. Chrono Trigger from reset, fullscreen. No gameplay input was injected.
Both runs process 18,000 guest frames using the same start state and settings.
Per-app Paula HiFi requests 22.05 kHz (actual mixer 22,030 Hz); guest synthesis
is unchanged. Scanlines and the FPS overlay are off for these tests.

| Run | Bridge monitoring during playback | Elapsed seconds | Callback starvation events | Completed PCM count |
| --- | --- | ---: | ---: | ---: |
| polled | Completion query about every 30 seconds | 306.278 | 18 | 9624880 |
| quiet | No requests for the first 330 seconds | 303.267 | 0 | 9624880 |

Every queued/submitted PCM count completed; device errors are zero. Both runs
return cleanly, restore register/MMU/cache witnesses and release owned memory.
The player binaries, installed preferences and game data were not changed.

The quieter test is evidence that measurement traffic can affect delivery,
not a new emulator optimisation or an FPS gain. These sequential pairs do not
identify which bridge/OS operation caused each gap. Long presentation delays
also occur without polling, so do not attribute all host timing variation to
the bridge. Repeat without screenshots, injected input or periodic Shell work
before changing production audio buffers based on a measured gap count.

`AUDIO_END gaps=0` is not the callback starvation count. Likewise, scheduled
silence includes startup/drain behaviour and is not an underrun total. A zero
starvation result does not establish audible quality, full gameplay coverage,
AX-device behaviour or two-player controller acceptance. Listening and longer,
more varied workloads remain necessary. Private ROMs, saves and audio captures
are not included. `results.json` records the exact unchanged binary hash.
