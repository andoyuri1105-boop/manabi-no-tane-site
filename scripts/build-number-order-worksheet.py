from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "pdfs" / "number-order.pdf"
W, H = A4
INK = "#23342f"
GREEN = "#2f7866"
CORAL = "#b75e49"
MUTED = "#53675f"
LINE = "#718078"
PALE = "#eff4f0"
pdfmetrics.registerFont(UnicodeCIDFont("HeiseiKakuGo-W5"))
FONT = "HeiseiKakuGo-W5"

# Each page uses a different task format, moving from ordering to neighboring
# numbers and missing numbers, then extending the range to 20.
PAGES = [
    {
        "title": "1〜5のじゅんばん",
        "instruction": "すうじを ちいさいじゅんに ならべて、□に かこう。",
        "groups": [
            (["3", "1", "5", "2", "4"], 5),
            (["2", "5", "1", "4", "3"], 5),
            (["4", "2", "3", "5", "1"], 5),
            (["5", "3", "2", "1", "4"], 5),
        ],
        "kind": "order",
    },
    {
        "title": "1〜10のじゅんばん",
        "instruction": "すうじを 1から 10までのじゅんに ならべよう。",
        "groups": [(["7", "2", "10", "4", "1", "9", "3", "8", "5", "6"], 10)],
        "kind": "order",
    },
    {
        "title": "まえと うしろの すうじ",
        "instruction": "まえと うしろに はいる すうじを かこう。",
        "groups": [(["□", "4", "□"], 3), (["□", "7", "□"], 3), (["□", "2", "□"], 3), (["□", "9", "□"], 3), (["□", "5", "□"], 3)],
        "kind": "neighbors",
    },
    {
        "title": "まんなかの すうじ",
        "instruction": "ぬけている すうじを ひとつ かこう。",
        "groups": [(["1", "□", "3", "4", "5"], 5), (["2", "3", "□", "5", "6"], 5), (["4", "5", "6", "□", "8"], 5), (["6", "□", "8", "9", "10"], 5)],
        "kind": "sequence",
    },
    {
        "title": "ぬけた すうじを さがそう",
        "instruction": "すうじの じゅんばんを みて、□を うめよう。",
        "groups": [(["1", "□", "3", "□", "5"], 5), (["□", "4", "5", "6", "□"], 5), (["4", "5", "□", "7", "8"], 5), (["6", "7", "8", "□", "10"], 5)],
        "kind": "sequence",
    },
    {
        "title": "ならべかえ まとめ",
        "instruction": "すうじを じゅんばんに ならべて、□に かこう。",
        "groups": [(["8", "6", "10", "7", "9"], 5), (["4", "1", "3", "5", "2"], 5), (["9", "7", "6", "10", "8"], 5), (["3", "5", "2", "1", "4"], 5)],
        "kind": "order",
    },
    {
        "title": "1〜15のじゅんばん",
        "instruction": "1から 15までの じゅんばんを かこう。",
        "groups": [(["1", "2", "□", "4", "5", "6", "□", "8"], 8), (["9", "□", "11", "12", "□", "14", "15"], 7)],
        "kind": "sequence",
    },
    {
        "title": "まえと うしろ 1〜20",
        "instruction": "まえと うしろに はいる すうじを かこう。",
        "groups": [(["□", "12", "□"], 3), (["□", "16", "□"], 3), (["□", "8", "□"], 3), (["□", "19", "□"], 3), (["□", "5", "□"], 3)],
        "kind": "neighbors",
    },
    {
        "title": "ぬけた すうじ 1〜20",
        "instruction": "じゅんばんを みて、ぬけた すうじを かこう。",
        "groups": [(["11", "12", "□", "14", "15"], 5), (["□", "17", "18", "□", "20"], 5), (["7", "□", "9", "10", "□"], 5), (["14", "□", "16", "□", "18"], 5)],
        "kind": "sequence",
    },
    {
        "title": "1〜20 まとめのもんだい",
        "instruction": "すうじの じゅんばんを かんがえて、□を うめよう。",
        "groups": [(["□", "13", "□"], 3), (["16", "□", "18", "□", "20"], 5), (["8", "□", "10", "11", "□"], 5), (["□", "18", "19", "20"], 4)],
        "kind": "mixed",
    },
]


def text(c, x, y, value, size, color=INK, align="left"):
    c.setFillColor(color)
    c.setFont(FONT, size)
    if align == "center":
        c.drawCentredString(x, y, value)
    elif align == "right":
        c.drawRightString(x, y, value)
    else:
        c.drawString(x, y, value)


