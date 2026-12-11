from pathlib import Path
import math

import fitz
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "assets/pdfs/kana-search.pdf"
PREVIEW = ROOT / "assets/previews"
W, H = A4
FONT = "HeiseiKakuGo-W5"
INK, MUTED, LINE = "#273a33", "#52645c", "#829088"
GREEN, PALE, FAINT = "#2f7866", "#f1f5f2", "#d8dfda"
pdfmetrics.registerFont(UnicodeCIDFont(FONT))
ART_DIR = ROOT / "assets/illustrations"
ART = {kind: ART_DIR / f"{filename}.png" for kind, filename in {
    "dog":"dog", "cow":"cow", "horse":"horse", "chair":"chair", "bubbles":"bubbles", "fox":"fox", "oni":"oni", "bird":"pigeon", "parrot":"parrot", "omelet":"omelet", "pillow":"pillow-v2",
    "duck":"duck", "fan":"fan", "book":"book", "candy":"candy", "dish":"dish", "umbrella":"umbrella", "fish":"fish", "octopus":"octopus", "squid":"squid", "cat":"cat", "flower":"spring-flower", "crab":"crab", "turtle":"turtle", "car":"car", "top":"top", "clock":"clock", "tire":"tire", "shoe":"shoes", "squirrel":"squirrel", "balloon":"balloon", "lion":"lion", "mushroom":"mushroom", "snow":"snowflake", "icecream":"icecream", "shrimp":"shrimp", "monkey":"monkey", "orange":"orange", "beans":"beans",
}.items()}

# Each item is (Japanese label, simple black-line pictogram). Answers are
# determined only by the first kana in the printed label, never by inference.
PAGES = [
    ("ひらがな", ["あ"], [
        ("あひる", "duck"), ("いぬ", "dog"), ("あわ", "bubbles"), ("うちわ", "fan"),
        ("えほん", "book"), ("あめ", "candy"), ("おさら", "dish"), ("かさ", "umbrella")]),
    ("ひらがな", ["い", "う"], [
        ("いす", "chair"), ("いぬ", "dog"), ("うし", "cow"), ("うま", "horse"),
        ("うちわ", "fan"), ("さかな", "fish"), ("ねこ", "cat"), ("はな", "flower")]),
    ("ひらがな", ["か"], [
        ("かさ", "umbrella"), ("かに", "crab"), ("かめ", "turtle"), ("くるま", "car"),
        ("きつね", "fox"), ("こま", "top"), ("さかな", "fish"), ("とけい", "clock"), ("はな", "flower")]),
    ("ひらがな", ["さ", "た"], [
        ("さかな", "fish"), ("さくら", "flower"), ("たこ", "octopus"), ("たいや", "tire"),
        ("ねこ", "cat"), ("くつ", "shoe"), ("りす", "squirrel"), ("ふうせん", "balloon"), ("とけい", "clock")]),
    ("ひらがな", ["は", "ま", "ら"], [
        ("はな", "flower"), ("はと", "bird"), ("まくら", "pillow"), ("まめ", "beans"),
        ("らいおん", "lion"), ("ねこ", "cat"), ("きのこ", "mushroom"), ("とけい", "clock"),
        ("ゆき", "snow"), ("りす", "squirrel")]),
    ("カタカナ", ["ア", "イ"], [
        ("アイス", "icecream"), ("イカ", "squid"), ("ウチワ", "fan"), ("エビ", "shrimp"),
        ("オニ", "oni"), ("カメ", "turtle"), ("ウマ", "horse"), ("ウシ", "cow"),
        ("サル", "monkey"), ("ネコ", "cat")]),
    ("カタカナ", ["カ", "サ"], [
        ("カメ", "turtle"), ("カニ", "crab"), ("サル", "monkey"), ("サカナ", "fish"),
        ("ネコ", "cat"), ("キツネ", "fox"), ("クルマ", "car"), ("トケイ", "clock"),
        ("ハナ", "flower"), ("ミカン", "orange")]),
    ("カタカナ", ["タ", "ハ"], [
        ("タコ", "octopus"), ("タイヤ", "tire"), ("ハナ", "flower"), ("ハト", "bird"),
        ("ネコ", "cat"), ("キノコ", "mushroom"), ("ミカン", "orange"), ("ユキ", "snow"),
        ("カサ", "umbrella"), ("ウマ", "horse")]),
    ("カタカナ", ["マ", "ラ"], [
        ("マメ", "beans"), ("マクラ", "pillow"), ("ライオン", "lion"), ("リス", "squirrel"),
        ("カサ", "umbrella"), ("クツ", "shoe"), ("ハナ", "flower"), ("トリ", "bird"), ("イヌ", "dog"),
        ("サカナ", "fish")]),
    ("カタカナ", ["ウ", "エ", "オ"], [
        ("ウマ", "horse"), ("ウシ", "cow"), ("エホン", "book"), ("エビ", "shrimp"),
        ("オムレツ", "omelet"), ("オウム", "parrot"), ("カニ", "crab"), ("サル", "monkey"),
        ("ネコ", "cat"), ("キノコ", "mushroom")]),
]


def txt(c, x, y, s, size, color=INK, align="left"):
    c.setFillColor(color); c.setFont(FONT, size)
    if align == "center": c.drawCentredString(x, y, s)
    elif align == "right": c.drawRightString(x, y, s)
    else: c.drawString(x, y, s)


