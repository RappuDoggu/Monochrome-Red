"""Give Caterpie Absorb at level 6 in the recovered starter-PC build."""
from pathlib import Path
from hashlib import sha1
import argparse

def update(original):
    if sha1(original).hexdigest() != "111dbe7c22d02a45248899651333dcb9a469ac71":
        raise ValueError("Expected the Monochrome Red starter-PC build")
    rom = bytearray(original)
    table = 0x39406
    def pointer(slot):
        pos = table + 2 * (slot - 1)
        return 0x38000 + int.from_bytes(original[pos:pos + 2], "little") % 0x4000
    expected = {}
    slot = 10
    pos = pointer(slot)
    while True:
        record = original[pointer(slot):pointer(slot + 1)]
        assert record[-1] == 0
        if slot == 10:
            assert record == bytes.fromhex("01 07 0b 00 01 21 01 51 09 2c 00")
            record = record[:-3] + bytes([6, 71]) + record[-3:]
        # An evolutionless species begins with the same zero that ends the
        # preceding learnset. Both records can point into that shared byte.
        if slot > 10 and record[0] == 0:
            pos -= 1
        entry = table + 2 * (slot - 1)
        rom[entry:entry + 2] = (0x4000 + pos % 0x4000).to_bytes(2,"little")
        rom[pos:pos + len(record)] = record
        expected[pos] = record
        pos += len(record)
        if pos == pointer(slot + 1):
            break
        slot += 1
        assert slot < 208
    for offset, record in expected.items():
        assert rom[offset:offset + len(record)] == record
    rom[334:336] = ((sum(rom[:334])+sum(rom[336:]))%65536).to_bytes(2,"big")
    return rom

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    patched = update(args.source.read_bytes())
    with args.output.open("xb") as stream:
        stream.write(patched)
