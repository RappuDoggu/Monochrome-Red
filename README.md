# Pokémon Monochrome Red

Monochrome Red is a Kanto hack by lapdog built around a curated 208-species Pokédex for monotype runs.

[Implementation checklist](IMPLEMENTATION.md)

## Playing on an emulator or flash cartridge

[Download Monochrome-Red.bps](https://raw.githubusercontent.com/RappuDoggu/Monochrome-Red/master/patches/Monochrome-Red.bps) and apply it once to a clean English Pokémon Red Version (USA, Europe) ROM. In Floating IPS, select **Apply Patch**, choose the BPS, choose your original Red ROM, and save the resulting game under a new filename. Open that file in your emulator. Players do not need RGBDS.

- Base ROM SHA-1: `ea9bcae617fdf159b045185467ae58b2e4a48b9a`
- Patched ROM SHA-1: `67a6d5948ffa6030e3e2363fc24374f2fb237731`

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
python lapdog/package_patch.py pokered.gb Monochrome-Travel.gbc Monochrome-Red.bps
```

The packager checks both inputs, applies the new patch to a fresh copy of Red in a temporary directory, and compares the result byte for byte against the recovered build. Publish the resulting BPS. The target checkpoint is maintained separately while its changes are recovered into assembly source.

## Upstream project

The documentation below describes the archived Red++ v3 base and its original build options.

# Pokémon Red++ v3

This is based on the [**Pokémon Red Disassembly**][pokered]

Red++ serves as an updated version of Pokémon Red.

It fixes a lot of bugs leftover from original Red and Blue, as well as adding new features.

# You can download IPS patch files [**here**](patches/). Apply them to a normal Red Version rom. Just apply whichever patch you want.

The source code builds two versions, a "Normal" version and a "Hard" version. The only difference is the level curve.
"pokered.gbc" is the Normal version, "pokeblue.gbc" is the Hard version. There is also the option to build either version with snowy graphics.

For a list of features, check out [**FEATURES.md**](FEATURES.md).

* To see a list of all Pokémon included, look [**here**](constants/pokemon_constants.asm).
* To see Pokémon skill sets and evolutions, look [**here**](data/evos_moves.asm).
* To see what the TMs/HMs teach, and where to find them, look [**here**](data/tms.asm).
* To see a list of Move Tutor moves, and where to find them, look [**here**](data/move_tutors.asm)
* To see Pokémon base stats, which TMs and which Move Tutors they learn, look [**here**](data/baseStats/).
* To see which Pokémon are found in the wild in each area, look [**here**](data/wildPokemon/).
* To see a list of Pokémon you can find via Headbutting trees, look [**here**](data/wildPokemon/tree_mons.asm).
* To see all the In-Game Trades and where they are found, look [**here**](data/trades.asm).



## Frequently Asked Questions

### Q: Are all Pokémon available?
A: Yes, all 208 Pokémon that are included in the game are available without needing to trade with another person or abusing Wonder Trade.

### Q: Which Pokémon are in Wonder Trade?
A: Every Pokémon that isn't legendary can appear in Wonder Trade, but you will only find Pokémon that can legally exist at the same level as the one you offered for the trade.

### Q: How do you get Dive?
A: Dive is not available because the functionality hasn't been added yet. It will be in v4.

### Q: Where is the Move Deleter?
A: The house between Fuchsia City's Gym and Pokémon Center.

### Q: Where is the Move Relearner?
A: Same house as the Move Deleter.

### Q: Where do I find Shiny Pokémon?
A: The only "Event Shiny" for now is the Magikarp you buy in the Mt. Moon Pokécenter, but all other Pokémon have the same chance to be shiny as in [**Polished Crystal v2**][polished]. Also, breeding at the Daycare is slightly more likely, due to the Day Care Man's Ditto being shiny.

### Q: Is Fairy type in this?
A: Yes, Dark Steel and Fairy are all in, and type strengths/weaknesses match Gen 6.

### Q: Can I go to Johto?
A: There is only Kanto for now. Johto is part of the ongoing copy of v4 in the main repo.

### Q: Will you add so-and-so feature?
A: Maybe!


For help, questions, or to generally keep up with development, check out the [**Lunaverse Discord**][lunaverse].



## Setting up your own version

To set up the repository, see [**INSTALL.md**](INSTALL.md). This way you can build the latest dev version for yourself, or use it as a starting point for your own hack.
It is advisable to check the main Pokered repository as well for more info.

After setting up the repository, you'll want to download the current release of [**Polished Map**][polishedmap] by Rangi if you want to edit maps.



## See also

* [**Pokémon Polished Crystal**][polished] by Rangi.
* [**Pokémon RedStar/BlueStar**][redstarbluestar] by Rangi.
* [**Pokémon Orange**][orange] by Pia Carrot.



[polished]: http://github.com/rangi42/polishedcrystal
[polishedmap]: https://github.com/rangi42/polished-map
[redstarbluestar]: https://github.com/Rangi42/redstarbluestar
[orange]: https://github.com/PiaCarrot/pokeorange
[pokered]: https://github.com/pret/pokered
[lunaverse]: https://discord.gg/SQwkd7r
