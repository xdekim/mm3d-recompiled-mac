# Majora's Mask 3D Recompiled for Mac

The Legend of Zelda: Majora's Mask 3D (USA, Rev 1) recompiled to native Apple Silicon code and played
on one screen with a controller, at 60 FPS with MetalFX frame generation.

The game's ARM code is turned into C by [3dsrecomp](https://github.com/xdekim/3dsrecomp) and built into a
native macOS app; the 3DS hardware and system around it come from the [Zakuro](https://github.com/xdekim/zakuro)
emulator. Both are forks of fearkov's projects ([3dsrecomp](https://github.com/fearkov/3dsrecomp),
[Zakuro](https://github.com/fearkov/zakuro)), with the changes below on their `main` branches.
The game runs with [Project Restoration](https://github.com/leoetlino/project-restoration) + HD HUD and
the one-screen HUD and menus of [DekUI](https://github.com/tgacquin/mm3d-dekui).

**No game files are here.** `build.sh` reads your own dump of the game (a decrypted `.3ds`/`.cci`),
patches and recompiles it on your machine.

## What's different from upstream

In Zakuro (useful for any game):

- **MetalFX frame generation** (macOS 26+): a picture in between each two of a 30 FPS game, made by
  MetalFX Frame Interpolation from real per-pixel motion vectors and depth. The HUD is handed to MetalFX
  as its own layer, so it doesn't warp. On with "Frame interpolation"; "MetalFX frame generation" in
  Settings turns it off. A menu's background and its turning item come out right in the pictures in between.
- Fixes to frame pacing: an in-between picture is never dropped while catching up, frames whose draws
  jump still get one, the frame pair follows the screen, not the buffer it's drawn into.
- A **frame timing overlay** (Settings → Interface → Show frame timing): a graph of how long each picture
  stays up, and `frame_timing.csv` in the data folder.
- Emulation threads ask macOS for the performance cores.
- DualSense over HID, per-game touch controls, controller chords and screen layouts (`touch_controls.toml`).

For Majora's Mask 3D only:

- **16:9** (or 21:9): Settings for the game → Top screen shape. The game's draws into the top screen are
  squeezed across before clipping, so the 3D shows more of the world at the sides and the HUD and menus keep
  their shape once the screen is stretched. Fades and other 2D covering the whole screen are left as they are.
- the pause menus (Items, Masks, Gear, map) drawn on the top screen like DekUI's, pages on L1/R1,
  a hint bar, PlayStation button marks;
- the title and file select side by side, play on the top screen only.

In 3dsrecomp: `port --mod` recompiles a mod's patched `code.bin`.

## Requirements

- An Apple Silicon Mac; macOS 26 or later for MetalFX frame generation (it runs without it on older macOS)
- [Rust](https://rustup.rs), Xcode command line tools, Python 3
- Vulkan through MoltenVK: `brew install molten-vk vulkan-loader`
- Your own dump of Majora's Mask 3D (USA, Rev 1)

## Building

Put the four repositories side by side:

```bash
mkdir recomp && cd recomp
git clone https://github.com/xdekim/zakuro
git clone https://github.com/xdekim/3dsrecomp
git clone https://github.com/xdekim/mm3d-recompiled-mac
git clone https://github.com/tgacquin/mm3d-dekui tools-ext/dekui-src
```

Then build and install, giving the path to your dump:

```bash
cd mm3d-recompiled-mac
./build.sh "/path/to/Majora's Mask 3D (USA) (Rev 1).3ds"
```

It installs `~/Applications/Majora's Mask 3D Recompiled.app`. The app looks for the game at the path in
`MM3D_ROM`, or at `~/ROMs/3ds/Legend of Zelda, The - Majora's Mask 3D (USA) (En,Fr,Es) (Rev 1).3ds`.

## Controls (DualSense)

| Button | Does |
|---|---|
| L2 / R2 | item I / II |
| Options | pause menu: Items, Masks, Gear on L1 / R1, the map with R1 from Items |
| Create | in a menu, back |
| L3 | pictograph box |
| R3 | first person |
| D-pad left / up / down | Zora / Goron / Deku mask |
| D-pad right | ocarina |
| Touchpad click | both screens big side by side, the touchpad touches the bottom one |

Set `button_glyphs` and the rest in `config/touch_controls.toml`.

## Licenses

This repository is under the GNU GPL version 2 (see LICENSE), as its HUD and menu patch follows DekUI's,
which is GPL-2. Zakuro and 3dsrecomp are MIT, Project Restoration and DekUI are GPL-2.
The Legend of Zelda: Majora's Mask 3D is Nintendo's; nothing of the game is distributed here.
