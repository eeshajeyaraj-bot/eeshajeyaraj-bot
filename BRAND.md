# EB. brand guide

A small system so every repository looks like it belongs to the same person.
Concept: **Quiet luxury meets modern technology** — warm, calm, editorial, never flashy.

## Palette

| Colour | Hex | Use |
|:--|:--|:--|
| Warm Ivory | `#F4EFE6` | Dominant background |
| Soft Sand | `#DED1BF` | Panels, rules, quiet fills |
| Muted Taupe | `#AA9681` | Decoration and fine lines |
| Muted Clay | `#A96F55` | Numerals, the monogram full stop, one accent per image |
| Deep Espresso | `#352B25` | All strong typography, the single dark block per page |

Two derived tints are allowed: `#FAF7F1` (raised cards) and `#6E5F54` (secondary text).
Taupe is decorative only. Do not set text in it, because it is too faint on ivory.

## Typography

| Role | Typeface |
|:--|:--|
| Headings | DM Serif Display |
| Body | DM Sans |
| Technical labels | JetBrains Mono |

GitHub shows SVGs as images and cannot load web fonts, so the generator converts all text to outlines.

## The monogram

`EB.` in DM Serif Display on an espresso tile, with the full stop in clay. On dark backgrounds, swap to an ivory tile with espresso letters. Always keep the full stop.

## Do not

Neon colours, glowing borders, terminal or cyberpunk styling, stock imagery, fake skill bars, or product screenshots that were not taken from the real application.

## Regenerating assets

```bash
pip install fonttools
npm install @fontsource/dm-serif-display @fontsource/dm-sans @fontsource/jetbrains-mono

# header, monogram, navigation tiles, covers and connect banner
python brand/make_assets.py profile

# a banner for a new project repository
python brand/make_assets.py banner \
  --kicker "PROJECT / 03" --title "Project Name" \
  --subtitle "One sentence on what it does." \
  --stack "REACT · SUPABASE" \
  --motif window \
  --out docs/brand/banner.svg
```

Motifs: `window` (an app), `flow` (a process), `code` (scripts and exercises).

## Adding a project to the profile

1. Copy [`brand/PROJECT-README-template.md`](brand/PROJECT-README-template.md) into the project and fill it in. Only describe what the code does.
2. Generate its banner into `docs/brand/banner.svg`.
3. Add real screenshots under `docs/screenshots/` once you have captured them from the running app.
4. Add a project block to the profile README, using the same structure as the existing ones.
5. Check that every link and image path resolves before merging.
