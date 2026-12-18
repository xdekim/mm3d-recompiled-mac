import sys, zlib
def num(d, i):
    v, s = 0, 1
    while True:
        x = d[i]; i += 1
        v += (x & 0x7f) * s
        if x & 0x80: return v, i
        s <<= 7; v += s
src = open(sys.argv[1], 'rb').read(); p = open(sys.argv[2], 'rb').read()
assert p[:4] == b'BPS1'
i = 4
ssize, i = num(p, i); tsize, i = num(p, i); msize, i = num(p, i); i += msize
assert ssize == len(src), (ssize, len(src))
assert zlib.crc32(src) == int.from_bytes(p[-12:-8], 'little'), 'source crc mismatch'
out = bytearray(tsize); o = 0; so = 0; to = 0; end = len(p) - 12
while i < end:
    d, i = num(p, i); cmd, ln = d & 3, (d >> 2) + 1
    if cmd == 0: out[o:o+ln] = src[o:o+ln]; o += ln
    elif cmd == 1: out[o:o+ln] = p[i:i+ln]; i += ln; o += ln
    else:
        x, i = num(p, i); x = (-1 if x & 1 else 1) * (x >> 1)
        if cmd == 2:
            so += x
            out[o:o+ln] = src[so:so+ln]; so += ln; o += ln
        else:
            to += x
            for _ in range(ln): out[o] = out[to]; o += 1; to += 1
assert zlib.crc32(out) == int.from_bytes(p[-8:-4], 'little'), 'target crc mismatch'
open(sys.argv[3], 'wb').write(out); print('patched', len(src), '->', len(out))