def stroke(c, width=1.7):
    c.setStrokeColor(INK); c.setFillColorRGB(1, 1, 1); c.setLineWidth(width)
    c.setLineCap(1); c.setLineJoin(1)


def icon(c, kind, x, y, scale=1):
    """Place one subject-specific original line illustration, centered in its box."""
    if kind not in ART or not ART[kind].exists():
        raise FileNotFoundError(f"Missing illustration for {kind}: {ART.get(kind)}")
    image = ImageReader(str(ART[kind])); iw, ih = image.getSize()
    box_w, box_h = 56 * scale, 47 * scale
    factor = min(box_w / iw, box_h / ih)
    w, h = iw * factor, ih * factor
    c.drawImage(image, x - w / 2, y - h / 2, w, h, mask="auto")


def page(c, no, script, targets, items):
    left, right = 42, W-42
    c.setFillColorRGB(1,1,1); c.rect(0,0,W,H,fill=1,stroke=0)
    txt(c,left,H-30,"まなびのたね",8,MUTED); txt(c,right,H-30,"国語・ひらがな／カタカナ",8,MUTED,"right")
    c.setStrokeColor(FAINT); c.setLineWidth(.7); c.line(left,H-39,right,H-39)
    txt(c,W/2,H-70,"ひらがな・カタカナさがし",19,INK,"center")
    txt(c,left,H-96,"対象年齢：年中〜年長",8,MUTED)
    txt(c,W/2,H-96,"用紙：A4縦",8,MUTED,"center")
    txt(c,right,H-96,"道具：えんぴつ",8,MUTED,"right")
    txt(c,left,H-114,"難易度：やさしい〜ふつう",7.5,MUTED)
    txt(c,right,H-114,"所要時間：約15分",7.5,MUTED,"right")
    txt(c,left,H-139,"なまえ：",9,MUTED); c.setDash(1.3,2.1); c.setStrokeColor(LINE); c.line(left+49,H-142,right,H-142); c.setDash()
    c.setFillColor(PALE); c.roundRect(left,H-189,right-left,31,7,fill=1,stroke=0)
    prompt = "えの なまえを みて、はじめの もじが " + "・".join(targets) + " の えを まるで かこもう。"
    txt(c,W/2,H-178,prompt,9.2,INK,"center")
    desc="ひらがなとカタカナから、指定された文字を絵の名前の中から探す全10ページのプリントです。"
    txt(c,W/2,H-207,desc,7.2,MUTED,"center")
    txt(c,left,H-231,f"{script}のページ　｜　さがす もじ：",9,GREEN)
    start=left+222
    for i,t in enumerate(targets):
        c.setFillColorRGB(1,1,1); c.setStrokeColor(GREEN); c.setLineWidth(1.1); c.roundRect(start+i*38,H-239,32,25,5,fill=0,stroke=1)
        txt(c,start+i*38+16,H-232,t,16,INK,"center")
    # Rows use ample whitespace; a light separator keeps each choice distinct.
    cols=2; rows=math.ceil(len(items)/cols); top=H-289; bottom=116
    row_h=(top-bottom)/rows
    for i,(label,kind) in enumerate(items):
        r,col=divmod(i,cols); cx=left+(col+.5)*(right-left)/cols; cy=top-r*row_h-row_h*.43
        c.setStrokeColor(FAINT); c.setLineWidth(.45)
        if col==1: c.line(W/2,top-r*row_h-row_h*.08,W/2,top-(r+1)*row_h+row_h*.08)
        if r<rows-1: c.line(left+6,top-(r+1)*row_h,right-6,top-(r+1)*row_h)
        # Circular search target accommodates both icon and its definitive label.
        c.setStrokeColor("#aab5ae"); c.setLineWidth(.85); c.ellipse(cx-70,cy-35,cx+70,cy+37,stroke=1,fill=0)
        icon(c,kind,cx,cy+12,.88)
        txt(c,cx,cy-32,label,17,INK,"center")
        txt(c,cx-55,cy+31,str(i+1),6.8,MUTED,"center")
    c.setStrokeColor(FAINT); c.setLineWidth(.7); c.line(left,82,right,82)
    txt(c,left,65,"教材の説明：ひらがなとカタカナから、指定された文字を絵の名前の中から探します。",7.2,MUTED)
    txt(c,left,49,"大人の方へ：家庭内での学習にご利用ください。再配布・転載・販売は禁止です。",7.2,MUTED)
    txt(c,right,31,f"{no} / 10",7.5,MUTED,"right")
    c.showPage()


def make_pdf():
    c=canvas.Canvas(str(PDF),pagesize=A4,pageCompression=1)
    c.setTitle("ひらがな・カタカナさがし")
    c.setAuthor("まなびのたね")
    c.setSubject("対象：年中〜年長｜国語｜やさしい〜ふつう｜A4縦10ページ｜約15分｜えんぴつ")
    for no,(script,targets,items) in enumerate(PAGES,1): page(c,no,script,targets,items)
    c.save()
    doc=fitz.open(PDF)
    for i,p in enumerate(doc,1):
        pix=p.get_pixmap(matrix=fitz.Matrix(1.55,1.55),alpha=False)
        pix.save(PREVIEW/f"kana-search-page-{i}.png")


if __name__ == "__main__":
    make_pdf()
    print(PDF)
