from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "pdfs" / "number-trace.pdf"
W, H = A4
INK = "#273b37"
GREEN = "#2f7866"
CORAL = "#bd644c"
GRID = "#68736d"
TRACE = "#9b9b9b"

pdfmetrics.registerFont(UnicodeCIDFont("HeiseiKakuGo-W5"))
FONT = "HeiseiKakuGo-W5"


def text(c, x, y, value, size, color=INK, align="left"):
    c.setFillColor(color)
    c.setFont(FONT, size)
    if align == "center":
        c.drawCentredString(x, y, value)
    elif align == "right":
        c.drawRightString(x, y, value)
    else:
        c.drawString(x, y, value)


def dotted_box(c, x, y, size):
    c.saveState()
    c.setStrokeColor(GRID)
    c.setLineWidth(0.7)
    c.setDash(1.5, 2.4)
    c.rect(x, y, size, size, stroke=1, fill=0)
    c.line(x + size / 2, y, x + size / 2, y + size)
    c.line(x, y + size / 2, x + size, y + size / 2)
    c.restoreState()


def draw_digit(c, digit, y, traced=False):
    size = 132
    x = (W - size) / 2
    dotted_box(c, x, y, size)
    # Keep the sample and tracing digit at precisely the same position and size.
    text(c, W / 2, y + 25, str(digit), 88, TRACE if traced else INK, "center")


def draw_page(c, digit, page):
    left, right = 42, W - 42
    c.setFillColorRGB(1, 1, 1)
    c.rect(0, 0, W, H, fill=1, stroke=0)

    text(c, left, H - 34, "まなびのたね", 8, "#52665e")
    text(c, left + 76, H - 34, "｜", 8, "#a1aca5")
    text(c, left + 91, H - 34, "おうちプリント", 8, "#52665e")
    c.setStrokeColor("#c4d0c8")
    c.setLineWidth(0.6)
    c.line(left, H - 43, right, H - 43)

    text(c, W / 2, H - 77, "数字を なぞろう", 19, INK, "center")
    text(c, W / 2, H - 99, f"すうじ {digit}", 12, GREEN, "center")
    text(c, left, H - 124, "たいしょう：年中〜年長", 8, "#52665e")
    text(c, W / 2, H - 124, "ようし：A4たて", 8, "#52665e", "center")
    text(c, right, H - 124, "つかうもの：えんぴつ", 8, "#52665e", "right")
    text(c, left, H - 153, "めやす：15分", 8, "#52665e")

    text(c, left, H - 177, "なまえ：", 9, "#52665e")
    c.saveState()
    c.setStrokeColor("#87968e")
    c.setLineWidth(0.6)
    c.setDash(1, 2)
    c.line(left + 48, H - 180, right, H - 180)
    c.restoreState()

    intro_y = H - 207
    c.setFillColor("#f0f4f0")
    c.roundRect(left, intro_y - 5, right - left, 28, 7, fill=1, stroke=0)
    text(c, W / 2, intro_y + 4,
         "みほんをみて、うすいもじをなぞろう。さいごに、じぶんでもかいてみよう。",
         8.2, INK, "center")

    text(c, left + 2, H - 252, "みほんをみよう", 10, CORAL)
    draw_digit(c, digit, H - 418)

    text(c, left + 2, H - 446, "うすいもじをなぞろう", 10, CORAL)
    draw_digit(c, digit, H - 612, traced=True)

    text(c, left + 2, H - 640, "じぶんでかこう", 10, CORAL)
    dotted_box(c, (W - 132) / 2, H - 794, 132)

    # Parent-facing guidance and usage terms are separated from the child activity.
    c.setStrokeColor("#c4d0c8")
    c.setLineWidth(0.6)
    c.line(left, 43, right, 43)
    text(c, left, 29,
         "おうちの方へ：書きはじめる位置を見本で確認してから、ゆっくり進めましょう。",
         6.8, "#52665e")
    text(c, left, 15,
         "大人の方へ：家庭内での学習にご利用ください。再配布・転載・販売は禁止です。",
         6.8, "#52665e")
    text(c, right, 15, f"{page} / 10", 7.3, "#52665e", "right")
    c.showPage()


def build():
    c = canvas.Canvas(str(OUT), pagesize=A4, pageCompression=1)
    c.setTitle("数字を なぞろう")
    c.setAuthor("まなびのたね")
    c.setSubject("年中〜年長向け 数字0から9のなぞり書きプリント・約15分・えんぴつ")
    for page, digit in enumerate(range(10), 1):
        draw_page(c, digit, page)
    c.save()
    return OUT


if __name__ == "__main__":
    print(build())
