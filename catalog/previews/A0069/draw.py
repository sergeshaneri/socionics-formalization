from pathlib import Path
out=Path(__file__).parent
white,dim,lav,cyan='#F0EEF5','#C4BED4','#C7A7FF','#82DFEC'
def start(h):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="{h}" viewBox="0 0 800 {h}" font-family="Segoe UI, sans-serif" text-anchor="middle"><defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#0B0912"/><stop offset="1" stop-color="#191426"/></linearGradient></defs><rect width="800" height="{h}" fill="url(#bg)"/>']
def text(x,y,t,c=white,k='',size=20):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" class="{k}">{t}</text>')
def rect(x,y,w,h,c='none'):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{c}" stroke="#34294E"/>')
def save(i):
    (out/f'figure-{i}.svg').write_text('\n'.join(svg+['</svg>']),encoding='utf8')
names='I A O V AV OV'.split()
svg=start(460)
text(36,39,'x / y',dim,'',17)
for i in range(8):
    text(92+i*53,39,i+1,dim)
    text(36,87+i*47,i+1,dim)
    for j in range(8):
        a=(j-i)%4
        b=int(i//4!=j//4)
        n=min(a,4-a)+3*b
        x,y=92+j*53,80+i*47
        rect(x-25,y-21,50,42,['#211A31','#392955','#302241','#163641','#19424E','#162B39'][n])
        text(x,y+7,names[n],cyan if b else lav,'pair')
text(636,48,'От позиции 1',white)
for j,label in enumerate(['одно место в цикле','соседи','напротив']):
    text(636,106+111*j,label,dim)
    for b in range(2):
        n=j+b*3
        text(636,140+111*j+32*b,names[n]+'   →   '+['1','2, 4','3','5','6, 8','7'][n],cyan if b else lav,'target')
save(1)
svg=start(394)
for j,s in enumerate(names):
    text(200+j*82,44,s,lav if j<3 else cyan,'head')
text(86,44,'Знак V',dim);text(722,44,'Кратность',dim,'',18)
for i in range(6):
    y=84+44*i+(12 if i>=3 else 0)
    a=2-2*(i%3);v=1 if i<3 else -1;o=a*a//2-1
    if i%3==1:rect(23,y-23,754,35,'#241C36')
    text(86,y,'в фазе' if v==1 else 'противофаза',dim,'',17)
    for j,x in enumerate([1,a,o,v,v*a,v*o]):
        text(200+j*82,y,str(x).replace('-','−'),white if x else dim,'eig')
    text(722,y,1+int(a==0),lav,'mult')
svg.append('<path d="M657 18 V332" stroke="#827598"/>')
text(400,368,'P = Q,  P² = 8I₆',cyan,'',22)
save(2)
