from pathlib import Path
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/pdfs/word-making.pdf"
W, H = A4
INK, GREEN, CORAL, MID, PALE = map(HexColor, ("#273b37", "#2f7866", "#bd644c", "#65736d", "#f0f4f0"))
pdfmetrics.registerFont(UnicodeCIDFont("HeiseiKakuGo-W5"))
FONT = "HeiseiKakuGo-W5"

# Clues, spelling, and letter sets are deliberately constrained to one answer.
PAGES = [
 ("2もじを ならべよう", "ならべかえ", [
  ("わんわん なく いきもの。", "いぬ", "ぬ・い"), ("いえに いる いきもの。", "ねこ", "こ・ね"), ("あおくて ひろい そら。", "そら", "ら・そ")]),
 ("2もじの ぬけた もじ", "ぬけたもじ", [
  ("わんわん なく いきもの。", "いぬ", "い□"), ("いえに いる いきもの。", "ねこ", "□こ"), ("まわりより たかい ところ。", "やま", "や□"), ("よるの そらに てんてんと ひかる もの。", "ほし", "□し")]),
 ("2もじの まとめ", "ならべかえ と ぬけたもじ", [
  ("いろいろな いろを たのしむ くさき。", "はな", "な・は"), ("あたまの はしに ある、こえや おとを きく ところ。", "みみ", "み□"), ("あめの ひに さすよ。", "かさ", "さ・か"), ("よるの そらに まるく みえる もの。", "つき", "つ□")]),
 ("3もじを ならべよう", "ならべかえ", [
  ("いけや うみに いる、うろこの ある もの。", "さかな", "な・さ・か"), ("はるに さく、さくらいろや しろの はな。", "さくら", "ら・さ・く"), ("なつの あつい ひに ひやして くちにする。なかは あかく、たねの ある もの。", "すいか", "か・す・い"), ("えを みて、おはなしを よむ ほん。", "えほん", "ん・え・ほ")]),
 ("3もじの ぬけた もじ", "ぬけたもじ", [
  ("いけや うみに いる、うろこの ある もの。", "さかな", "さ□な"), ("なつの あつい ひに ひやして くちにする。なかは あかく、たねの ある もの。", "すいか", "す□か"), ("いまの ときを しる もの。", "とけい", "と□い"), ("いすに すわり、ものを かく ときに つかう もの。", "つくえ", "つ□え")]),
 ("3もじの まとめ", "ならべかえ と ぬけたもじ", [
  ("ひとや にもつを のせて はしる のりもの。", "くるま", "ま・く・る"), ("いまの ときを しる もの。", "とけい", "け・と・い"), ("かみを きる もの。", "はさみ", "は□み"), ("ねるとき、あたまの したに おくもの。", "まくら", "ら・ま・く")]),
 ("4もじを ならべよう", "ならべかえ", [
  ("そらを すすむ、はねの ある のりもの。", "ひこうき", "き・ひ・こ・う"), ("のみものを いれて、そとへ もちあるく いれもの。", "すいとう", "と・う・す・い"), ("おひさまの ような はな。", "ひまわり", "り・ひ・わ・ま"), ("ふくらませて、そらに うかせる もの。", "ふうせん", "せ・ふ・ん・う")]),
 ("4もじの ぬけた もじ", "ぬけたもじ", [
  ("そらを すすむ、はねの ある のりもの。", "ひこうき", "ひ□う□"), ("のみものを いれて、そとへ もちあるく いれもの。", "すいとう", "す□と□"), ("おひさまの ような はな。", "ひまわり", "ひ□わ□"), ("ふくらませて、そらに うかせる もの。", "ふうせん", "ふう□ん")]),
 ("4もじの まとめ", "ならべかえ と ぬけたもじ", [
  ("のみものを いれて、そとへ もちあるく いれもの。", "すいとう", "と・う・す・い"), ("ふくらませて、そらに うかせる もの。", "ふうせん", "ふ□せん"), ("おひさまの ような はな。", "ひまわり", "ま・り・ひ・わ"), ("そらを すすむ、はねの ある のりもの。", "ひこうき", "ひ□う□")]),
 ("さいごの まとめ", "2〜4もじの ことば", [
  ("あめの ひに さすよ。", "かさ", "さ・か"), ("いけや うみに いる、うろこの ある もの。", "さかな", "さ□な"), ("いまの ときを しる もの。", "とけい", "い・け・と"), ("そらを すすむ、はねの ある のりもの。", "ひこうき", "き・う・ひ・こ"), ("のみものを いれて、そとへ もちあるく いれもの。", "すいとう", "す□と□")]),
]

def text(c, x, y, value, size, color=INK, align="left"):
    c.setFillColor(color); c.setFont(FONT, size)
    (c.drawCentredString if align == "center" else c.drawRightString if align == "right" else c.drawString)(x, y, value)

