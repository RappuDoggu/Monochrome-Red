# Monochrome Red implementation checklist

Checked items are present in the published patch. Unchecked items include implementation, verification, and open design decisions. The final section lists optional ideas.

## 1. Pokédex and monotype availability

- [x] Lock the recovered 208 species and repair the species record layout.
- [x] Keep Rhyperior Rock/Steel. Give Nidoqueen Ground/Fairy and Kangaskhan Ground/Fighting. Give Kangaskhan Dig and Earthquake by level.
- [x] Place Dratini on Route 1 and Tyrunt on Route 22 before Brock. Place Corsola on Route 11 before Gym 7.
- [x] Add five Ice encounters. Alongside Route 1 Sandshrew, the roster now offers Steel, Rock, Dark, Psychic, Normal and Water partners for Ice. See the route table below.
- [ ] For each of the 18 types, list each independent family, its type **at capture**, its final typing, earliest encounter and evolution requirements. Flag any off-type training, mutually exclusive choices or limited items.
- [ ] For each badge, verify the player can reach enough families to fill the active cap. At six slots, show a team with six different secondary types. Pure types are legal alternatives. Record fully evolved coverage separately.
- [ ] Verify actual gates, encounter rates, stone supplies, move evolutions, time requirements and level ceilings in the game. Count gifts, fossils, trades, fishing and field moves where they provide a reliable path.
- [ ] Close remaining gaps with existing Kanto families, regional forms or encounter changes. Choose additional evolutions and Alolan variants individually within the 208 slots. Phanpy and Donphan are absent from this roster.
- [ ] Resolve a base-stat anomaly before balancing Brock. The shipped ROM gives Sunflora, Sunkern, Corsola, Amaura, Aurorus, Tyrunt, Tyrantrum and Cursola 45 in every base stat. Confirm intended values for their custom forms. Rock playtest results for Amaura and Tyrunt depend on this decision.
- [ ] Review stats, sprites, palettes, learnsets, TMs and tutors for changed forms. Give retyped species useful attacks during the part of the game when players can catch them.

| Ice family | First planned location on this route | Ice partner |
|---|---|---|
| Sandshrew | Route 1 grass | Steel |
| Amaura | Route 2 grass | Rock |
| Sneasel | Mt. Moon entrance floor | Dark |
| Jynx | Rock Tunnel entrance floor | Psychic |
| Glaceon | Route 15 grass | Normal |
| Dewgong | Route 12, Surf | Water |

The five new encounter slots were read back from the ROM. Badge timing still needs an in-game route check.

## 2. Starters, gyms and difficulty

- [x] Starter design approved. Use Oak’s original trio by default or reserve one designated starter by type on the bedroom PC before visiting Oak. A classic player may still box the starter after the first catch. All species remain eligible for ordinary acquisition.
- [x] Publish the starter selector and Oak reservation. An instrumented emulator check covers the selector dispatch, bank restoration, preview species and acceptance identity for all 19 settings.
- [x] Exercise the bedroom selector and cancel/reselection, battery save and reload, Gastly pickup and first rival battle, plus classic Squirtle pickup and battle.
- [x] Approved starter roster: Bug Caterpie, Dark Houndour, Dragon Dratini, Electric Pikachu, Fairy Clefairy, Fighting Machop, Fire Charmander, Flying Pidgey, Ghost Gastly, Grass Bulbasaur, Ground Cubone, Ice Sandshrew, Normal Eevee, Poison Nidoran♂, Psychic Drowzee, Rock Geodude, Steel Magnemite, Water Squirtle.
- [x] Restore Squirtle to pure Water in the released patch.
- [ ] Gate the badges in order: Brock, Misty, Surge, Erika, Koga, Sabrina, Blaine, Giovanni. Keep optional exploration accessible where it cannot bypass a badge.
- [ ] Implement gym party caps. Brock 2, Misty 3, Erika 4, Koga 5, Sabrina onward 6. Decide Surge’s cap and whether wild battles and ordinary trainers use different limits.
- [ ] Playtest existing leader teams before considering roster changes. Set each level ceiling. Confirm whether leader team sizes mirror the player caps. Allow a larger collection by Cerulean so the player can choose which three face Misty.
- [ ] Enforce level caps for battle experience and Rare Candies. Decide how an already-overlevel Pokémon is handled. Keep cap information visible before a gym battle.
- [ ] Play through leaders with several teams, including an unfavorable monotype matchup. Check for multiple practical wins with moves and items available at that badge.

## 3. Types, moves and battle engine

- [x] The recovered dex includes Fairy, Dark and Steel species.
- [x] Keep the inherited per-move physical/special split.
- [x] Exercise battle stat selection for paired Ground, Dark, Ghost and Dragon moves. Ground and Fighting both quadruple damage against Rock/Steel Rhyperior.
- [ ] Audit the intended type chart against battle damage, immunities, dual-type multiplication and same-type attack bonus.
- [ ] Select new moves and wire their effects, power, accuracy, PP, text, animations, AI use and distribution. Review existing custom moves before spending new slots.

## 4. Pokédex, party and travel

- [x] Add evolution details for all 208 entries. Select opens the page, A advances through branches, and B exits. The rendered text for all 225 pages was checked in an instrumented emulator.
- [x] Show all four stored DVs and derived HP DV. Up/Down changes members on the first party stats page.
- [x] Direct Cut checks facing tile, party move and Cascade Badge.
- [x] Verify normal, Super and Max Repel priority, decline, last item and an empty bag. Repair Super and Max item dispatch.

## 5. Kanto maps, art and writing

- [x] Replace the opening splash with the selected artwork and “a romhack by lapdog” credit. Preserve upstream attribution in the repository.
- [ ] Review the title screen for Monochrome Red branding, then update species, trainer and map palettes with Red++ as the visual reference.
- [ ] Plan small optional areas branching from Viridian City or Pewter City. Audit the pre-Brock type gaps first, choose habitats for the missing encounters, then build outward from that first badge. Keep both locations open until the route draft.
- [ ] Draft the badge route on a map before changing layouts. Mark encounter habitats, HM gates, shortcuts, return trips and optional areas through Cerulean. Build optional areas after the core progression works.
- [ ] Add NPC dialogue and optional themed trainer battles. Candidate themes include history, literature and Armored Core. Select teams, placement and dialogue for each.
- [ ] Decide how to present the Marowak/Kangaskhan and Erika/Violet ideas as in-world rumors or reinterpretations. A new evolution would require a separate roster decision.

## 6. Source and release

- [x] Publish a single BPS for clean English Pokémon Red, with a player download and expected checksums. Verify the patched output byte for byte.
- [ ] Recover the remaining custom changes into the fork’s assembly and data files so a source build can reproduce the published ROM.
- [ ] Exercise new-game progression, representative monotype teams, save/reload, evolutions, battle UI and the mandatory badge sequence. Keep technical boot checks separate from gameplay results.

## Optional engine decisions

- [ ] **Abilities:** choose whether to add a small set of passive effects. Define activation timing, battle messages and which species receive them.
- [ ] **Three reserve slots:** decide whether to allow field swaps. If adopted, define healing, experience, PC overflow, save storage and when a gym roster locks.
- [ ] **Speedup with normal audio:** prototype ROM-controlled fast play and test audio timing. Assess emulator-controlled fast-forward separately, since the emulator owns its playback speed.

[Current Pokédex](docs/pokedex.md) · [Pre-Brock encounter audit](docs/before-brock.md) · [Optional area drafts](docs/optional-areas.md)
