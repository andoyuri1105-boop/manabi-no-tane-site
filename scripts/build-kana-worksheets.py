from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "pdfs"
W, H = A4
INK = "#273b37"
GREEN = "#2f7866"
CORAL = "#bd644c"
RULE = "#65736d"
FAINT = "#b4bdb8"
PAPER = "#ffffff"

ROWS = [
    ("あ行", "ア行", "あいうえお", "アイウエオ"),
    ("か行", "カ行", "かきくけこ", "カキクケコ"),
    ("さ行", "サ行", "さしすせそ", "サシスセソ"),
    ("た行", "タ行", "たちつてと", "タチツテト"),
    ("な行", "ナ行", "なにぬねの", "ナニヌネノ"),
    ("は行", "ハ行", "はひふへほ", "ハヒフヘホ"),
    ("ま行", "マ行", "まみむめも", "マミムメモ"),
    ("や行", "ヤ行", "やゆよ", "ヤユヨ"),
    ("ら行", "ラ行", "らりるれろ", "ラリルレロ"),
    ("わ行", "ワ行", "わをん", "ワヲン"),
]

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


def dotted_cell(c, x, y, size):
    c.saveState()
    c.setStrokeColor(RULE)
    c.setLineWidth(0.45)
    c.setDash(1.2, 2.0)
    c.rect(x, y, size, size, stroke=1, fill=0)
    c.line(x + size / 2, y, x + size / 2, y + size)
    c.line(x, y + size / 2, x + size, y + size / 2)
    c.restoreState()


def row_cells(c, chars, y, traced=False, writing=False):
    size = 91
    gap = 8
    total = len(chars) * size + (len(chars) - 1) * gap
    start = (W - total) / 2
    for i, char in enumerate(chars):
        x = start + i * (size + gap)
        dotted_cell(c, x, y, size)
        if not writing:
            text(c, x + size / 2, y + 20, char, 52, FAINT if traced else INK, "center")
        else:
            text(c, x + size / 2, y - 13, char, 10, INK, "center")


def draw_page(c, title, row_label, chars, page, total):
    c.setFillColor(PAPER)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    left, right = 42, W - 42

    # Running header
    text(c, left, H - 34, "まなびのたね", 8, "#52665e")
    text(c, left + 76, H - 34, "｜", 8, "#a1aca5")
    text(c, left + 91, H - 34, "おうちプリント", 8, "#52665e")
    c.setStrokeColor("#c4d0c8")
    c.setLineWidth(0.6)
    c.line(left, H - 43, right, H - 43)

    text(c, W / 2, H - 77, title, 19, INK, "center")
    text(c, W / 2, H - 100, row_label, 12, GREEN, "center")
    text(c, left, H - 124, "たいしょう：ねんちゅう〜ねんちょう", 8, "#52665e")
    text(c, W / 2, H - 124, "ようし：A4たて", 8, "#52665e", "center")
    text(c, right, H - 124, "つかうもの：えんぴつ", 8, "#52665e", "right")

    text(c, left, H - 157, "なまえ：", 9, "#52665e")
    c.setStrokeColor("#87968e")
    c.setLineWidth(0.6)
    c.setDash(1, 2)
    c.line(left + 48, H - 160, right, H - 160)
    c.setDash()

    intro_y = H - 190
    c.setFillColor("#f0f4f0")
    c.roundRect(left, intro_y - 5, right - left, 29, 8, fill=1, stroke=0)
    text(c, W / 2, intro_y + 5, "みほんをみて、うすいもじをなぞろう。さいごに、じぶんでもかいてみよう。", 8.5, INK, "center")

    text(c, left + 2, H - 237, "みほんをみよう", 10, CORAL)
    row_cells(c, chars, H - 341)

    text(c, left + 2, H - 382, "うすいもじをなぞろう", 10, CORAL)
    text(c, left + 2, H - 398, "うすいもじを、ますのなかでなぞってみよう。", 7.5, "#62746c")
    row_cells(c, chars, H - 497, traced=True)

    text(c, left + 2, H - 536, "じぶんでかこう", 10, CORAL)
    text(c, left + 2, H - 552, "うえとおなじじゅんばんで、ひとつずつかいてみよう。", 7.5, "#62746c")
    row_cells(c, chars, H - 671, writing=True)

    # Parent guidance and usage terms remain separate from the child-facing work.
    c.setStrokeColor("#c4d0c8")
    c.setLineWidth(0.6)
    c.line(left, 72, right, 72)
    text(c, left, 56, "おうちの方へ：見本と同じ形になるよう、ゆっくりなぞるように声をかけてください。", 7.3, "#52665e")
    text(c, left, 37, "大人の方へ：家庭内での学習にご利用ください。再配布・転載・販売は禁止です。", 7.3, "#52665e")
    text(c, right, 37, f"{page} / {total}", 7.3, "#52665e", "right")
    c.showPage()


def build(kind):
    hiragana = kind == "hiragana"
    title = "ひらがなを なぞろう" if hiragana else "カタカナを なぞろう"
    path = OUT / f"kana-trace-{kind}-v2.pdf"
    c = canvas.Canvas(str(path), pagesize=A4, pageCompression=1)
    c.setTitle(title)
    c.setAuthor("まなびのたね")
    c.setSubject("年中〜年長向け ひらがな・カタカナ練習プリント")
    for index, (hira_label, kata_label, hira_chars, kata_chars) in enumerate(ROWS, 1):
        row_label = hira_label if hiragana else kata_label
        chars = hira_chars if hiragana else kata_chars
        draw_page(c, title, row_label, chars, index, len(ROWS))
    c.save()
    return path


if __name__ == "__main__":
    for kind in ("hiragana", "katakana"):
        print(build(kind))
