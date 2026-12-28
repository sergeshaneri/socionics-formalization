from pathlib import Path
D=Path(__file__).resolve().parent
C,V,W,S,B,F='#82DFEC','#C7A7FF','#F0EEF5','#C4BED4','#0B0912','#34294E'
def start(h):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="{h}" viewBox="0 0 800 {h}" font-family="Segoe UI, sans-serif" text-anchor="middle"><defs><linearGradient id="bg" x2="100%" y2="100%"><stop stop-color="{B}"/><stop offset="1" stop-color="#191426"/></linearGradient></defs><rect width="800" height="{h}" fill="url(#bg)"/>']
def text(x,y,t,c=W,size=20):a.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}">{t}</text>')
def box(x,y,w,h,c,edge=F):a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="{edge}"/>')
def line(x,y,u,v,c=S,w=2):a.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}" stroke-width="{w}"/>')
def save(i):(D/f'figure-{i}.svg').write_text('\n'.join(a+['</svg>']),encoding='utf8')
a=start(490)
text(160,34,'Четыре ромба',V,22)
text(578,34,'Три разбиения плиток',C,22)
for r in range(4):
    for j in range(4):
        x,y=32+64*j,65+64*r
        e,n=r%2,j%2
        box(x,y,64,64,F)
        u,v=x+64*(1-n),y+64*(1-e)
        a.append(f'<polygon points="{u},{v} {2*x+64-u},{v} {u},{2*y+64-v}" fill="{V}" stroke="{B}"/>')
        for k,b in enumerate([e,n,e^n]):box(356+k*158+j*32,129+r*32,32,32,C if b else B)
for k,label in enumerate(['e','n','e + n mod 2']):text(420+158*k,106,label,C,22)
line(308,193,337,193);line(329,185,337,193);line(329,201,337,193)
text(578,298,'Тёмная клетка — 0, голубая — 1',S,19)
line(26,347,774,347,F,1)
for i,pair in enumerate(['00','01','10','11']):
    x=38+194*i; e,n=map(int,pair);y=374
    box(x,y,48,48,F);u,v=x+48*(1-n),y+48*(1-e)
    a.append(f'<polygon points="{u},{v} {2*x+48-u},{v} {u},{2*y+48-v}" fill="{V}"/>')
    text(x+96,405,pair,W,22)
text(400,463,'Код en: прямой угол лавандового треугольника задаёт пару битов',S,19)
save(1)
a=start(510)
text(198,34,'Плоскость H признаков',V,21);text(600,34,'Строки de ↓, столбцы cn →',C,21)
# Equilateral triangle: circumcircle of the side midpoints
P={4:(198,76),1:(18,388),2:(378,388),5:(108,232),6:(288,232),3:(198,388),7:(198,284)}
for i,j in [(1,4),(2,4),(1,6),(2,5),(4,3),(1,2)]:line(*P[i],*P[j],C if j==2 else V,4 if j==2 else 2)
a.append(f'<circle cx="198" cy="284" r="104" fill="none" stroke="{V}" stroke-width="2"/>')
for i,(x,y) in P.items():
    col=C if i<4 else V
    a.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{col}" stroke="{B}" stroke-width="2"/>')
for i,(x,y) in enumerate([(25,419),(371,419),(198,419),(226,82),(67,222),(330,222),(198,322)],1):
    t='+'.join(k for j,k in enumerate('end') if i>>j&1)
    if i==7:box(156,301,84,28,B,B)
    text(x,y,t,C if i<4 else W,19)
line(398,54,398,431,F,1)
for i in range(4):
    text(485+81*i,87,f'{i:02b}',S,18);text(423,139+79*i,f'{i:02b}',S,18)
for r,row in enumerate(['ИЛЭ ЛИЭ СЭЭ ЭСЭ','СЭИ ЭСИ ИЛИ ЛИИ','ИЭЭ ЭИЭ СЛЭ ЛСЭ','СЛИ ЛСИ ИЭИ ЭИИ']):
    for j,t in enumerate(row.split()):
        x,y=445+81*j,98+79*r
        pair=str(r%2)+str(j%2)
        box(x,y,80,78,['#253E49','#302447','#193039','#211930'][2*(r%2)+j%2])
        text(x+40,y+32,t,W,20);text(x+40,y+60,pair,C,18)
line(445,256,769,256,V,3)
text(198,470,'L = {e, n, e+n}',C,21);text(603,459,'Под типом — код en',C,19);text(603,487,'Над чертой d = 0, под ней d = 1',V,18)
save(2)
