#!/bin/zsh
# Rebuilds Majora's Mask 3D (USA, Rev 1) recompiled w/ Project Restoration + HD HUD and
# DekUI's HUD patch, then installs it into the app and Zakuro's mod folder.
#   ./build.sh [rom]
# needs ../3dsrecomp and ../zakuro (xdekim's forks), and DekUI in ../tools-ext/dekui-src (or $DEKUI), see README.md
set -e
here=${0:A:h}
rom=${1:-${MM3D_ROM:-$HOME/ROMs/3ds/Legend of Zelda, The - Majora\'s Mask 3D (USA) (En,Fr,Es) (Rev 1).3ds}}
recomp=$here/../3dsrecomp/target/release/3dsrecomp
resto=${DEKUI:-$here/../tools-ext/dekui-src}/resources/mm3d/project-restoration
work=$here/build-mod
app="$HOME/Applications/Majora's Mask 3D Recompiled.app"
zakuro="$HOME/Library/Application Support/zakuro"
mods=$zakuro/mods/0004000000125500
export PATH=/opt/homebrew/opt/rustup/bin:$PATH

if pgrep -f "MacOS/mm3d" >/dev/null; then echo "the game is running, close it first"; exit 1; fi
(cd $here/../3dsrecomp && cargo build --release -q)
mkdir -p $work
$recomp code "$rom" $work/code.orig.bin
python3 -I $here/tools/bps.py $work/code.orig.bin $resto/code.bps $work/code.resto.bin
mkdir -p $work/mod
python3 -I $here/tools/hud_patch.py $work/code.resto.bin $work/mod/code.bin
cp $resto/exheader.bin $work/mod/

# regenerates code/ (the game's code as C, kept out of git)
tmp=$work/port
rm -rf $tmp
$recomp port "$rom" $tmp --name mm3d --mod $work/mod
rm -rf $here/code && mv $tmp/code $here/code && rm -rf $tmp
(cd $here && cargo build --release)

mkdir -p $mods/romfs/layout
cp $work/mod/code.bin $work/mod/exheader.bin $mods/
cp $resto/romfs/layout/* $mods/romfs/layout/
cp $here/config/touch_controls.toml $zakuro/touch_controls.toml
# the app bundle, made the first time w/ MoltenVK in it
if [[ ! -f "$app/Contents/Info.plist" ]]; then
  mkdir -p "$app/Contents/MacOS" "$app/Contents/Frameworks" "$app/Contents/Resources"
  cp $here/app/Info.plist "$app/Contents/Info.plist"
  moltenvk=$(brew --prefix molten-vk)/lib/libMoltenVK.dylib
  [[ -f $moltenvk ]] && cp $moltenvk "$app/Contents/Frameworks/"
fi
cp $here/target/release/mm3d "$app/Contents/MacOS/mm3d"
cp $here/app/launch "$app/Contents/MacOS/launch"
codesign --force --deep -s - "$app"
echo "installed into $app"