def cells(c, x, y, chars, size, gap=5, stroke=MID, fill=white):
    for i, char in enumerate(chars):
        bx = x + i * (size + gap)
        c.setFillColor(fill); c.setStrokeColor(stroke); c.setLineWidth(.8); c.roundRect(bx, y, size, size, 3, fill=1, stroke=1)
        if char: text(c, bx + size/2, y + size*.25, char, size*.48, INK, "center")

def draw_task(c, index, clue, answer, prompt, top, height):
    left = 48
    c.setStrokeColor(HexColor("#d8e0db")); c.setLineWidth(.55); c.line(left, top, W-left, top)
    text(c, left+1, top-21, f"もんだい {index}", 9, CORAL)
    text(c, left+84, top-21, clue, 9, INK)
    row_y = top-105
    if "□" in prompt:
        text(c, left+3, top-47, "もじを よんで、□に はいる もじを かこう。", 8.5, MID)
        display_size = 29 if len(prompt) >= 4 else 34
        x = left+3
        for char in prompt:
            c.setStrokeColor(MID); c.setLineWidth(.7); c.rect(x, row_y+5, display_size, display_size, fill=0, stroke=1)
            text(c, x+display_size/2, row_y+13, char, 17, INK, "center")
            x += display_size+3
        blanks = prompt.count("□")
        text(c, x+10, row_y+15, "こたえ", 8, MID)
        cells(c, x+46, row_y+4, [""]*blanks, 31, 4, GREEN)
    else:
        text(c, left+3, top-47, "カードを ならべかえて、ことばを かこう。", 8.5, MID)
        letters = prompt.split("・")
        size = 34 if len(answer) <= 3 else 31
        width = len(answer)*size + (len(answer)-1)*5
        cells(c, left+3, row_y+5, letters, size, 5, MID, PALE)
        text(c, left+width+16, row_y+16, "こたえ", 8, MID)
        cells(c, left+width+52, row_y+4, [""]*len(answer), size, 5, GREEN)

def draw_page(c, page_no, title, mode, tasks):
    left, right = 48, W-48
    c.setFillColor(white); c.rect(0, 0, W, H, fill=1, stroke=0)
    text(c, left, H-32, "まなびのたね　｜　おうちプリント", 8, MID)
    c.setStrokeColor(HexColor("#c4d0c8")); c.setLineWidth(.6); c.line(left, H-41, right, H-41)
    text(c, W/2, H-76, "ことばをつくろう", 20, INK, "center")
    text(c, W/2, H-98, title, 12, GREEN, "center")
    text(c, left, H-124, "対象：年長〜小学校1年生", 8, MID)
    text(c, W/2, H-124, "用紙：A4縦", 8, MID, "center")
    text(c, right, H-124, "必要な道具：鉛筆", 8, MID, "right")
    text(c, left, H-143, "教科・カテゴリ：国語・ことば", 8, MID)
    text(c, right, H-143, "難易度：やさしい〜ふつう", 8, MID, "right")
    text(c, left, H-169, "なまえ：", 9, MID)
    c.setStrokeColor(HexColor("#87968e")); c.setDash(1, 2); c.line(left+48, H-172, right, H-172); c.setDash()
    text(c, left, H-188, "ひらがなを並べ替えたり、抜けた文字を補ったりして身近な言葉を完成させる10ページの練習プリントです。", 7.1, INK)
    text(c, left, H-199, "濁音・半濁音・拗音・小さい「っ」を使わない基礎問題です。", 7.1, INK)
    instruction = "カードの もじを ならべかえて、ことばを かこう。" if mode == "ならべかえ" else "ことばを よんで、□に はいる もじを かこう。" if mode == "ぬけたもじ" else "カードを ならべかえたり、□に もじを いれたりしよう。"
    c.setFillColor(PALE); c.roundRect(left, H-230, right-left, 24, 6, fill=1, stroke=0)
    text(c, W/2, H-222, instruction, 8.5, INK, "center")
    top, footer = H-244, 76
    row_height = (top-footer)/len(tasks)
    for i, task in enumerate(tasks, 1): draw_task(c, i, *task, top-(i-1)*row_height, row_height)
    c.setStrokeColor(HexColor("#c4d0c8")); c.line(left, 62, right, 62)
    text(c, left, 47, "大人の方へ：家庭内での学習にご利用ください。再配布・転載・販売は禁止です。", 7.2, MID)
    text(c, left, 31, "全10ページ・めやす約20分　／　濁音・半濁音・拗音・小さい「っ」は使っていません。", 7, MID)
    text(c, right, 31, f"{page_no} / 10", 7.5, MID, "right")
    c.showPage()

def build():
    c = canvas.Canvas(str(OUT), pagesize=A4, pageCompression=1)
    c.setTitle("ことばをつくろう"); c.setAuthor("まなびのたね")
    c.setSubject("年長〜小学校1年生向け・ひらがなを並べて身近な言葉を完成させる10ページ教材")
    for page_no, (title, mode, tasks) in enumerate(PAGES, 1): draw_page(c, page_no, title, mode, tasks)
    c.save(); return OUT

if __name__ == "__main__": print(build())
