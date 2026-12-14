"""Compare a registered image region without warping individual parts to fit."""
import argparse
import json
import math
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageOps, ImageStat


def registration(points):
    # Inverse mapping required by Pillow. Complex multiplication gives a
    # single rotation and uniform scale, never an independent axis stretch.
    if points is None:
        return 1 + 0j, 0j
    a, b, c, d = (complex(x, y) for x, y in zip(points[::2], points[1::2]))
    if abs(c - a) < 1 or abs(d - b) < 1:
        raise ValueError("Choose two distinct landmark pairs.")
    scale = (d - b) / (c - a)
    return scale, b - scale * a


def read(path):
    with Image.open(path) as source:
        return ImageOps.exif_transpose(source).convert("RGBA")


def on_gray(image):
    base = Image.new("RGB", image.size, (64, 64, 64))
    base.paste(image, mask=image.getchannel("A"))
    return base


def silhouette(ref, build):
    masks = [image.getchannel("A").point(lambda v: 255 if v >= 128 else 0)
             for image in (ref, build)]
    if any(mask.getextrema() != (0, 255) for mask in masks):
        raise ValueError("Both crops need meaningful transparent backgrounds and solid foregrounds.")
    a, b = masks
    intersection = ImageChops.darker(a, b).histogram()[255]
    union = ImageChops.lighter(a, b).histogram()[255]
    return Image.merge("RGB", (a, b, b)), {
        "reference_only_px": a.histogram()[255] - intersection,
        "build_only_px": b.histogram()[255] - intersection,
        "silhouette_iou": intersection / union,
    }


def board(tiles):
    w, h = tiles[0][1].size
    ratio = min(1, 840 / max(w, h))
    size = max(1, round(w * ratio)), max(1, round(h * ratio))
    width, height = max(250, size[0]) + 8, size[1] + 32
    sheet = Image.new("RGB", (2 * width, 2 * height), "#171a1e")
    pen = ImageDraw.Draw(sheet)
    for i, (label, image) in enumerate(tiles):
        x, y = i % 2 * width, i // 2 * height
        pen.text((x + 7, y + 7), label, fill="white")
        sheet.paste(image.resize(size, Image.Resampling.LANCZOS), (x + (width - size[0]) // 2, y + 25))
    return sheet


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("build", type=Path)
    parser.add_argument("--out", required=True, type=Path, help="New output directory")
    parser.add_argument("--crop", type=int, nargs=4, metavar=("LEFT", "TOP", "RIGHT", "BOTTOM"))
    parser.add_argument("--anchors", type=float, nargs=8, metavar="N",
                        help="Pairs refX refY buildX buildY, repeated for a second landmark")
    parser.add_argument("--check", type=float, nargs=4, metavar="N", help="Held-out pair, same order")
    parser.add_argument("--alpha", action="store_true", help="Compare transparent cutout silhouettes")
    args = parser.parse_args()
    if args.out.exists():
        parser.error("Choose a new output directory.")
    ref, build = read(args.reference), read(args.build)
    if ref.size != build.size and args.anchors is None:
        parser.error("Use --anchors to register different image sizes.")
    for points in (args.anchors, args.check):
        if points and not all(0 <= v < bound for v, bound in zip(points, (ref.size + build.size) * 2)):
            parser.error("Landmark outside image.")
    box = args.crop or (0, 0, *ref.size)
    x0, y0, x1, y1 = box
    if not (0 <= x0 < x1 <= ref.width and 0 <= y0 < y1 <= ref.height):
        parser.error("Invalid reference crop.")
    try:
        scale, shift = registration(args.anchors)
    except ValueError as exc:
        parser.error(str(exc))
    for x in (x0, x1):
        for y in (y0, y1):
            p = scale * complex(x, y) + shift
            if not (-1e-6 <= p.real <= build.width + 1e-6 and -1e-6 <= p.imag <= build.height + 1e-6):
                parser.error("The mapped crop crosses the build boundary. Choose a smaller shared region.")
    ref = ref.crop(box)
    if args.anchors:
        start = scale * complex(x0, y0) + shift
        transform = (scale.real, -scale.imag, start.real, scale.imag, scale.real, start.imag)
        build = build.transform(ref.size, Image.Transform.AFFINE, transform, Image.Resampling.BICUBIC)
    else:
        build = build.crop(box)
    a, b = on_gray(ref), on_gray(build)
    diff = ImageChops.difference(a, b)
    overlay = Image.blend(a, b, 0.5)
    report = {
        "reference": str(args.reference), "build": str(args.build), "reference_crop": box,
        "anchors": args.anchors, "check": args.check, "build_pixels_per_reference_pixel": abs(scale),
        "rotation_degrees": math.degrees(math.atan2(scale.imag, scale.real)),
        "mean_absolute_rgb_0_255": ImageStat.Stat(diff).mean, "difference_bounds_in_crop": diff.getbbox(),
    }
    if args.check:
        x, y, u, v = args.check
        report["check_error_reference_px"] = abs(scale * complex(x, y) + shift - complex(u, v)) / abs(scale)
    tiles = [("Reference", a), ("Build", b), ("50% overlay", overlay)]
    files = {"overlay.png": overlay, "difference.png": diff}
    if args.alpha:
        try:
            mask, metrics = silhouette(ref, build)
        except ValueError as exc:
            parser.error(str(exc))
        report.update(metrics)
        files["silhouette.png"] = mask
        tiles.append(("Red missing / cyan extra / white both", mask))
    else:
        tiles.append(("Absolute RGB difference, amplified 4x", diff.point(lambda v: min(255, v * 4))))
    args.out.mkdir(parents=True)
    files["review.png"] = board(tiles)
    for name, image in files.items():
        image.save(args.out / name)
    summary = json.dumps(report, indent=2)
    (args.out / "metrics.json").write_text(summary + "\n", encoding="utf-8")
    print(summary)


if __name__ == "__main__":
    main()
