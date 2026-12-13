# Pixel Art Studio — reference library

This is the repository-wide reference index. Keep reusable technical references here; keep project-specific inspiration and source notes in each project's `Projects/<slug>/REFERENCES.md`.

## Reference policy

- Record the source, author/organisation where known, URL, access date and what is useful about it.
- Distinguish factual/technical references from visual inspiration.
- Describe the principle being learned (silhouette, palette, animation timing, readability, material rendering) rather than copying a protected image or distinctive design.
- Respect licences, attribution requirements and platform terms. A URL is not permission to reproduce an asset.
- Prefer primary documentation, original artists' portfolios, official engine docs and clearly licensed resources.
- Do not place secrets, private user data or credentials in reference files.

## Technical references

| Topic | Resource | URL | Use |
|---|---|---|---|
| Pillow image processing | Pillow documentation | https://pillow.readthedocs.io/ | Image formats, palettes, transparency and animation APIs |
| PNG format | PNG specification overview | https://www.w3.org/TR/png-3/ | PNG structure and alpha-channel behaviour |
| GIF format | GIF89a specification | https://www.w3.org/Graphics/GIF/spec-gif89a.txt | Frame timing, disposal and palette limitations |
| GitHub Actions | Workflow documentation | https://docs.github.com/actions | CI and automated validation |
| Pixelorama | Official project | https://orama-interactive.itch.io/pixelorama | Pixel-art editing and import/export workflow |

## Pixel-art study topics

- Pixel clusters and deliberate edge transitions.
- Silhouette readability at native resolution.
- Limited palettes, value grouping and hue shifting.
- Consistent outline weight and selective outlining.
- Animation arcs, timing, holds and loop closure.
- Sprite pivots, frame registration and tileset adjacency.

Add vetted reusable references below. Project-specific sources belong in the individual project's `REFERENCES.md`.

## Curated references

_Add sources with a short note explaining their relevance._


## Pixel-art reference board

A curated visual study library with **100 positive examples** across four categories, arranged as five themes of five images each. **25 additional slots are deliberately reserved** for anti-examples, special mentions and future additions.

- [Items](Pixel-Art/01-Items.md)
- [Characters / Entities / Enemies](Pixel-Art/02-Characters-Entities-Enemies.md)
- [Actual Terrain / Maps](Pixel-Art/03-Terrain-Maps.md)
- [GUI / Misc / SFX](Pixel-Art/04-GUI-Misc-SFX.md)
- [25 reserved slots](Pixel-Art/05-Reserved-Slots.md)

### Image source and licensing

The embedded PNGs are hosted by [Tiddybub/2d-assets](https://github.com/Tiddybub/2d-assets), a curated mirror of CC0 asset packs. The selected packs are by **Kenney** and are identified in that repository's catalogue and per-pack source notes. The gallery hotlinks the source images rather than duplicating binary files in this repository, keeping the reference section lightweight. Verify the original pack's source and licence before importing any art into a project.
