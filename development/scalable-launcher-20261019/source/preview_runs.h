/* GPL-3.0-or-later. Map one RGB565 thumbnail row to the original 64 colours.
 * Widths never exceed the source. Avoid a division per pixel on the 68k. */
static void preview_row(const unsigned char *source, unsigned width, unsigned char *row) {
    unsigned offset = 0, phase = 0;
    for (unsigned x = 0; x < width; ++x) {
        unsigned pixel = ((unsigned)source[offset] << 8) | source[offset+1];
        row[x] = ((pixel >> 10) & 48) | ((pixel >> 7) & 12) | ((pixel >> 3) & 3);
        phase += PREVIEW_W;
        while (phase >= width) {
            phase -= width;
            offset += 2;
        }
    }
}
static unsigned preview_end(const unsigned char *row, unsigned x, unsigned width) {
    unsigned end = x + 1;
    while (end < width && row[end] == row[x]) ++end;
    return end;
}
