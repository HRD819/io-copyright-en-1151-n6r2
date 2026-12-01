"""Render the copyright page in each local PDF to a full JPG and a small preview."""

import json
import subprocess
from pathlib import Path

from PIL import Image


root = Path(__file__).resolve().parent.parent
source = root / ".qa" / "source-pdf"
rendered = root / ".qa" / "rendered"
converted = root / "converted-jpg"
previews = root / "previews"
data_file = root / "content" / "gallery.json"
data = json.loads(data_file.read_text(encoding="utf-8"))
for directory in (rendered, converted, previews):
    directory.mkdir(parents=True, exist_ok=True)

for item in data["items"]:
    number = item["number"]
    pdf = source / f"{number}.pdf"
    if not pdf.is_file():
        raise FileNotFoundError(pdf)
    page = item["preview_page"]
    prefix = rendered / str(number)
    subprocess.run(
        [
            "pdftoppm", "-f", str(page), "-l", str(page),
            "-r", "200", "-jpeg", "-jpegopt", "quality=95,optimize=y",
            "-singlefile", str(pdf), str(prefix),
        ],
        check=True,
    )
    with Image.open(prefix.with_suffix(".jpg")) as original:
        jpg = original.convert("RGB")
        if item.get("preview_crop") == "left":
            jpg = jpg.crop((0, 0, jpg.width // 2, jpg.height))
        elif item.get("preview_crop", "none") != "none":
            raise ValueError(f"Unknown crop for {number}")
        jpg.save(converted / f"{number}.jpg", quality=92, optimize=True)
        preview = jpg.copy()
        preview.thumbnail((600, 800), Image.Resampling.LANCZOS)
        preview.save(previews / f"{number}.jpg", quality=85, optimize=True)
        item["width"], item["height"] = preview.size
        print(f"{number}.jpg: {jpg.width}x{jpg.height}; preview: {preview.width}x{preview.height}")

data_file.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
