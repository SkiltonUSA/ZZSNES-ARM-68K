# ZZSNES 1.0.2 Beta installation checks

The signed offline installer passed fresh and repeat installations on
an A4000TX running Workbench. Both returned 0. The installer verified its
catalogue signature, detected the ZZ9000, MUI and Picasso96, opened the
configured AHI unit and preserved the existing scanline tools.

AmiPkg doctor reported healthy receipts for the package manager and all
40 ZZSNES files. The installed launcher, players, helpers, guide,
credits, licence and README matched the files in the signed package.

A separate migration test moved a sample library and save directory under
Support. The test ROM directory stayed in place. Running the migration
again left all three sample files readable at their expected locations.

## Build

- [Installer](https://github.com/SkiltonUSA/ZZSNES-ARM-68K/releases/download/v1.0.2-beta/ZZSNES-1.0.2-beta-amipkg.lha)
- Installer SHA-256 `4d6effb2adac1fa020ea572db9ccf29792bd8636442c23b0e54435a825ec0b72`
- [Launcher and retained player identities](../../installer-refresh-inputs.json)
- [Layout and performance measurements](../../sidebar-validation.md)
