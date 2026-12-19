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

# svcs DekUI puts at the pause page's draw and the UI manager's draw loop (src/mm3d/native_inventory.h), which Zakuro's
# mm3d_menus answers: the Items/Masks page opened and closed, its item model drawn, a screen's queue drawn,
# a layout's draw begun and ended
HOOKS = [(0x5c250c, 0xe1a04000, 0xfffe0), (0x5c27dc, 0xe1a04000, 0xfffe1), (0x111c6c, 0xe1a04000, 0xfffe2),
         (0x1122e4, 0xe1a01006, 0xfffe3), (0x1122ec, 0xe320f000, 0xfffe4), (0x120648, 0xe0870108, 0xfffe5), (0x5a6b44, 0xe1a04000, 0xfffe6), (0x5a5fc8, 0xe1a05000, 0xfffe7), (0x59e3e8, 0xe1a04000, 0xffff0), (0x126814, 0xe1a04000, 0xffff1), (0x1262f0, 0xe2842008, 0xffff2), (0x1262fc, 0xe5860000, 0xffff3),
         # DekUI's page switch: the screen manager's tick, its ready wait, layout animation, the scene picture's release, the map's close sound
         (0x104dd0, 0xe1a04000, 0xfffd0), (0x10fda4, 0xe12fff32, 0xfffd1), (0x161aec, 0xe1a04000, 0xfffd2), (0x5c27b8, 0xeaefe2d8, 0xfffd3),
         (0x5c2468, 0x1bef58fd, 0xfffd4), (0x5a5ff4, 0xebefca1a, 0xfffd5), (0x59730c, 0xebf1a4f4, 0xfffd7)]

code = bytearray(open(sys.argv[1], 'rb').read())
# an svc in the instr's place, under its condition
patches = [(pc, old, (old & 0xf0000000) | 0x0f000000 | 0xf00000 | number) for pc, old, number in HOOKS] + DISPLAY + [(pc, old, 0xe35c0002 if i in (1, 4) else 0xe35c0001) for i, (pc, old) in enumerate(VISIBILITY)]
for pc, old, new in patches:
    found = struct.unpack_from('<I', code, pc - BASE)[0]
    if found != old:
        sys.exit(f'0x{pc:x} holds 0x{found:08x}, not 0x{old:08x}: not the Restoration build this patch is for')
    struct.pack_into('<I', code, pc - BASE, new)
open(sys.argv[2], 'wb').write(code)
print(f'{len(patches)} instructions patched')
