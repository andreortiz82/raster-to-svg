# raster-to-svg

Convert raster images (PNG, JPG, WebP, etc.) to SVG using [VTracer](https://github.com/visioncortex/vtracer).

Drop source images into `images/`, run the script, and find vector output in `svg/`.

## Setup

Requires **Python 3.10–3.13** (VTracer’s native extension may crash on 3.14+).

```bash
git clone https://github.com/andreortiz82/raster-to-svg.git
cd raster-to-svg
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
# Batch convert everything in images/ → svg/ (default preset: poster)
python raster_to_svg.py

# Single file → svg/
python raster_to_svg.py images/logo.png

# Line art / logos
python raster_to_svg.py images/logo.png -p bw

# Photos
python raster_to_svg.py images/photo.jpg -p photo
```

### Presets

| Preset   | Default | Best for                                     |
| -------- | ------- | -------------------------------------------- |
| `poster` | yes     | Flat graphics, posters, illustrations        |
| `photo`  |         | Photos and complex color imagery             |
| `bw`     |         | Black-and-white line art, logos, high contrast |

### Optional tuning

```bash
python raster_to_svg.py images/logo.png --filter-speckle 8 --color-precision 4 --path-precision 2
```

## Project layout

```text
raster-to-svg/
├── .cursor/skills/raster-to-svg/   # Cursor Agent Skill
├── images/          # input rasters (gitignored)
├── svg/             # generated SVGs (gitignored)
├── raster_to_svg.py
└── requirements.txt
```

## Cursor skill

A Cursor Agent Skill ships with this repo at `.cursor/skills/raster-to-svg/SKILL.md`. It is also installed globally at `~/.cursor/skills/raster-to-svg/` for use across projects.

## Notes

- Vectorization works best on logos, icons, and simple graphics. Dense photos produce large SVGs with many paths.
- For monochrome artwork, `-p bw` is faster and usually cleaner than the color presets.
- Supported input formats: PNG, JPG, JPEG, WebP, BMP, GIF, TIF, TIFF.
