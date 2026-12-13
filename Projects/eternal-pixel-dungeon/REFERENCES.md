# Eternal Pixel Dungeon — project references

This file records inspiration and technical sources for EPD's original visual identity. It is not a permission list. Study principles and implementation conventions; do not copy distinctive art, sprites, maps, UI or other protected expression.

## Canonical brand identity

The product name remains **Eternal Pixel Dungeon**. The current visual identity is the **Obsidian Reliquary**, with the core line **The depths remember.** Follow the game's canonical [brand guide](https://github.com/LordAzrath/Eternal-Pixel-Dungeon/blob/main/BRAND_GUIDE.md) and this project's [art direction](ART_DIRECTION.md). The Reliquary Sigil is an original descent-gate mark in dark stone, relic-gold and spectral teal. Its source render job is `Inbox/jobs/epd-brand-sigil-001.json`; verify its completed status and revision output before treating it as a finished master asset.

## Visual direction

The canonical project art direction is [ART_DIRECTION.md](ART_DIRECTION.md). The intended progression is grounded dark fantasy at the beginning, growing more corrupted and supernatural with descent, boss victories and higher difficulty chapters.

## Gallery study board

Read the relevant category before producing a substantial asset batch:

- [Items — 25 examples](../../References/Pixel-Art/01-Items.md)
- [Characters / Entities / Enemies — 25 examples](../../References/Pixel-Art/02-Characters-Entities-Enemies.md)
- [Actual Terrain / Maps — 25 examples](../../References/Pixel-Art/03-Terrain-Maps.md)
- [GUI / Misc / SFX — 25 examples](../../References/Pixel-Art/04-GUI-Misc-SFX.md)
- [Reserved slots 101–125](../../References/Pixel-Art/05-Reserved-Slots.md) — intentionally unfilled; use only when a useful anti-example or special technique is identified.

The board contains 100 positive examples and 25 reserved slots. Its embedded examples are attributed in the repository-wide [reference index](../../References/README.md). The cited mirror identifies the selected packs as Kenney CC0 assets; verify the original pack and licence again before any asset is imported. Use these examples to study cluster shape, scale, material separation, tile transitions, animation and interface clarity.

## Pixel Dungeon projects — design and implementation references

| Project | Source | Study focus |
|---|---|---|
| Original Pixel Dungeon | https://github.com/watabou/pixel-dungeon | Foundational grid presentation, compact sprites, tile readability and classic dungeon atmosphere. |
| Shattered Pixel Dungeon | https://github.com/00-Evan/shattered-pixel-dungeon | Expanded systems, UI hierarchy, item and enemy presentation, asset organisation. Reference only; do not reuse its artwork. |
| Estranged Pixel Dungeon | https://github.com/ijulee/estranged-pixel-dungeon | Provisional codebase, module structure, original sprite conventions and asset integration. Inspect the actual atlas before locking dimensions. |
| Yet Another Pixel Dungeon | https://github.com/ConsideredHamster/YetAnotherPixelDungeon | Alternate mechanics and presentation choices. |
| Re-ARranged Pixel Dungeon | https://github.com/Hoto-Mocha/Re-ARranged-Pixel-Dungeon | Alternative content and dungeon presentation. |
| Sprouted Pixel Dungeon | https://github.com/dachhack/SproutedPixelDungeon | Expanded enemy/item catalogue and large-scale content organisation. |
| Darkest Pixel Dungeon | https://github.com/egoal/darkest-pixel-dungeon | Dark atmosphere, custom tiles, level themes and environmental presentation. |
| SPecial Surprise Pixel Dungeon | https://github.com/hmdzl001/SPS-PD | Expanded spritesheets, enemies, items and effects. |
| Unleashed Pixel Dungeon | https://github.com/FthrNature/unleashed-pixel-dungeon | Additional sprite and content organisation patterns. |

These projects are research references, not a requirement to combine every mechanic. EPD must develop a coherent identity and original assets.

## Technical and production references

- Gallery engine: https://github.com/LordAzrath/Gallery
- Gallery's shared technical reference index: [References/README.md](../../References/README.md)
- Pixel Art Studio workflow: [CHATGPT.md](../../CHATGPT.md)
- Pixel Art Studio V6 workbench: [docs/V6-FINAL.md](../../docs/V6-FINAL.md)
- Pixelorama: https://orama-interactive.itch.io/pixelorama

## Reference log

| Added (UTC) | Type | Title | URL | Notes / intended use |
|---|---|---|---|---|
| 2026-12-13 | visual / technical | Gallery curated pixel-art study board | https://github.com/LordAzrath/Gallery/tree/main/References/Pixel-Art | Study silhouettes, pixel clusters, palettes, tile adjacency, UI and effects. Not a source of automatically reusable EPD artwork. |
| 2026-12-13 | technical | Original Pixel Dungeon | https://github.com/watabou/pixel-dungeon | Foundational grid and sprite conventions. |
| 2026-12-13 | technical | Estranged Pixel Dungeon | https://github.com/ijulee/estranged-pixel-dungeon | Provisional source base; preserve a clean original copy and inspect package/build setup before modifications. |
| 2026-12-13 | technical | Darkest Pixel Dungeon | https://github.com/egoal/darkest-pixel-dungeon | Study dark environmental progression and level presentation. |
| 2026-12-13 | visual / technical | Kenney 2D asset pack mirror | https://github.com/Tiddybub/2d-assets | The Gallery board identifies the selected packs as CC0; verify source pack attribution/licence before importing. |

## Open reference tasks

- [ ] Inspect the exact Estranged sprite atlas and confirm native tile, actor and UI dimensions.
- [ ] Verify source/licence details for each mod before borrowing any code or binary asset.
- [ ] Add only high-value, directly relevant visual references; keep the 25 reserved Gallery slots unfilled unless a reference teaches a specific lesson.
- [ ] Add biome-specific references as the game's regions are defined.
