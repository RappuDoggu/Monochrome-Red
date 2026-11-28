"""Extend Ice monotype encounter access in the verified Ground roster build."""
import argparse
from hashlib import sha1
from pathlib import Path

# Map, terrain, one-based slot, level, expected species, replacement species.
# Each edit replaces a duplicate on the same map and keeps the original level.
ENCOUNTERS = [
    (13, "land", 4, 5, 19, 200),     # Route 2: Amaura
    (59, "land", 3, 11, 41, 182),    # Mt. Moon entrance: Sneasel
    (82, "land", 5, 26, 75, 124),    # Rock Tunnel: Jynx
    (26, "land", 4, 48, 70, 160),    # Route 15: Glaceon
    (23, "surf", 3, 45, 79, 87),     # Route 12: Dewgong
]

def apply(source):
    if sha1(source).hexdigest() != "c830aedd250fd4708a11e22386dbf0c523419682":
        raise ValueError("Expected the recovered Ground roster build")
    result = bytearray(source)
    for map_id, terrain, slot, level, old, new in ENCOUNTERS:
        pointer = 0xcd52 + 2 * map_id
        table = 0xc000 + int.from_bytes(result[pointer:pointer + 2], "little") % 0x4000
        if terrain == "surf":
            table += 21 if result[table] else 1
        assert result[table] > 0
        offset = table + 1 + 2 * (slot - 1)
        assert result[offset:offset + 2] == bytes([level, old])
        result[offset + 1] = new
        assert old in result[table + 2:table + 21:2]
    checksum = (sum(result[:0x14e]) + sum(result[0x150:])) & 0xffff
    result[0x14e:0x150] = checksum.to_bytes(2, "big")
    return result

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    data = apply(args.source.read_bytes())
    with args.output.open("xb") as stream:
        stream.write(data)
