# Eternal Pixel Dungeon — art direction

**Status:** Initial production baseline; subject to revision after the Estranged asset atlas is inspected.  
**Genre / mood:** Dark fantasy roguelike, with a steadily intensifying descent into corruption and the supernatural.  
**Production mode:** Autonomous iteration, maximum five successful renders per asset.

## Core visual identity

Eternal should begin in a recognisable, physically grounded dungeon: old stone, worn masonry, damp passages, rusted iron, bones, dust and restrained torchlight. As the player descends, defeats major bosses and advances through difficulty chapters, the world becomes increasingly hostile and unnatural. Architecture can become distorted, materials can appear diseased or fossilised, and light sources can become spectral. By the later difficulties, the environment should communicate that reality itself is failing.

The escalation must be visible in the art, not just in enemy statistics. Each chapter should still feel like the same world evolving, rather than a disconnected collection of unrelated palettes.

## Pixel-art rules

- Preserve hard pixel edges. No anti-aliasing, blur, soft resampling or sub-pixel detail.
- Use deliberate pixel clusters and clean silhouettes; every pixel should contribute to form, material, lighting or readability.
- Keep a controlled palette per asset family. Prefer hue-shifted ramps over adding many near-identical colours.
- Use consistent top-left lighting unless an asset has a clearly intentional light source.
- Maintain consistent outline weight, scale, perspective and sprite registration across related assets.
- Design for native in-game size first. Details must remain legible at 1× display.
- Floor, wall, pit, door, obstacle and hazard tiles must be distinguishable at a glance and join cleanly with adjacent tiles.
- Visual effects must never obscure tactical information, enemy silhouettes or walkable terrain.
- Keep transparent backgrounds for standalone actors, items and effects unless the brief explicitly calls for an opaque tile.
- Never upscale or downscale a final asset with smoothing. If a size conversion is needed, use nearest-neighbour and validate the result.

## Provisional palette language

These are starting swatches, not a locked global palette. Individual biomes may introduce their own accents while retaining shared value and lighting logic.

| Role | Hex | Intended use |
|---|---|---|
| Deep ink | `#10141B` | Deepest outline and void |
| Obsidian | `#1B2029` | Core shadows |
| Dungeon slate | `#333B48` | Main stone |
| Weathered stone | `#596271` | Lit masonry and edges |
| Cold highlight | `#8793A0` | Small stone highlights |
| Bone | `#B8B09F` | Skeletons, old remains, pale details |
| Rust | `#8D4B3B` | Iron oxidation, wounds, old metal |
| Ember | `#C27A49` | Fire and rare warm focal points |
| Miasma | `#52716F` | Early corruption and toxic growth |
| Arcane violet | `#76649B` | Magic and later supernatural accents |

### Progression palette

1. **Early descent:** slate, muted earth, iron, bone and restrained amber.
2. **Middle descent:** colder shadows, mould-green and miasma teal, oxidised reds and sickly highlights.
3. **Late descent:** violet, spectral blue, bruised magenta and near-black, with carefully rationed high-energy accents.
4. **Higher difficulties:** reuse familiar materials but progressively corrupt their hue, texture, silhouette and environmental context. Keep gameplay readability intact.

## Asset families

- **Terrain / maps:** floor and wall variants, corners, transitions, doors, stairs, pits, water, traps, environmental props and biome tiles.
- **Characters / entities / enemies:** player classes, NPCs, ordinary enemies, elites, bosses and environmental creatures.
- **Items:** weapons, armour, consumables, quest objects, keys, loot and equipment icons.
- **GUI / misc / SFX:** status icons, inventory frames, buttons, projectiles, particles, impact effects and ambient effects.

Related assets must share palette ramps, light direction, edge treatment and scale. A tile set is not complete until adjacency and collision readability are checked.

## Scale and technical baseline

- The actual Estranged atlas and engine tile dimensions are authoritative and must be inspected before final production dimensions are locked.
- A 16×16 tile is the provisional starting study size for Pixel Dungeon-style terrain.
- Compact character references may use approximately 12×15 proportions, but this is not a final EPD sprite specification.
- Keep source jobs, PNGs, spritesheets and GIFs in numbered Gallery revisions. Never replace an earlier revision.
- Every asset brief must state canvas dimensions, transparency, frame count and intended in-game role.
- Run Gallery preflight after a batch and visually inspect native-size output before approval.

## Originality and reference use

The Pixel Art Studio reference board is a study aid. Learn from silhouette clarity, cluster discipline, palette economy, tile adjacency, animation timing and UI legibility; do not reproduce distinctive artwork wholesale. Pixel Dungeon projects are references for mechanics, presentation conventions and asset organisation, not a licence to copy their art. Preserve source attribution and respect each project's licence and usage restrictions.

## Acceptance checklist

- [ ] Correct subject and instantly readable silhouette at native size.
- [ ] Correct canvas dimensions, frame count and transparency.
- [ ] Consistent palette, outline and lighting with its asset family.
- [ ] No blurred, anti-aliased or resampled edges.
- [ ] Tile adjacency and walkability readability verified where applicable.
- [ ] Animation frames align and loop cleanly where applicable.
- [ ] Source job and every revision preserved.
- [ ] Gallery preflight passes; artistic review is recorded separately.
