from pathlib import Path
from tempfile import TemporaryDirectory
from PIL import Image
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/pdfs/working-vehicles-coloring.pdf'
SHEETS = [
    ('バス', ROOT / 'assets/illustrations/working-vehicles/bus-coloring.png'),
    ('しょうぼうしゃ', ROOT / 'assets/illustrations/working-vehicles/fire-engine-coloring.png'),
    ('ごみしゅうしゅうしゃ', ROOT / 'assets/illustrations/working-vehicles/garbage-truck-coloring.png'),
]
FONT = 'HeiseiKakuGo-W5'
pdfmetrics.registerFont(UnicodeCIDFont(FONT))
W, H = A4
c = canvas.Canvas(str(OUT), pagesize=A4, pageCompression=1)
c.setTitle('はたらくくるまのぬりえ')
c.setAuthor('まなびのたね')

with TemporaryDirectory() as work:
  for number, (label, image_path) in enumerate(SHEETS, start=1):
    if not image_path.is_file():
        raise FileNotFoundError(image_path)
    c.setFillColorRGB(0.14, 0.29, 0.25)
    c.setFont(FONT, 10)
    c.drawString(34, H - 31, 'まなびのたね　｜　おうちプリント')
    c.setStrokeColorRGB(0.73, 0.79, 0.74)
    c.setLineWidth(0.6)
    c.line(34, H - 40, W - 34, H - 40)
    c.setFont(FONT, 21)
    c.drawString(34, H - 78, 'はたらくくるまを ぬろう')
    c.setFont(FONT, 15)
    c.drawString(34, H - 105, label)
    c.setFont(FONT, 9)
    c.setFillColorRGB(0.32, 0.39, 0.35)
    c.drawString(34, H - 125, 'すきないろで、ゆっくりぬってみよう。')
    c.setFillColorRGB(0, 0, 0)

    max_w, max_h = W - 68, H - 180
    compact_image = Path(work) / f'{number}.png'
    Image.open(image_path).convert('L').point(lambda value: 0 if value < 220 else 255, mode='1').save(compact_image, optimize=True)
    image = ImageReader(str(compact_image))
    iw, ih = image.getSize()
    scale = min(max_w / iw, max_h / ih)
    dw, dh = iw * scale, ih * scale
    x, y = (W - dw) / 2, 88 + (max_h - dh) / 2
    c.drawImage(image, x, y, width=dw, height=dh, preserveAspectRatio=True, mask='auto')

    c.setStrokeColorRGB(0.73, 0.79, 0.74)
    c.line(34, 54, W - 34, 54)
    c.setFillColorRGB(0.32, 0.39, 0.35)
    c.setFont(FONT, 8)
    c.drawString(34, 37, 'いろえんぴつ・クレヨンでどうぞ')
    c.drawRightString(W - 34, 37, f'{number} / {len(SHEETS)}')
    c.showPage()

  c.save()
print(OUT)
