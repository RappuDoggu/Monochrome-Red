"""Build the pre-Brock stat playtest from the Monochrome travel checkpoint."""
import argparse
from hashlib import sha1
from pathlib import Path

# Record order is HP, Attack, Defense, Speed, Special.
SPREADS = {
    193: (75, 45, 55, 30, 125),   # Sunflora
    196: (30, 30, 30, 30, 30),    # Sunkern
    199: (65, 55, 95, 35, 80),    # Corsola
    200: (77, 59, 50, 46, 65),    # Amaura
    201: (123, 77, 72, 58, 121),  # Aurorus
    203: (58, 89, 77, 48, 45),    # Tyrunt
    204: (82, 121, 119, 71, 64),  # Tyrantrum
    205: (60, 95, 50, 30, 138),   # Cursola
}


def build(source):
    if sha1(source).hexdigest() != "67a6d5948ffa6030e3e2363fc24374f2fb237731":
        raise ValueError("Expected Monochrome-Travel.gbc")
    rom = bytearray(source)
    for slot, spread in SPREADS.items():
        offset = 0xf4000 + 28 * (slot - 1)
        if rom[offset:offset + 6] != bytes([slot, 45, 45, 45, 45, 45]):
            raise ValueError(f"Unexpected stats in slot {slot}")
        rom[offset + 1:offset + 6] = bytes(spread)
    offset = 0xf4000 + 28 * (90 - 1)
    if rom[offset + 6:offset + 8] != bytes([21, 21]):
        raise ValueError("Expected pure Water Shellder")
    rom[offset + 7] = 25
    checksum = (sum(rom) - sum(rom[0x14e:0x150])) & 0xffff
    rom[0x14e:0x150] = checksum.to_bytes(2, "big")
    return bytes(rom)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    data = build(args.source.read_bytes())
    with args.output.open("xb") as out:
        out.write(data)
