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

def draw_icon(c, kind, x, y, size=27):
    if kind == "cookie":
        image=ImageReader(str(ROOT/"assets/illustrations/cookie-v2.png")); iw,ih=image.getSize()
        factor=(size*1.8)/max(iw,ih)
        c.drawImage(image,x-iw*factor/2,y-ih*factor/2,iw*factor,ih*factor,mask="auto")
        return
    c.saveState(); c.translate(x, y); c.setStrokeColor(INK); c.setFillColor("#ffffff"); c.setLineWidth(1.7); c.setLineJoin(1); c.setLineCap(1)
    if kind == "ball":
        c.circle(0, 0, size*.78, stroke=1, fill=0)
        c.circle(0, 0, size*.27, stroke=1, fill=0)
        for angle in [0, 72, 144, 216, 288]:
            c.saveState(); c.rotate(angle); p=c.beginPath(); p.moveTo(0,size*.27); p.curveTo(3,size*.48,10,size*.63,14,size*.72); c.drawPath(p); c.restoreState()
    elif kind == "fish":
        p=c.beginPath(); p.moveTo(-size*.7,0); p.curveTo(-size*.25,size*.62,size*.55,size*.53,size*.68,0); p.curveTo(size*.55,-size*.53,-size*.25,-size*.62,-size*.7,0); c.drawPath(p)
        p=c.beginPath(); p.moveTo(size*.62,0); p.lineTo(size,size*.44); p.lineTo(size,-size*.44); p.close(); c.drawPath(p)
        c.circle(size*.34,size*.12,1.8,stroke=0,fill=1); c.arc(-size*.17,-size*.23,size*.52,size*.26,260,190)
    elif kind == "flower":
        c.circle(0, size*.33, size*.24, stroke=1, fill=0); c.circle(size*.31,size*.1,size*.24,stroke=1,fill=0); c.circle(size*.2,-size*.26,size*.24,stroke=1,fill=0); c.circle(-size*.2,-size*.26,size*.24,stroke=1,fill=0); c.circle(-size*.31,size*.1,size*.24,stroke=1,fill=0)
        c.circle(0,0,size*.2,stroke=1,fill=0); line(c,0,-size*.45,0,-size*1.0); p=c.beginPath(); p.moveTo(0,-size*.7); p.curveTo(size*.18,-size*.55,size*.36,-size*.72,size*.34,-size*.88); p.curveTo(size*.18,-size*.88,size*.06,-size*.82,0,-size*.7); c.drawPath(p)
    elif kind == "car":
        p=c.beginPath(); p.moveTo(-size*.85,-size*.22); p.lineTo(-size*.72,size*.08); p.lineTo(-size*.38,size*.08); p.lineTo(-size*.12,size*.42); p.lineTo(size*.46,size*.42); p.lineTo(size*.72,size*.08); p.lineTo(size*.84,-size*.08); p.lineTo(size*.84,-size*.35); p.lineTo(-size*.85,-size*.35); p.close(); c.drawPath(p)
        line(c,-size*.12,size*.32,size*.34,size*.32,1.2); c.circle(-size*.48,-size*.36,size*.15,stroke=1,fill=0); c.circle(size*.48,-size*.36,size*.15,stroke=1,fill=0)
    elif kind == "apple":
        p=c.beginPath(); p.moveTo(0,size*.52); p.curveTo(-size*.1,size*.72,-size*.38,size*.58,-size*.58,size*.28); p.curveTo(-size*.9,-size*.2,-size*.62,-size*.85,-size*.24,-size*.81); p.curveTo(-size*.1,-size*.78,0,-size*.68,0,-size*.68); p.curveTo(size*.18,-size*.84,size*.51,-size*.84,size*.64,-size*.54); p.curveTo(size*.84,-size*.12,size*.53,size*.58,size*.22,size*.65); p.curveTo(size*.1,size*.67,size*.04,size*.58,0,size*.52); c.drawPath(p)
        line(c,0,size*.54,size*.04,size*.88,1.5); p=c.beginPath(); p.moveTo(size*.02,size*.72); p.curveTo(size*.23,size*.98,size*.52,size*.88,size*.46,size*.68); p.curveTo(size*.26,size*.59,size*.1,size*.63,size*.02,size*.72); c.drawPath(p)
    elif kind == "butterfly":
        p=c.beginPath(); p.moveTo(0,0); p.curveTo(-size*.2,size*.72,-size*.9,size*.83,-size*.73,size*.3); p.curveTo(-size*.95,-size*.34,-size*.34,-size*.51,0,0); p.curveTo(size*.34,-size*.51,size*.95,-size*.34,size*.73,size*.3); p.curveTo(size*.9,size*.83,size*.2,size*.72,0,0); c.drawPath(p)
        line(c,0,-size*.34,0,size*.42,2); c.arc(-size*.28,size*.32,size*.02,size*.58,10,80); c.arc(-size*.02,size*.32,size*.28,size*.58,90,80)
    elif kind == "kite":
        p=c.beginPath(); p.moveTo(0,size*.82); p.lineTo(size*.58,0); p.lineTo(0,-size*.76); p.lineTo(-size*.58,0); p.close(); c.drawPath(p); line(c,0,size*.82,0,-size*.76,1.1); line(c,-size*.58,0,size*.58,0,1.1)
        p=c.beginPath(); p.moveTo(0,-size*.76); p.curveTo(size*.2,-size*.98,-size*.17,-size*1.1,size*.08,-size*1.24); c.drawPath(p)
    elif kind == "cookie":
        c.circle(0,0,size*.72,stroke=1,fill=0)
        c.circle(0,0,size*.58,stroke=1,fill=0)
        c.setFillColor(INK)
        for dx,dy,r in [(-.33,.22,.10),(.18,.35,.10),(.38,-.2,.11),(-.23,-.32,.10),(.04,-.05,.11)]: c.circle(dx*size,dy*size,r*size,stroke=0,fill=1)
    elif kind == "balloon":
        p=c.beginPath(); p.moveTo(0,-size*.51); p.curveTo(-size*.14,-size*.32,-size*.66,-size*.21,-size*.66,size*.25); p.curveTo(-size*.66,size*.99,size*.66,size*.99,size*.66,size*.25); p.curveTo(size*.66,-size*.21,size*.14,-size*.32,0,-size*.51); p.close(); c.drawPath(p)
        line(c,0,-size*.51,0,-size*.66,1.3); p=c.beginPath(); p.moveTo(0,-size*.66); p.curveTo(size*.12,-size*.9,-size*.1,-size*1.05,size*.08,-size*1.18); c.drawPath(p)
    elif kind == "shell":
        p=c.beginPath(); p.moveTo(-size*.68,-size*.34); p.curveTo(-size*.64,size*.08,-size*.45,size*.6,0,size*.74); p.curveTo(size*.45,size*.6,size*.64,size*.08,size*.68,-size*.34); p.close(); c.drawPath(p)
        for dx in [-.47,-.24,0,.24,.47]: line(c,0,-size*.32,dx*size,size*(.64-abs(dx)*.22),1.1)
        c.arc(-size*.68,-size*.52,size*.68,-size*.16,0,180)
    elif kind == "star":
        p=c.beginPath()
        for i in range(10):
            import math
            a=math.pi/2+i*math.pi/5; r=size*(.78 if i%2==0 else .35); px=math.cos(a)*r; py=math.sin(a)*r
            (p.moveTo if i==0 else p.lineTo)(px,py)
        p.close(); c.drawPath(p)
    c.restoreState()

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
