#!/usr/bin/env python3
"""Convert raster images (PNG, JPG, etc.) to SVG vector graphics."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import vtracer

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_INPUT_DIR = SCRIPT_DIR / "images"
OUTPUT_DIR = SCRIPT_DIR / "svg"

RASTER_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif", ".tif", ".tiff"}

PRESETS: dict[str, dict[str, object]] = {
    # Full-color photos and complex imagery.
    "photo": {
        "colormode": "color",
        "hierarchical": "stacked",
        "mode": "spline",
        "filter_speckle": 4,
        "color_precision": 6,
        "layer_difference": 16,
        "corner_threshold": 60,
        "length_threshold": 4.0,
        "max_iterations": 10,
        "splice_threshold": 45,
        "path_precision": 3,
    },
    # Flat graphics, posters, and illustrations with fewer colors.
    "poster": {
        "colormode": "color",
        "hierarchical": "stacked",
        "mode": "spline",
        "filter_speckle": 8,
        "color_precision": 4,
        "layer_difference": 24,
        "corner_threshold": 60,
        "length_threshold": 4.0,
        "max_iterations": 10,
        "splice_threshold": 45,
        "path_precision": 3,
    },
    # Black-and-white line art, logos, and high-contrast drawings.
    "bw": {
        "colormode": "binary",
        "hierarchical": "stacked",
        "mode": "spline",
        "filter_speckle": 4,
        "corner_threshold": 60,
        "length_threshold": 4.0,
        "max_iterations": 10,
        "splice_threshold": 45,
        "path_precision": 3,
    },
}


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert raster images to SVG vector files using VTracer.",
    )
    parser.add_argument(
        "input",
        nargs="?",
        type=Path,
        help=(
            "Input image or folder. "
            f"Omit to batch-convert all images in {DEFAULT_INPUT_DIR.name}/"
        ),
    )
    parser.add_argument(
        "-p",
        "--preset",
        choices=sorted(PRESETS),
        default="poster",
        help="Tracing preset (default: poster)",
    )
    parser.add_argument(
        "--colormode",
        choices=("color", "binary"),
        help="Override preset color mode",
    )
    parser.add_argument(
        "--filter-speckle",
        type=int,
        metavar="N",
        help="Remove speckles smaller than N×N pixels",
    )
    parser.add_argument(
        "--color-precision",
        type=int,
        metavar="N",
        help="Bits per RGB channel used for color clustering (1–8)",
    )
    parser.add_argument(
        "--path-precision",
        type=int,
        metavar="N",
        help="Decimal places in SVG path coordinates",
    )
    return parser.parse_args(argv)


def is_raster_image(path: Path) -> bool:
    return path.is_file() and path.suffix.lower() in RASTER_SUFFIXES


def collect_images(path: Path) -> list[Path]:
    if not path.exists():
        raise FileNotFoundError(f"Input not found: {path}")

    if path.is_file():
        if not is_raster_image(path):
            raise ValueError(f"Unsupported image format: {path}")
        return [path]

    images = sorted(
        image for image in path.iterdir() if is_raster_image(image)
    )
    if not images:
        raise FileNotFoundError(f"No raster images found in {path}")
    return images


def resolve_output_path(image_path: Path) -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    return OUTPUT_DIR / f"{image_path.stem}.svg"


def build_options(args: argparse.Namespace) -> dict[str, object]:
    options = dict(PRESETS[args.preset])

    if args.colormode is not None:
        options["colormode"] = args.colormode
    if args.filter_speckle is not None:
        options["filter_speckle"] = args.filter_speckle
    if args.color_precision is not None:
        options["color_precision"] = args.color_precision
    if args.path_precision is not None:
        options["path_precision"] = args.path_precision

    return options


def convert(input_path: Path, output_path: Path, options: dict[str, object]) -> Path:
    if not input_path.is_file():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    output_path.parent.mkdir(parents=True, exist_ok=True)

    vtracer.convert_image_to_svg_py(
        str(input_path),
        str(output_path),
        **options,
    )

    if not output_path.is_file():
        raise RuntimeError(f"SVG was not created at {output_path}")

    return output_path


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    input_path = (args.input or DEFAULT_INPUT_DIR).expanduser().resolve()
    options = build_options(args)

    try:
        images = collect_images(input_path)
    except (FileNotFoundError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 1

    failures = 0

    for image_path in images:
        try:
            output_path = resolve_output_path(image_path)
            result = convert(image_path, output_path, options)
        except Exception as exc:  # noqa: BLE001 — surface library errors
            print(f"{image_path.name}: conversion failed: {exc}", file=sys.stderr)
            failures += 1
            continue

        print(f"Wrote {result}")

    if failures:
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