def draw_box(c, cx, cy, value, size=34):
    x, y = cx - size / 2, cy - size / 2
    c.saveState()
    c.setStrokeColor(LINE)
    c.setLineWidth(0.8)
    if value == "□":
        c.roundRect(x, y, size, size, 4, stroke=1, fill=0)
    else:
        c.setFillColor("#f6f8f6")
        c.roundRect(x, y, size, size, 4, stroke=1, fill=1)
        text(c, cx, cy - 7, value, 14, INK, "center")
    c.restoreState()


def group_row(c, y, numbers, answer_count, kind, index):
    left, right = 48, W - 48
    text(c, left, y + 4, f"{index}.", 10, CORAL)
    if kind == "order":
        text(c, left + 24, y + 7, "ならべる すうじ", 7.5, MUTED)
        card_w, card_h, gap = 31, 28, 5
        start = left + 120
        for i, n in enumerate(numbers):
            x = start + i * (card_w + gap)
            c.setStrokeColor("#a3aea8")
            c.setLineWidth(0.55)
            c.roundRect(x, y, card_w, card_h, 4, stroke=1, fill=0)
            text(c, x + card_w / 2, y + 8, n, 12, INK, "center")
        box_total = answer_count * 37 + (answer_count - 1) * 4
        box_start = max(start, right - box_total)
        by = y - 35
        text(c, left + 24, by + 10, "こたえ", 7.5, MUTED)
        for i in range(answer_count):
            draw_box(c, box_start + i * 41 + 15, by + 12, "", 30)
    else:
        token_w, gap = 40, 9
        total = len(numbers) * token_w + (len(numbers) - 1) * gap
        start = (W - total) / 2
        for i, n in enumerate(numbers):
            draw_box(c, start + i * (token_w + gap) + token_w / 2, y + 13, n, 34)


def draw_page(c, page, page_no):
    left, right = 42, W - 42
    c.setFillColorRGB(1, 1, 1)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    text(c, left, H - 28, "まなびのたね", 8, MUTED)
    text(c, left + 75, H - 28, "｜", 8, "#aab4ae")
    text(c, left + 90, H - 28, "おうちプリント", 8, MUTED)
    c.setStrokeColor("#c6d0ca")
    c.setLineWidth(0.6)
    c.line(left, H - 37, right, H - 37)

    text(c, W / 2, H - 70, "すうじの じゅんばん", 20, INK, "center")
    text(c, left, H - 98, "たいしょう：年長〜小1", 8.2, MUTED)
    text(c, W / 2, H - 98, "ようし：A4たて", 8.2, MUTED, "center")
    text(c, right, H - 98, "つかうもの：えんぴつ", 8.2, MUTED, "right")
    text(c, left, H - 122, "なまえ：", 9, MUTED)
    c.setStrokeColor("#7b8982")
    c.setDash(1, 2)
    c.line(left + 50, H - 125, right, H - 125)
    c.setDash()

    c.setFillColor(PALE)
    c.roundRect(left, H - 170, right - left, 27, 7, stroke=0, fill=1)
    text(c, W / 2, H - 161, page["instruction"], 10, INK, "center")
    text(c, left + 2, H - 198, page["title"], 12, GREEN)

    n = len(page["groups"])
    top_y = H - 247
    bottom_y = 180
    row_gap = (top_y - bottom_y) / max(n - 1, 1)
    for idx, (numbers, answer_count) in enumerate(page["groups"], 1):
        y = top_y - (idx - 1) * row_gap
        group_row(c, y, numbers, answer_count, page["kind"], idx)
        if idx < n:
            c.setStrokeColor("#e2e8e4")
            c.setLineWidth(0.45)
            c.line(left + 20, y - (48 if page["kind"] == "order" else 25), right - 20, y - (48 if page["kind"] == "order" else 25))

    # The caregiver note is visually separated from child-facing questions.
    c.setStrokeColor("#c6d0ca")
    c.setLineWidth(0.6)
    c.line(left, 83, right, 83)
    text(c, left, 66, "保護者の方へ：急がず、声に出して順番を確かめながら取り組みましょう。", 7.5, MUTED)
    text(c, left, 48, "所要時間：約20分（目安）　難易度：やさしい〜ふつう", 7.2, MUTED)
    text(c, left, 30, "大人の方へ：家庭内での学習にご利用ください。再配布・転載・販売は禁止です。", 7.2, MUTED)
    text(c, right, 30, f"{page_no} / 10", 7.5, MUTED, "right")
    c.showPage()


def build():
    c = canvas.Canvas(str(OUT), pagesize=A4, pageCompression=1)
    c.setTitle("数字のじゅんばん")
    c.setAuthor("まなびのたね")
    c.setSubject("年長〜小学校1年生向け 数字の並び・前後・穴埋め練習")
    for index, page in enumerate(PAGES, 1):
        draw_page(c, page, index)
    c.save()
    print(OUT)


if __name__ == "__main__":
    build()
