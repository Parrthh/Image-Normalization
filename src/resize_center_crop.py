"""
cchh-image-normalizer: center-crop + resize images to uniform dimensions.
Usage:
  python src/resize_center_crop.py --input images/ --output resized/ --width 400 --height 400 --format JPEG --quality 92 --suffix _400 --circle false
"""

import os
import argparse
from PIL import Image, ImageOps, ImageDraw

def process_image(in_path, out_dir, target_size, out_format="JPEG", quality=92, suffix="_400", make_circle=False):
    base = os.path.basename(in_path)
    name, ext = os.path.splitext(base)
    out_ext = "jpg" if out_format.upper() == "JPEG" else "png"

    with Image.open(in_path) as img:
        # Fix orientation (EXIF)
        img = ImageOps.exif_transpose(img)

        # Aspect-ratio aware center crop to target ratio
        target_w, target_h = target_size
        target_ratio = target_w / target_h
        w, h = img.size
        img_ratio = w / h

        if img_ratio > target_ratio:
            # too wide – crop sides
            new_w = int(target_ratio * h)
            left = (w - new_w) // 2
            img = img.crop((left, 0, left + new_w, h))
        else:
            # too tall – crop top/bottom
            new_h = int(w / target_ratio)
            top = (h - new_h) // 2
            img = img.crop((0, top, w, top + new_h))

        # Resize
        img = img.resize((target_w, target_h), Image.LANCZOS)

        # Optional circular avatar
        if make_circle:
            img = img.convert("RGBA")
            w, h = img.size
            mask = Image.new("L", (w, h), 0)
            draw = ImageDraw.Draw(mask)
            draw.ellipse((0, 0, w, h), fill=255)
            img.putalpha(mask)

    # Output path and save
    out_name = f"{name}{suffix}.{out_ext}"
    out_path = os.path.join(out_dir, out_name)

    if out_format.upper() == "JPEG" and not make_circle:
        img = img.convert("RGB")
        img.save(out_path, out_format, quality=quality, optimize=True, progressive=True)
    else:
        img.save(out_path, "PNG", optimize=True)

    return out_path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Input folder with images")
    parser.add_argument("--output", required=True, help="Output folder")
    parser.add_argument("--width", type=int, default=400, help="Target width (px)")
    parser.add_argument("--height", type=int, default=400, help="Target height (px)")
    parser.add_argument("--format", default="JPEG", choices=["JPEG", "PNG"], help="Output format (JPEG/PNG)")
    parser.add_argument("--quality", type=int, default=92, help="JPEG quality (ignored for PNG)")
    parser.add_argument("--suffix", default="_400", help="Suffix appended to filename before extension")
    parser.add_argument("--circle", default="false", help="Make circular avatars (true/false)")

    args = parser.parse_args()
    input_folder = args.input
    output_folder = args.output
    target_size = (args.width, args.height)
    out_format = args.format
    quality = args.quality
    suffix = args.suffix
    make_circle = str(args.circle).lower() == "true"

    os.makedirs(output_folder, exist_ok=True)

    valid_ext = {".jpg", ".jpeg", ".png", ".JPG", ".JPEG", ".PNG"}
    files = [os.path.join(input_folder, f) for f in os.listdir(input_folder) if os.path.splitext(f)[1] in valid_ext]

    print(f"Found {len(files)} files in {input_folder}")
    for f in sorted(files):
        outp = process_image(f, output_folder, target_size, out_format, quality, suffix, make_circle)
        print(f"→ {outp}")

if __name__ == "__main__":
    main()
