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
ART = {kind: ART_DIR / f"{filename}.png" for kind, filename in {"dog":"dog", "cow":"cow", "horse":"horse", "chair":"chair", "bubbles":"bubbles", "fox":"fox", "oni":"oni", "bird":"pigeon", "parrot":"parrot", "omelet":"omelet", "pillow":"pillow-v2"}.items()}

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
    """Original compact line pictograms, drawn directly as vector paths."""
    c.saveState(); c.translate(x, y); c.scale(scale, scale); stroke(c)
    if kind in ART:
        image = ImageReader(str(ART[kind])); iw, ih = image.getSize()
        box_w, box_h = 56, 47
        factor = min(box_w / iw, box_h / ih)
        w, h = iw * factor, ih * factor
        c.drawImage(image, -w / 2, -h / 2, w, h, mask="auto")
        c.restoreState()
        return
    if kind in ("flower",):
        for a in range(0, 360, 72):
            c.saveState(); c.rotate(a); c.ellipse(-5, 5, 5, 17, stroke=1, fill=0); c.restoreState()
        c.circle(0, 0, 4, stroke=1, fill=0); c.line(0, -7, 0, -22); c.line(0, -17, 8, -13)
    elif kind in ("dog", "cat", "fox", "rabbit", "monkey", "cow", "horse", "duck", "bird", "parrot", "oni", "turtle", "lion", "squirrel"):
        c.ellipse(-17, -12, 17, 12, stroke=1, fill=0)
        if kind == "lion": c.circle(0, 4, 22, stroke=1, fill=0)
        if kind == "squirrel": c.arc(2, -20, 24, 8, 270, 220); c.circle(-13, 14, 5, stroke=1, fill=0)
        if kind in ("rabbit",): c.ellipse(-11, 10, -5, 28, stroke=1, fill=0); c.ellipse(4, 10, 10, 28, stroke=1, fill=0)
        elif kind in ("cat", "fox", "oni"):
            p=c.beginPath(); p.moveTo(-13,7); p.lineTo(-17,21); p.lineTo(-5,14); p.lineTo(1,14); p.lineTo(15,21); p.lineTo(12,7); c.drawPath(p)
        elif kind in ("duck", "bird", "parrot"):
            c.circle(10, 9, 8, stroke=1, fill=0); p=c.beginPath(); p.moveTo(17,10); p.lineTo(24,7); p.lineTo(17,4); c.drawPath(p)
            c.ellipse(-8,-4,7,5,stroke=1,fill=0); c.line(-5,-11,-5,-16); c.line(4,-11,4,-16)
        elif kind == "turtle":
            c.arc(-13,-4,13,17,0,180); c.line(-13,5,13,5); c.circle(18,3,4,stroke=1,fill=0)
        else:
            c.circle(11, 10, 8, stroke=1, fill=0); c.line(16,3,23,0); c.line(-5,-11,-5,-17); c.line(7,-11,7,-17)
        c.circle(13, 11, 0.8, stroke=1, fill=1); c.line(-17,0,-23,5)
    elif kind in ("chair",):
        c.rect(-11,-15,22,3,stroke=1,fill=0); c.line(-9,-12,-9,9); c.line(9,-12,9,9); c.line(-9,9,9,9); c.line(-9,9,-9,22); c.line(9,9,9,22); c.line(-9,22,9,22)
    elif kind == "fan":
        c.ellipse(-17,-19,17,15,stroke=1,fill=0); c.circle(0,-3,3,stroke=1,fill=0)
        for a in (0,120,240):
            c.saveState(); c.rotate(a); c.wedge(-10,-3,10,17,35,110,stroke=1,fill=0); c.restoreState()
        c.line(0,-6,0,-23)
    elif kind == "book":
        c.roundRect(-18,-20,36,40,3,stroke=1,fill=0); c.line(0,-18,0,18); c.line(-13,10,-4,10); c.line(4,10,13,10)
    elif kind == "dish":
        c.ellipse(-23,-8,23,8,stroke=1,fill=0); c.arc(-17,-3,17,7,180,180)
    elif kind == "sea":
        for yy in (-8,0,8):
            p=c.beginPath(); p.moveTo(-23,yy); p.curveTo(-15,yy+7,-8,yy-7,0,yy); p.curveTo(8,yy+7,15,yy-7,23,yy); c.drawPath(p)
    elif kind == "tire":
        c.circle(0,0,19,stroke=1,fill=0); c.circle(0,0,9,stroke=1,fill=0)
    elif kind == "snow":
        for a in (0,60,120):
            c.saveState(); c.rotate(a); c.line(-19,0,19,0); c.line(13,0,9,4); c.line(13,0,9,-4); c.line(-13,0,-9,4); c.line(-13,0,-9,-4); c.restoreState()
    elif kind in ("umbrella",):
        c.arc(-23,-2,23,23,0,180); c.line(0,20,0,-18); c.arc(-7,-23,7,-10,180,180)
    elif kind in ("pencil",):
        c.saveState(); c.rotate(-35); c.roundRect(-5,-20,10,39,2,stroke=1,fill=0); c.line(-5,13,5,13); c.line(-3,-20,0,-27); c.line(3,-20,0,-27); c.restoreState()
    elif kind in ("candy", "icecream", "orange", "strawberry"):
        if kind == "candy":
            c.circle(0,0,11,stroke=1,fill=0); c.line(-10,4,-19,10); c.line(-10,-4,-19,-10); c.line(10,4,19,10); c.line(10,-4,19,-10)
        elif kind == "icecream":
            p=c.beginPath(); p.moveTo(-12,4); p.lineTo(12,4); p.lineTo(0,-23); p.close(); c.drawPath(p); c.circle(0,13,12,stroke=1,fill=0)
        elif kind == "strawberry":
            p=c.beginPath(); p.moveTo(-14,9); p.curveTo(-15,-3,-5,-19,0,-22); p.curveTo(8,-16,17,-4,13,8); p.close(); c.drawPath(p); c.line(-10,10,-2,17); c.line(0,7,1,18); c.line(5,9,12,14)
        else: c.circle(0,0,16,stroke=1,fill=0); c.line(0,15,4,22); c.ellipse(2,17,15,22,stroke=1,fill=0)
    elif kind in ("rice", "egg"):
        if kind == "egg": c.ellipse(-12,-20,12,20,stroke=1,fill=0)
        else:
            p=c.beginPath(); p.moveTo(-18,-12); p.lineTo(-17,12); p.lineTo(0,22); p.lineTo(17,12); p.lineTo(18,-12); p.close(); c.drawPath(p); c.circle(0,5,3,stroke=1,fill=0); c.circle(-8,-4,2,stroke=1,fill=0); c.circle(8,-4,2,stroke=1,fill=0)
    elif kind in ("car",):
        p=c.beginPath(); p.moveTo(-22,-8); p.lineTo(-18,5); p.lineTo(-8,5); p.lineTo(-2,14); p.lineTo(12,14); p.lineTo(19,4); p.lineTo(23,0); p.lineTo(23,-10); p.close(); c.drawPath(p); c.circle(-12,-10,5,stroke=1,fill=0); c.circle(13,-10,5,stroke=1,fill=0); c.line(0,5,12,5)
    elif kind in ("crab",):
        c.ellipse(-13,-8,13,9,stroke=1,fill=0); c.circle(-7,14,4,stroke=1,fill=0); c.circle(7,14,4,stroke=1,fill=0)
        for side in (-1,1):
            for yy in (-3,3): c.line(side*12,yy,side*22,yy+6)
        c.arc(-23,9,-13,21,0,150); c.arc(13,9,23,21,30,150)
    elif kind in ("fish", "squid", "shrimp"):
        if kind == "squid":
            p=c.beginPath(); p.moveTo(-12,-5); p.lineTo(-10,12); p.lineTo(0,23); p.lineTo(10,12); p.lineTo(12,-5); p.close(); c.drawPath(p)
            for dx in (-9,-3,3,9): c.line(dx,-5,dx*1.2,-21)
        elif kind == "shrimp":
            c.arc(-14,-9,15,12,180,180); c.arc(-9,-13,19,8,180,180); c.circle(17,7,5,stroke=1,fill=0); c.line(19,12,23,18); c.line(15,12,15,18)
        else:
            p=c.beginPath(); p.moveTo(-18,0); p.curveTo(-8,15,10,15,18,0); p.curveTo(10,-15,-8,-15,-18,0); p.close(); c.drawPath(p); p=c.beginPath(); p.moveTo(17,0); p.lineTo(26,9); p.lineTo(26,-9); p.close(); c.drawPath(p); c.circle(9,4,1,stroke=1,fill=1)
    elif kind in ("octopus",):
        c.arc(-14,2,14,26,0,180); c.line(-14,14,-14,5)
        for x0 in (-13,-7,0,7,13): c.line(x0,5,x0+(-3 if x0<0 else 3),-18)
        c.circle(-5,13,1,stroke=1,fill=1); c.circle(5,13,1,stroke=1,fill=1)
    elif kind in ("top",):
        p=c.beginPath(); p.moveTo(0,20); p.lineTo(17,0); p.lineTo(0,-15); p.lineTo(-17,0); p.close(); c.drawPath(p); c.line(0,-15,0,-25)
    elif kind in ("clock",):
        c.circle(0,0,18,stroke=1,fill=0); c.line(0,0,0,12); c.line(0,0,10,-5)
        for a in range(0,360,30):
            c.saveState(); c.rotate(a); c.line(0,14,0,16); c.restoreState()
    elif kind in ("shoe",):
        p=c.beginPath(); p.moveTo(-20,-8); p.curveTo(-8,-7,-8,8,0,9); p.lineTo(10,3); p.curveTo(14,-2,22,-3,22,-10); p.lineTo(22,-15); p.lineTo(-19,-15); p.close(); c.drawPath(p); c.line(-12,-10,15,-10)
    elif kind in ("balloon",):
        c.ellipse(-13,-7,13,23,stroke=1,fill=0); c.line(0,-7,0,-13); c.line(0,-13,5,-18)
    elif kind in ("pillow",):
        c.roundRect(-20,-13,40,26,7,stroke=1,fill=0); c.line(-13,0,-8,4); c.line(13,0,8,4)
    elif kind in ("beans",):
        for dx,dy in ((-10,5),(0,0),(10,-5)): c.ellipse(dx-10,dy-5,dx+10,dy+5,stroke=1,fill=0)
    elif kind in ("trumpet",):
        c.line(-19,-3,9,-3); c.line(-19,3,9,3); c.line(-19,-3,-19,3); c.line(9,-3,9,3); c.line(9,0,18,8); c.line(18,8,23,8); c.circle(-13,0,1,stroke=1,fill=0)
    elif kind in ("mushroom",):
        c.ellipse(-19,3,19,20,stroke=1,fill=0); c.roundRect(-7,-18,14,21,5,stroke=1,fill=0); c.circle(-9,12,2,stroke=1,fill=0); c.circle(8,11,2,stroke=1,fill=0)
    elif kind in ("snowman",):
        c.circle(0,-8,14,stroke=1,fill=0); c.circle(0,13,10,stroke=1,fill=0); c.circle(-3,15,1,stroke=1,fill=1); c.circle(3,15,1,stroke=1,fill=1); c.line(0,8,6,6)
    else:
        c.circle(0,0,16,stroke=1,fill=0)
    c.restoreState()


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
