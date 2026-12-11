from pathlib import Path
import fitz
from fontTools.ttLib import TTCollection
from fontTools import subset
ROOT=Path(__file__).resolve().parents[1]
PDF=ROOT/'assets/pdfs/more-which.pdf'
items=[
('おおい ほうを ○で かこもう',[('●',3,'▲',5),('★',4,'◆',2)]),
('おおい ほうを ○で かこもう',[('♥',6,'☀',3),('■',2,'○',7)]),
('おおい ほうを ○で かこもう',[('✿',8,'✚',5),('△',4,'●',9)]),
('すくない ほうを ○で かこもう',[('★',7,'■',3),('○',5,'▲',8)]),
('すくない ほうを ○で かこもう',[('◆',9,'♥',4),('☀',6,'✿',2)]),
('すくない ほうを ○で かこもう',[('✚',3,'△',7),('●',10,'★',6)]),
('おなじ かずの ほうに ○を つけよう',[('○',4,'■',4),('▲',7,'◆',7)]),
('おなじ かずの ほうに ○を つけよう',[('✿',2,'☀',2),('♥',9,'✚',9)]),
('おおい ほうを ○、すくない ほうを △で かこもう',[('●',3,'★',8),('◆',6,'▲',2)]),
('おなじ かずの ほうに ○を つけよう',[('■',5,'✿',5),('☀',10,'○',10)])]
def build():
 PDF.parent.mkdir(parents=True,exist_ok=True)
 doc=fitz.open(); source_font='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
 face=TTCollection(source_font).fonts[0]
 chars=''.join(str(v) for pair in items for v in pair)+ 'どちらがおおい？対象年中小算数数字難易度やさしいふつう縦道具えんぴつページ分名前なまえ問題もんだいくらべてこたえようおうちの方へグループ見くらべて答えを考えます大人家庭内学習にご利用ください再配布転載販売は禁止です0123456789 /：〜・○△A4'
 opt=subset.Options();opt.retain_gids=True;sub=subset.Subsetter(options=opt);sub.populate(text=chars);sub.subset(face)
 compact='/tmp/more-which-font.otf';face.save(compact)
 font=compact
 def txt(pg,x,y,s,size=11): pg.insert_text((x,y),s,fontname='jp',fontsize=size,color=(0,0,0))
 def shape(pg,kind,cx,cy):
  if kind in ('●','○','♥','✿'): pg.draw_circle((cx,cy),5,color=(0,0,0),fill=(0,0,0) if kind in ('●','♥') else None,width=1)
  elif kind in ('■','◆'): pg.draw_rect((cx-5,cy-5,cx+5,cy+5),color=(0,0,0),fill=(0,0,0),width=1)
  elif kind in ('▲','△'):
   pts=[(cx,cy-6),(cx-6,cy+5),(cx+6,cy+5),(cx,cy-6)]
   for u,v in zip(pts,pts[1:]): pg.draw_line(u,v,color=(0,0,0),width=1)
  elif kind in ('■','◆','✚'):
   pg.draw_rect((cx-5,cy-5,cx+5,cy+5),color=(0,0,0),fill=(0,0,0) if kind in ('■','◆','✚') else None,width=1)
  else:
   pts=[(cx,cy-6),(cx+2,cy-2),(cx+6,cy-2),(cx+3,cy+1),(cx+4,cy+6),(cx,cy+3),(cx-4,cy+6),(cx-3,cy+1),(cx-6,cy-2),(cx-2,cy-2),(cx,cy-6)]
   for u,v in zip(pts,pts[1:]): pg.draw_line(u,v,color=(0,0,0),width=1)

 for p,(instruction,questions) in enumerate(items,1):
  pg=doc.new_page(width=595.28,height=841.89);pg.insert_font(fontname='jp',fontfile=font)
  pg.draw_rect((36,34,559,132),color=(0,0,0),width=1.2)
  txt(pg,50,72,'どちらがおおい？',22);txt(pg,50,96,'対象：年中〜小1　・　算数：数字　・　難易度：やさしい〜ふつう　・　A4縦　・　えんぴつ　・　10ページ 約15分',8);txt(pg,365,120,'なまえ：________________',10)
  pg.draw_rect((38,150,557,202),color=(0,0,0),width=1);txt(pg,50,181,instruction,13)
  for qi,(a,na,b,nb) in enumerate(questions,1):
   top=224+(qi-1)*218;bottom=top+195;pg.draw_rect((38,top,557,bottom),color=(0,0,0),width=.8);txt(pg,52,top+23,f'もんだい {qi}',10)
   for gx,kind,n in [(72,a,na),(318,b,nb)]:
    pg.draw_rect((gx,top+38,gx+205,top+148),color=(0,0,0),width=.7)
    for i in range(n): shape(pg,kind,gx+20+(i%5)*40,top+61+(i//5)*35)
   txt(pg,227,top+169,'くらべて こたえよう',9)
  pg.draw_line((40,756),(555,756),color=(0,0,0),width=.7);txt(pg,42,776,'おうちの方へ：2つのグループを見くらべて、答えを考えます。',8);txt(pg,42,796,'大人の方へ：家庭内での学習にご利用ください。再配布・転載・販売は禁止です。',7.5);txt(pg,514,829,f'{p} / 10',9)
 doc.save(PDF,garbage=4,deflate=True)
if __name__=='__main__': build()
