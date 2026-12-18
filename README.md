# Majora's Mask 3D, recompiled

The Legend of Zelda: Majora's Mask 3D (USA, Rev 1) recompiled to native code by
[3dsrecomp](https://github.com/fearkov/3dsrecomp), running on [Zakuro](https://github.com/fearkov/zakuro),
with Project Restoration + HD HUD (the build DekUI pins) and DekUI's always-shown HUD buttons,
playable on one screen w/ a controller.

`./build.sh` patches the code from your own dump, recompiles it, builds and installs it.
The game's code isn't in this repository.

## Controls (DualSense)

| Button | Does |
|---|---|
| L2 / R2 | item I / II |
| Options | items menu |
| Create | map; in a menu, back (closes the map) |
| L3 | pictograph box |
| R3 | first person |
| D-pad left/up/down | Zora / Goron / Deku mask |
| D-pad right | ocarina |
| Touchpad click | both screens big side by side, the touchpad touches the bottom one |

Menus, the title and the file select show both screens side by side on their own,
playing shows the top screen only. See config/touch_controls.toml.
