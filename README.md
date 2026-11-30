# Pokémon Monochrome Red

Monochrome Red is a Kanto hack by lapdog built around a curated 208-species Pokédex for monotype runs.

- [Monochrome Pokédex — all 208 species, types and base stats](docs/pokedex.md)
- [Current pre-Brock encounters by type](docs/before-brock.md)
- [Opening route and Faithful edition proposals](docs/optional-areas.md)
- [Implementation and playtest checklist](IMPLEMENTATION.md)
- [Patch build scripts](lapdog/)

## Playing on an emulator or flash cartridge

[Download Monochrome-Red.bps](https://raw.githubusercontent.com/RappuDoggu/Monochrome-Red/master/patches/Monochrome-Red.bps) and apply it once to a clean English Pokémon Red Version (USA, Europe) ROM. In Floating IPS, select **Apply Patch**, choose the BPS, choose your original Red ROM, and save the resulting game under a new filename. Open that file in your emulator. Players do not need RGBDS.

- Base ROM SHA-1: `ea9bcae617fdf159b045185467ae58b2e4a48b9a`
- Patched ROM SHA-1: `64b278c4df082d0c4e2e7b269c7a071c64e2b84b`

The other patches in this directory are upstream Red++ variants. Monochrome Red already includes its base changes.

In a Pokédex data entry, press **Select** for evolution details. Press **A** for the next branch or **B** to exit.

On the first party stats screen, press **Up/Down** to change Pokémon or **Select** to view individual DVs. Press A, B or Select to return from DVs. Face a cuttable tree and press A to use Cut with the Cascade Badge and a party member that knows the move. Repeat Repel uses the weakest available strength first.

## Choosing a starter

Before visiting Oak, use the PC upstairs at home. Select a type and its listed Pokémon, then collect the reserved ball in the lab. You can change the reservation at the PC until pickup. Selecting Standard Trio or skipping the PC gives the usual choice. Squirtle is pure Water.

## Packaging the current checkpoint

With [Floating IPS](https://github.com/Sir-Walrus/Flips) on PATH and Python 3 installed, run:

```sh
python lapdog/ice_encounters.py Lapdog-Ground.gbc Monochrome-Ice.gbc
python lapdog/starter_pc.py Monochrome-Ice.gbc Monochrome-PC.gbc
python lapdog/caterpie_absorb.py Monochrome-PC.gbc Monochrome-Absorb.gbc
python lapdog/dex_evolution.py Monochrome-Absorb.gbc Monochrome-Dex.gbc
python lapdog/party_field.py Monochrome-Dex.gbc Monochrome-Travel.gbc
python lapdog/pre_brock_stats.py Monochrome-Travel.gbc Monochrome-Stats.gbc
python lapdog/package_patch.py pokered.gb Monochrome-Stats.gbc Monochrome-Red.bps
```

The packager checks both inputs, applies the new patch to a fresh copy of Red in a temporary directory, and compares the result byte for byte against the recovered build. Publish the resulting BPS. The target checkpoint is maintained separately while its changes are recovered into assembly source.

## Project history

Monochrome Red is built on Red++ v3 and the [Pokémon Red disassembly](https://github.com/pret/pokered). Many assembly files retain their upstream commit dates. The current patch includes recovered ROM changes that are still being ported back to assembly. Use the [Monochrome Pokédex](docs/pokedex.md) for species slots and types in the playable build. [FEATURES.md](FEATURES.md) and [INSTALL.md](INSTALL.md) document the inherited Red++ project.
