# CCHH Image Normalizer

[![CI - Lint](https://github.com/YOUR_GITHUB_USERNAME/YOUR_REPO_NAME/actions/workflows/python-lint.yml/badge.svg)](https://github.com/YOUR_GITHUB_USERNAME/YOUR_REPO_NAME/actions/workflows/python-lint.yml)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_GITHUB_USERNAME/YOUR_REPO_NAME/blob/main/notebooks/Colab_Image_Normalizer.ipynb)


Make all profile images a **uniform size** (center-cropped, no distortion) with a **Google Colab notebook** or a **Python script**.

## Features
- EXIF rotation fix (no sideways faces)
- Aspect-ratio aware **center crop** + resize (default 400×400)
- Save as **JPEG** or **PNG**
- Optional **circular avatars** (PNG with transparency)
- Works via **Colab uploads** or **Google Drive folders**

## Quick Start (Colab)
1. Open the notebook: **`notebooks/Colab_Image_Normalizer.ipynb`**
2. Run the Install cell.
3. Either upload images directly (Option A) or mount Drive and set your folders (Option B).
4. Run the processing cell — outputs will be written to your `OUTPUT_FOLDER`.

> **Tip:** Default target size is 400×400. Change `TARGET_SIZE` to whatever you need.

## Local Script (optional)
If you prefer running locally (Python 3.8+):
```bash
pip install -r requirements.txt
python src/resize_center_crop.py --input images/ --output resized/ --width 400 --height 400 --format JPEG --quality 92 --suffix _400 --circle false
```

## Repo Structure
```
cchh-image-normalizer/
├─ notebooks/
│  └─ Colab_Image_Normalizer.ipynb
├─ src/
│  └─ resize_center_crop.py
├─ examples/               # (optional) put sample images here
├─ requirements.txt
├─ LICENSE
└─ README.md
```

## Colab Badge (after you push to GitHub)
After you create a GitHub repo, copy its notebook URL and replace below:

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_GITHUB_USERNAME/YOUR_REPO_NAME/blob/main/notebooks/Colab_Image_Normalizer.ipynb)

## License
MIT © 2025 Parth Kharkar

## Use this as a Template
After pushing to GitHub, open the repo **Settings → General → Template repository → Enable**.  
This lets you click **Use this template** to spin up copies for other teams (e.g., GSDH or CCHH variants).

## Create a Release
After your first push, you can create a tag and release:

```bash
# Tag v1.0.0 and push the tag
bash scripts/create_release.sh v1.0.0 main
```

Then go to **GitHub → Releases** and draft a new release using that tag. Include notes from `CHANGELOG.md`.
