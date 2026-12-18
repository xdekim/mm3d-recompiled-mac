"""Makes the HUD's item buttons always shown on the top screen, in code.bin patched by
DekUI's Restoration + HD HUD v1.5.9-5 (v110/citra): the instruction substitutions of DekUI's
src/mm3d/hud_buttons.h in the installed UpdateActionButtons (0x7d40e8).
usage: hud_patch.py <code.bin> <out>"""
import struct
import sys

BASE = 0x100000
DISPLAY = [(0x7d42c8, 0xe2033902, 0xe3a03000), (0x7d44e4, 0x12033001, 0x13a03000)]
VISIBILITY = [(0x7d42fc, 0xe155000c), (0x7d430c, 0xe3550000), (0x7d4348, 0xe155000c),
              (0x7d4374, 0xe15c0000), (0x7d4380, 0xe3500000), (0x7d43bc, 0xe15c0000)]

code = bytearray(open(sys.argv[1], 'rb').read())
patches = DISPLAY + [(pc, old, 0xe35c0002 if i in (1, 4) else 0xe35c0001) for i, (pc, old) in enumerate(VISIBILITY)]
for pc, old, new in patches:
    found = struct.unpack_from('<I', code, pc - BASE)[0]
    if found != old:
        sys.exit(f'0x{pc:x} holds 0x{found:08x}, not 0x{old:08x}: not the Restoration build this patch is for')
    struct.pack_into('<I', code, pc - BASE, new)
open(sys.argv[2], 'wb').write(code)
print(f'{len(patches)} instructions patched')
