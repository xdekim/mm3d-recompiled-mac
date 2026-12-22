"""Recreate the optional F6 English caption index from a USA Rev 1 dump."""
import argparse
import hashlib
import json
from pathlib import Path
import struct
import sys

HERE = Path(__file__).resolve().parent
SOURCE_SHA256 = "ccd7a883b38ac11c785574f3761ca55322aa8dfd64d021fb0dfe2760648fad1b"
WITH_ARGUMENT = {17, 21, 28, 32, 34, 37, 38, 41, 42, 43, 45, 47, 49, 58}
PLACEHOLDERS = {*range(3, 17), 37, 51}


def pages(record, translation):
    english = ukrainian = ""
    segments = iter(translation or ())
    pos = 0
    while pos < len(record):
        if record[pos] != 127:
            end = record.index(127, pos)
            text = record[pos:end].decode()
            english += text
            ukrainian += next(segments) if translation else text
            pos = end
            continue
        pos = (pos + 2) & ~1
        op = struct.unpack_from("<H", record, pos)[0]
        pos += 2
        if op == 50:
            pos += 6 if record[pos:pos+2] == bytes(2) else 4
        elif op in WITH_ARGUMENT:
            pos += 2
        if op == 2:
            yield english, ukrainian
            english = ukrainian = ""
        elif op == 1:
            english += " "
        elif op in PLACEHOLDERS:
            english += " […] "
        elif op == 32:
            # Singular and plural forms are separate aligned strings.
            word = record[pos:record.index(0, pos)].decode()
            english += word + "(s)"
            ukrainian += {"Rupee": "руп.", "hour": "год.", "Hour Remains": "год.",
                          "remains": "залишилося", "hit": "влуч.", "Zora Egg": "шт.",
                          "Stray Fairy": "із"}[word]
            for _ in range(2):
                pos = (record.index(0, pos) + 2) & ~1
    if next(segments, None) is not None:
        raise ValueError("Unused translation segments")
    yield english, ukrainian


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Original romfs/message/us/use.gmsg")
    src = parser.parse_args().source.read_bytes()
    if hashlib.sha256(src).hexdigest() != SOURCE_SHA256:
        parser.error("Expected unmodified USA Rev 1 use.gmsg")
    messages = json.loads((HERE / "messages.json").read_text(encoding="utf-8"))
    rows = [(HERE / "glyphs.txt").read_text(encoding="utf-8").rstrip()]
    for i in range(struct.unpack_from("<I", src, 8)[0]):
        key, offset, size = struct.unpack_from("<H10xII", src, 16 + 20 * i)
        uk = messages.get(f"{key:04x}", {}).get("uk")
        for number, (original, translated) in enumerate(pages(src[offset:offset+size], uk), 1):
            letters = "".join(c for c in translated if "А" <= c <= "я" or c in "ҐґІЇієїЄ")
            original = " ".join(original.split())
            if len(letters) >= 3 and original:
                rows.append(f"{letters}\t{key:04X}.{number}  {original}")
    sys.stdout.buffer.write(("\n".join(rows) + "\n").encode())


if __name__ == "__main__":
    main()
