from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfgen import canvas
import fitz

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "pdfs" / "count-numbers.pdf"
W, H = A4
INK = "#243b34"
MID = "#586961"
RULE = "#728078"
FAINT = "#d4dbd6"

pdfmetrics.registerFont(UnicodeCIDFont("HeiseiKakuGo-W5"))
FONT = "HeiseiKakuGo-W5"
OBJECTS = [
    ("まりは いくつ あるかな？", "ball"), ("さかなは なんびき いるかな？", "fish"),
    ("おはなは いくつ さいているかな？", "flower"), ("くるまは なんだい あるかな？", "car"),
    ("りんごは なんこ あるかな？", "apple"), ("ちょうは なんびき とんでいるかな？", "butterfly"),
    ("ふうせんは いくつ あるかな？", "balloon"), ("くっきーは いくつ あるかな？", "cookie"),
    ("かいがらは いくつ あるかな？", "shell"), ("ほしは いくつ あるかな？", "star"),
]

def text(c, x, y, value, size, color=INK, align="left"):
    c.setFillColor(color)
    c.setFont(FONT, size)
    if align == "center": c.drawCentredString(x, y, value)
    elif align == "right": c.drawRightString(x, y, value)
    else: c.drawString(x, y, value)

def line(c, x1, y1, x2, y2, width=1.6):
    c.setStrokeColor(INK); c.setLineWidth(width); c.setLineCap(1)
    c.line(x1, y1, x2, y2)

ART = {kind: ROOT / "assets/illustrations" / f"{filename}.png" for kind,filename in {
    "ball":"ball", "fish":"fish", "flower":"spring-flower", "car":"car", "apple":"apple", "butterfly":"butterfly", "balloon":"balloon", "cookie":"cookie-v2", "shell":"shell", "star":"star"
}.items()}
def draw_icon(c, kind, x, y, size=27):
    if kind not in ART or not ART[kind].exists(): raise FileNotFoundError(f"Missing illustration for {kind}: {ART.get(kind)}")
    image=ImageReader(str(ART[kind])); iw,ih=image.getSize()
    box=size*1.9; factor=min(box/iw,box/ih); w,h=iw*factor,ih*factor
    c.drawImage(image,x-w/2,y-h/2,w,h,mask="auto")

def draw_page(c, number, prompt, kind):
    left, right = 46, W-46
    c.setFillColor("#ffffff"); c.rect(0,0,W,H,fill=1,stroke=0)
    text(c,left,H-34,"まなびのたね",8,MID); text(c,right,H-34,"カテゴリ：数字",8,MID,"right")
    c.setStrokeColor(FAINT); c.setLineWidth(.7); c.line(left,H-43,right,H-43)
    text(c,W/2,H-78,"すうじを かぞえよう",20,INK,"center")
    text(c,left,H-108,"対象年齢：年少〜年長",8,MID)
    text(c,W/2,H-108,"用紙：A4縦",8,MID,"center")
    text(c,right,H-108,"道具：えんぴつ",8,MID,"right")
    text(c,left,H-127,"難易度：やさしい",8,MID)
    text(c,right,H-127,"所要時間：約10分",8,MID,"right")
    text(c,left,H-157,"なまえ：",9,MID)
    c.setStrokeColor(RULE); c.setLineWidth(.65); c.setDash(1.4,2.2); c.line(left+49,H-160,right,H-160); c.setDash()
    c.setFillColor("#f1f3f1"); c.roundRect(left,H-210,right-left,29,7,stroke=0,fill=1)
    text(c,W/2,H-199,"えを ゆびで ひとつずつ かぞえて、こたえの すうじを かこう。",9,INK,"center")
    text(c,W/2,H-230,"絵を一つずつ数え、数と数字を結びつけます。10ページのプリントです。",7.7,MID,"center")
    text(c,W/2,H-255,prompt,13,INK,"center")
    # Four columns in reading order. Rows remain separated for fingertip counting.
    xs=[W*.17,W*.39,W*.61,W*.83]
    ys=[H-336,H-434,H-532]
    for idx in range(number):
        row,col=divmod(idx,4)
        draw_icon(c,kind,xs[col],ys[row],28)
    # Large, quiet answer area for a handwritten numeral.
    text(c,left+4,143,"こたえ",12,INK)
    c.setStrokeColor(RULE); c.setLineWidth(1.15); c.roundRect(left+68,111,116,76,8,stroke=1,fill=0)
    text(c,left+195,143,"すうじを かこう",10,MID)
    c.setStrokeColor(FAINT); c.setLineWidth(.7); c.line(left,83,right,83)
    text(c,left,67,"正解だけでなく、考えたことや工夫したところも一緒に見つけてみましょう。",7.1,MID)
    text(c,left,50,"大人の方へ：家庭内での学習にご利用ください。再配布・転載・販売は禁止です。",7.2,MID)
    text(c,right,37,f"{number} / 10",7.5,MID,"right")
    c.showPage()

def build():
    c=canvas.Canvas(str(OUT),pagesize=A4,pageCompression=1)
    c.setTitle("すうじを かぞえよう")
    c.setAuthor("まなびのたね")
    c.setSubject("年少〜年長向け 数字の数え方・A4縦・10ページ・約10分・えんぴつ")
    for number,(prompt,kind) in enumerate(OBJECTS,1): draw_page(c,number,prompt,kind)
    c.save()
    # Keep every web preview derived from the PDF itself.
    pdf=fitz.open(OUT)
    previews=ROOT / "assets" / "previews"
    for page_no,page in enumerate(pdf,1):
        pix=page.get_pixmap(matrix=fitz.Matrix(120/72,120/72),alpha=False)
        pix.save(previews / f"count-numbers-page-{page_no}.png")
    return OUT

if __name__ == "__main__": print(build())
