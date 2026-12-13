#!/usr/bin/env python3
"""Deterministic diagrams for two actions of the ITO group.
All labels and orbit assignments are specified explicitly; no generative text."""
from pathlib import Path
import svgwrite
import cairosvg

OUT=Path(__file__).parent/'figures'; OUT.mkdir(parents=True,exist_ok=True)
BG='#14131e'; SURFACE='#201d2d'; SURFACE2='#262237'; LINE='#554a6a'
WHITE='#f3f0f8'; MUTED='#b1a9c1'; PALE='#817a95'
VIOLET='#b79bf0'; TEAL='#8ddacc'; AMBER='#dfb88b'
FONT='DejaVu Sans, sans-serif'

def text(d,x,y,label,size=20,color=WHITE,weight='normal',anchor='start',letter=0):
    el=d.text(label,insert=(x,y),font_family=FONT,font_size=size,font_weight=weight,
              fill=color,text_anchor=anchor,letter_spacing=letter)
    d.add(el); return el

def roundrect(d,x,y,w,h,fill=SURFACE,r=20,stroke=LINE,sw=1):
    d.add(d.rect(insert=(x,y),size=(w,h),rx=r,ry=r,
                 fill=fill,stroke=stroke,stroke_width=sw))

def capsule(d,x,y,w,h,label,color,size=21):
    d.add(d.rect(insert=(x,y),size=(w,h),rx=12,ry=12,
                  fill=color,fill_opacity=.115,stroke=color,stroke_opacity=.58,stroke_width=1.15))
    text(d,x+w/2,y+h/2+size*.35,label,size,color,'bold','middle')

# FIGURE 1: exact two E8 embeddings in square-prism symmetry group.
d=svgwrite.Drawing(str(OUT/'prism_orbits.svg'),size=('1560px','790px'),viewBox='0 0 1560 790')
d.add(d.rect(insert=(0,0),size=(1560,790),fill=BG))
text(d,72,79,'Изоморфные подгруппы, различные орбиты',35,WHITE,'bold')
text(d,72,122,'Одна и та же группа симметрий призмы · действие на восьми вершинах',21,MUTED)
roundrect(d,62,156,706,546)
roundrect(d,792,156,706,546)
text(d,104,206,'Hₐ ≅ C₂³',28,VIOLET,'bold')
text(d,834,206,'Hᵦ ≅ C₂³',28,TEAL,'bold')
text(d,104,242,'Отражения по трём координатным плоскостям',17,MUTED)
text(d,834,242,'Диагональное отражение · пол-оборота · смена высоты',17,MUTED)

def prism(d,cx,cy,mode):
    def P(v):
        x,y,z=v
        return cx+80*x-80*y,cy+43*x+43*y-139*z
    verts=[(x,y,z) for z in (0,1) for x in (-1,1) for y in (-1,1)]
    # 12 edges exactly; hidden back/bottom edges muted.
    E=[]
    for i,a in enumerate(verts):
      for b in verts[i+1:]:
        if sum(k!=l for k,l in zip(a,b))==1:
          E.append((a,b))
    for a,b in E:
      xa,ya=P(a); xb,yb=P(b)
      hidden=(a[2]==0 and b[2]==0 and (a[0]+a[1] < 0 or b[0]+b[1] < 0))
      kws=dict(stroke=LINE if hidden else '#8d81a4',
                   stroke_width=2.3 if hidden else 3.1,
                   stroke_opacity=.55 if hidden else .92)
      if hidden:kws['stroke_dasharray']='7,8'
      d.add(d.line((xa,ya),(xb,yb),**kws))
    for v in verts:
      x,y,z=v; a,b=P(v)
      color=VIOLET if mode=='all' or x*y==1 else TEAL
      d.add(d.circle(center=(a,b),r=11.1,fill=BG,stroke=color,stroke_width=3.1))
      d.add(d.circle(center=(a,b),r=5.1,fill=color))

prism(d,410,540,'all')
prism(d,1137,540,'diag')
text(d,415,676,'Одна орбита: 8 вершин',23,VIOLET,'bold','middle')
text(d,1145,676,'Две орбиты: 4 + 4',23,WHITE,'bold','middle')
text(d,780,749,'Цвет вершины обозначает её орбиту. В обоих случаях |H| = 8.',19,MUTED,anchor='middle')
d.save()

