---
name: raster-to-svg
description: >-
  Converts raster images (PNG, JPG, WebP, etc.) to SVG using VTracer and the
  raster-to-svg CLI. Use when vectorizing images, tracing bitmaps to SVG,
  converting logos/icons to vector, or when the user mentions raster-to-svg,
  image tracing, or PNG/JPG to SVG.
---

# Raster to SVG

Vectorize raster images with the [raster-to-svg](https://github.com/andreortiz82/raster-to-svg) CLI (VTracer).

## Tool location

| Context | Path |
| ------- | ---- |
| CURSOR workspace | `projects/raster-to-svg/` |
| Not cloned yet | `gh repo clone andreortiz82/raster-to-svg projects/raster-to-svg` |

## Workflow

1. **Ensure environment** — Python **3.10–3.13** only (3.14+ crashes VTracer):
   ```bash
   cd projects/raster-to-svg
   python3.12 -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Stage input** — copy or place rasters in `images/`, or pass a file/folder path as an argument.

3. **Pick a preset** (default `poster`):

   | Preset | Use for |
   | ------ | ------- |
   | `poster` | Flat graphics, posters, illustrations (default) |
   | `bw` | Line art, logos, high-contrast monochrome |
   | `photo` | Photos and complex color imagery |

4. **Run conversion** — output always lands in `svg/`:
   ```bash
   # Batch: all images in images/ → svg/
   python raster_to_svg.py

   # Single file
   python raster_to_svg.py images/logo.png

   # Line art
   python raster_to_svg.py images/logo.png -p bw
   ```

5. **Report** — list written files under `svg/` and note preset used.

## When working from another project

- Copy the source image into `projects/raster-to-svg/images/`, or pass its absolute path:
  ```bash
  python raster_to_svg.py /path/to/asset.png -p bw
  ```
- Deliver the result from `projects/raster-to-svg/svg/<name>.svg`.

## Tuning (optional)

Only when output quality needs adjustment:

```bash
python raster_to_svg.py images/logo.png --filter-speckle 8 --color-precision 4 --path-precision 2
```

## Constraints

- Supported inputs: PNG, JPG, JPEG, WebP, BMP, GIF, TIF, TIFF
- Best for logos, icons, and simple graphics — dense photos produce large SVGs
- `images/*` and `svg/*` are gitignored in the repo; do not commit generated assets unless asked

## Do not

- Reimplement tracing inline — use `raster_to_svg.py`
- Use Python 3.14+ for VTracer
- Write SVG output outside the `svg/` folder
