# Eternal Pixel Dungeon — art direction

**Status:** Brand baseline for release 0.0.0.5.  
**Product identity:** Eternal Pixel Dungeon (EPD).  
**Brand concept:** The Obsidian Reliquary.  
**Core line:** The depths remember.  
**Genre / mood:** Dark-fantasy, grid-based roguelike. Ancient, monumental, restrained and increasingly uncanny.

## Core visual identity

Eternal Pixel Dungeon should feel like an ancient place sealed beneath the world. Its visual language is built from monumental dark stone, weathered masonry, relic metal, old bone, restrained ember light and a narrow spectral glow that draws the eye downward.

The world begins physically grounded and becomes increasingly corrupted and supernatural with descent, boss victories and higher difficulty chapters. The progression must be visible in materials, lighting, silhouettes and environmental details, not only enemy statistics. Each chapter should feel like the same world changing rather than a disconnected collection of palettes.

Avoid generic neon fantasy, excessive ornament, cute/cartoon proportions and visual noise that competes with tactical information.

## Brand mark — the Reliquary Sigil

The primary mark is a compact, symmetrical ancient descent-gate formed from dark stone and worn relic-gold, with a narrow spectral-teal light descending through its centre.

- Use the mark without text for app icons and compact interface contexts.
- Use the complete product name, **Eternal Pixel Dungeon**, in title and long-form contexts.
- The stacked title lockup may use ETERNAL above PIXEL DUNGEON; it is still one game name.
- Keep the symbol readable at 48px and below. Avoid fine linework, microtext and decorative clutter.
- The master pixel-art render is submitted as Inbox/jobs/epd-brand-sigil-001.json. Only state=completed plus verified revision files means the asset is rendered. The Android vector mark is a scalable platform fallback, not proof that the Gallery render has completed.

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

## Canonical palette

| Role | Hex | Intended use |
|---|---|---|
| Void | #080B11 | Deepest outline and negative space |
| Night | #0C1119 | Primary brand background |
| Obsidian | #111923 | Core shadows and panels |
| Basalt | #202C38 | Main dark stone |
| Slate | #354553 | Stone midtone |
| Weathered stone | #566878 | Lit masonry and edges |
| Bone | #D8C9A7 | Remains and readable light text |
| Relic gold | #B58A4C | Primary brand accent |
| Pale gold | #E7C98B | Small focal highlights |
| Ember | #C66B46 | Fire, danger and rare warm points |
| Deep teal | #245D58 | Corruption and spectral shadow |
| Spectral teal | #4F9E8B | Secondary brand accent |
| Pale spectral | #9AD9C2 | Rare magical highlight |
| Late-depth violet | #76649B | Later supernatural accents |

### Progression palette

1. **Upper depths:** slate, muted earth, iron, bone and restrained ember light.
2. **Middle depths:** colder shadows, mould-green and miasma teal, oxidised reds and sickly highlights.
3. **Lower depths:** spectral teal, bruised violet, near-black and carefully rationed high-energy accents.
4. **Higher difficulties:** reuse familiar materials but progressively corrupt hue, texture, silhouette and environmental context. Keep gameplay readability intact.

## Typography and interface

- Use the existing crisp pixel font for in-game title and interface text.
- Use bone or pale gold for the primary title; spectral teal is a secondary accent.
- Secondary copy should use weathered stone, not bright white.
- Use uppercase sparingly for short labels and the title lockup.
- Keep gameplay information readable before decoration.
- Use dark stone surfaces, restrained gold borders and carefully rationed teal focus states.
- Make button states, selection, warnings and disabled states distinct without relying on colour alone.
- Do not recolour every inherited sprite sheet indiscriminately. Rebuild related asset families coherently and validate at native scale.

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