# FIGURE 2: type and function orbit partitions, two E8 subgroups.
d=svgwrite.Drawing(str(OUT/'socionics_group_actions.svg'),size=('1800px','1100px'),viewBox='0 0 1800 1100')
d.add(d.rect(insert=(0,0),size=(1800,1100),fill=BG))
text(d,70,75,'Два действия группы ИТО',39,WHITE,'bold')
text(d,70,119,'G ≅ D₈ × C₂ · две подгруппы порядка 8 · два множества действия',22,MUTED)
cols=[(70,'Hᴅ  ·  Демократы',VIOLET),(928,'Hᵢ  ·  Иррационалы',TEAL)]
W=802
for colx,t,c in cols:
    roundrect(d,colx,158,W,106,fill=SURFACE)
    text(d,colx+31,205,t,30,c,'bold')
    text(d,colx+31,243,'C₂³ · порядок 8 · индекс 2 в G',19,MUTED)

demo=['ИЛЭ','СЭИ','ЭСЭ','ЛИИ','ЛИЭ','ЭСИ','СЭЭ','ИЛИ']
ari=['ЭИЭ','ЛСИ','СЛЭ','ИЭИ','ИЭЭ','СЛИ','ЛСЭ','ЭИИ']
irr=['ИЛЭ','СЭИ','СЛЭ','ИЭИ','СЭЭ','ИЛИ','ИЭЭ','СЛИ']
rat=['ЭСЭ','ЛИИ','ЭИЭ','ЛСИ','ЛИЭ','ЭСИ','ЛСЭ','ЭИИ']

def typepanel(x,rows):
    roundrect(d,x,286,W,341,fill=SURFACE)
    text(d,x+31,334,'Действие на типах  ·  16 элементов',24,WHITE,'bold')
    capsule(d,x+646,299,115,36,'8 + 8',VIOLET,17)
    for j,(lab,vals,c) in enumerate(rows):
        yy=370+j*120
        text(d,x+31,yy,lab,19,c,'bold')
        d.add(d.rect(insert=(x+30,yy+11),size=(742,67),rx=13,ry=13,
                     fill=c,fill_opacity=.052,stroke=c,stroke_width=1,stroke_opacity=.35))
        for i,name in enumerate(vals):
            capsule(d,x+42+i*90.5,yy+23,80,43,name,c,16)

typepanel(70,[('Орбита 1 · демократы',demo,VIOLET),('Орбита 2 · аристократы',ari,TEAL)])
typepanel(928,[('Орбита 1 · иррационалы',irr,VIOLET),('Орбита 2 · рационалы',rat,TEAL)])

def dot(d,x,y,num,color):
 d.add(d.circle(center=(x,y),r=27,fill=color,fill_opacity=.13,stroke=color,stroke_width=2))
 text(d,x,y+7,str(num),22,color,'bold','middle')

roundrect(d,70,650,W,326,fill=SURFACE)
roundrect(d,928,650,W,326,fill=SURFACE)
text(d,101,695,'Действие на функциях  ·  8 позиций',24,WHITE,'bold')
text(d,960,695,'Действие на функциях  ·  8 позиций',24,WHITE,'bold')
capsule(d,70+646,658,115,35,'8',VIOLET,17)
capsule(d,928+646,658,115,35,'4 + 4',TEAL,17)
# democracy single transitive orbit
roundrect(d,103,729,736,119,fill=SURFACE2,r=14,stroke=VIOLET)
for i in range(8):dot(d,167+i*87,789,i+1,VIOLET)
text(d,471,888,'Одна орбита · действие регулярно',21,VIOLET,'bold','middle')
text(d,471,930,'Hᴅ ∩ K = {e}',23,WHITE,'bold','middle')
# irrational 2 orbits
roundrect(d,961,721,736,108,fill=SURFACE2,r=14,stroke=VIOLET)
roundrect(d,961,845,736,108,fill=SURFACE2,r=14,stroke=TEAL)
text(d,987,753,'Акцептные',19,VIOLET,'bold')
text(d,987,878,'Продуктивные',19,TEAL,'bold')
for i,n in enumerate([1,3,5,7]):dot(d,1254+i*112,771,n,VIOLET)
for i,n in enumerate([2,4,6,8]):dot(d,1254+i*112,895,n,TEAL)
# foot
text(d,70,1031,'K = StabG(1) = {тождество, родство}',22,MUTED)
text(d,928,1031,'Hᵢ ∩ K = K,  |K| = 2',22,MUTED)
text(d,70,1066,'Формула орбиты:  |H·x| = |H| / |StabH(x)|',19,PALE)
d.save()

for name in ['prism_orbits','socionics_group_actions']:
    cairosvg.svg2png(url=str(OUT/f'{name}.svg'),write_to=str(OUT/f'{name}.png'),scale=1.0)
print('Created:',*[str(x) for x in sorted(OUT.iterdir())],sep='\n')
