#!/bin/zsh
# Builds a test copy into target-dev and the mod into a test home, leaving the installed game alone,
# then plays a recording headless there and saves screenshots
#   tools/dev.sh <test home> <recording> <frames> <shot frames, comma separated> [--no-port]
set -e
here=${0:A:h:h}
home=$1 replay=$2 frames=$3 shots=$4
rom="$HOME/ROMs/3ds/Legend of Zelda, The - Majora's Mask 3D (USA) (En,Fr,Es) (Rev 1).3ds"
recomp=$here/../3dsrecomp/target/release/3dsrecomp
resto=${DEKUI:-$here/../tools-ext/dekui-src}/resources/mm3d/project-restoration
work=$here/build-mod
mods="$home/Library/Application Support/zakuro/mods/0004000000125500"
export PATH=/opt/homebrew/opt/rustup/bin:$PATH
if [[ $5 != --no-port ]]; then
  mkdir -p $work/mod
  [[ -f $work/code.orig.bin ]] || $recomp code "$rom" $work/code.orig.bin
  python3 -I $here/tools/bps.py $work/code.orig.bin $resto/code.bps $work/code.resto.bin
  python3 -I $here/tools/hud_patch.py $work/code.resto.bin $work/mod/code.bin
  cp $resto/exheader.bin $work/mod/
  rm -rf $work/port
  $recomp port "$rom" $work/port --name mm3d --mod $work/mod | tail -1
  rm -rf $here/code && mv $work/port/code $here/code && rm -rf $work/port
fi
cp $work/mod/code.bin $work/mod/exheader.bin "$mods/"
(cd $here && CARGO_TARGET_DIR=$here/target-dev cargo build --release 2>&1 | grep -E "^error|^warning: unused|-->|Finished")
mkdir -p $home/shots
HOME=$home ZAKURO_SHOTS=$shots ZAKURO_SHOT_DIR=$home/shots ZAKURO_REPLAY=$replay \
  $here/target-dev/release/mm3d --headless $frames --mute --new3ds "$rom" | tail -2
