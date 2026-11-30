"""Package the recovered Monochrome Red build for players. Requires Floating IPS."""
import argparse
import hashlib
import subprocess
import tempfile
from pathlib import Path

def sha1(path):
    return hashlib.sha1(path.read_bytes()).hexdigest()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("red", type=Path)
    parser.add_argument("monochrome", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--flips", default="flips")
    args = parser.parse_args()
    if sha1(args.red) != "ea9bcae617fdf159b045185467ae58b2e4a48b9a":
        parser.error("Expected a clean English Pokemon Red ROM (USA, Europe)")
    if sha1(args.monochrome) != "64b278c4df082d0c4e2e7b269c7a071c64e2b84b":
        parser.error("Expected the Monochrome pre-Brock stat checkpoint")
    if args.output.suffix.lower() != ".bps" or args.output.exists():
        parser.error("Choose a new .bps output filename")
    with tempfile.TemporaryDirectory() as temp:
        patch = Path(temp) / "Monochrome-Red.bps"
        check = Path(temp) / "roundtrip.gb"
        subprocess.run([args.flips, "--create", "--bps", args.red, args.monochrome, patch], check=True)
        subprocess.run([args.flips, "--apply", patch, args.red, check], check=True)
        if check.read_bytes() != args.monochrome.read_bytes():
            raise ValueError("Patched output differs from the checkpoint")
        with args.output.open("xb") as output:
            output.write(patch.read_bytes())

if __name__ == "__main__":
    main()
