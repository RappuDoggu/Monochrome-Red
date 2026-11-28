"""Apply the Ground roster update to the recovered Lapdog 208 checkpoint."""
import argparse
import hashlib
from pathlib import Path

def update(source):
    if hashlib.sha1(source).hexdigest() != "69c72791c82884029ebec39a42ab273cc8ddd183":
        raise ValueError("Expected the Lapdog-208 checkpoint ROM")
    rom = bytearray(source)
    stats = 0x3D * 16384
    for slot, old, new in [(31, (3, 4), (4, 28)), (115, (0, 1), (4, 1))]:
        offset = stats + (slot - 1) * 28
        assert rom[offset] == slot and tuple(rom[offset + 6:offset + 8]) == old
        rom[offset + 6:offset + 8] = bytes(new)

    # Kangaskhan has no evolution entries. The next bytes are level/move pairs.
    address = 0x39406 + (115 - 1) * 2
    pointer = int.from_bytes(rom[address:address + 2], "little")
    pos = 14 * 16384 + pointer % 16384
    assert rom[pos] == 0
    pos += 1
    changes = {(22, 99): 91, (46, 184): 89}  # Rage -> Dig, Outrage -> Earthquake
    while rom[pos]:
        key = tuple(rom[pos:pos + 2])
        if key in changes:
            rom[pos + 1] = changes.pop(key)
        pos += 2
    assert not changes
    checksum = (sum(rom[:0x14E]) + sum(rom[0x150:])) & 0xFFFF
    rom[0x14E:0x150] = checksum.to_bytes(2, "big")
    return rom

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkpoint", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    result = update(args.checkpoint.read_bytes())
    with args.output.open("xb") as output:
        output.write(result)
