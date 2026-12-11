"""Replace ambiguous worksheet illustrations and rebuild their page previews."""
from pathlib import Path
import tempfile

import fitz
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PDF_DIR = ROOT / "assets/pdfs"
PREVIEW_DIR = ROOT / "assets/previews"
ART_DIR = ROOT / "assets/illustrations"
PREVIEW_W, PREVIEW_H = 708, 1000


def px_rect(page, box):
    x0, y0, x1, y1 = box
    return fitz.Rect(
        x0 * page.rect.width / PREVIEW_W,
        y0 * page.rect.height / PREVIEW_H,
        x1 * page.rect.width / PREVIEW_W,
        y1 * page.rect.height / PREVIEW_H,
    )


def contain(image_path, rect):
    with Image.open(image_path) as image:
        iw, ih = image.size
    scale = min(rect.width / iw, rect.height / ih)
    width, height = iw * scale, ih * scale
    x = (rect.x0 + rect.x1 - width) / 2
    y = (rect.y0 + rect.y1 - height) / 2
    return fitz.Rect(x, y, x + width, y + height)


def replace_art(page, mask, placements):
    page.draw_rect(px_rect(page, mask), color=None, fill=(1, 1, 1), overlay=True)
    for name, box in placements:
        path = ART_DIR / f"{name}.png"
        target = contain(path, px_rect(page, box))
        page.insert_image(target, filename=str(path), keep_proportion=True, overlay=True)


def update(name, edits):
    source = PDF_DIR / f"{name}.pdf"
    doc = fitz.open(source)
    if len(doc) != 1:
        raise ValueError(f"Unexpected page count in {source}: {len(doc)}")
    for mask, placements in edits:
        replace_art(doc[0], mask, placements)
    with tempfile.NamedTemporaryFile(dir=PDF_DIR, suffix=".pdf", delete=False) as tmp:
        temp_path = Path(tmp.name)
    try:
        doc.save(temp_path, garbage=4, deflate=True)
        doc.close()
        temp_path.replace(source)
    finally:
        if temp_path.exists():
            temp_path.unlink()
    render(source, name)


def render(pdf_path, name):
    doc = fitz.open(pdf_path)
    for index, page in enumerate(doc, start=1):
        pix = page.get_pixmap(matrix=fitz.Matrix(PREVIEW_W / page.rect.width, PREVIEW_W / page.rect.width), alpha=False)
        pix.save(PREVIEW_DIR / f"{name}-page-{index}.png")
    doc.close()


if __name__ == "__main__":
    update("spring-color", [((55, 350, 665, 630), [
        ("spring-flower", (105, 365, 348, 612)),
        ("butterfly", (390, 375, 615, 585)),
    ])])
    update("summer-color", [
        ((45, 380, 665, 645), [
            ("fish", (82, 415, 264, 584)),
            ("crab", (270, 415, 446, 584)),
            ("shell", (450, 415, 630, 584)),
        ]),
        ((470, 675, 620, 716), []),
    ])
    update("vehicle-cards", [
        ((72, 397, 155, 454), [("fire-engine", (73, 398, 153, 453))]),
        ((72, 516, 155, 573), [("bus", (73, 517, 153, 572))]),
        ((72, 635, 155, 692), [("garbage-truck", (73, 636, 153, 691))]),
    ])
