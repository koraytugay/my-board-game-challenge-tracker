import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
CREAM,GINGER,DG,LG,PUR,TEAL,PINK,MUST,GREEN,INK='#fbf3e2','#e8933c','#c46a24','#f8d9a8','#8e3fa8','#3bb8c4','#d81b78','#e8b83a','#7fae5a','#5a3420'
v=S(CREAM); random.seed(5)
def hexp(x,y,r): return 'M'+'L'.join(f'{x+r*math.cos(math.radians(60*i-90)):.1f} {y+r*math.sin(math.radians(60*i-90)):.1f}' for i in range(6))+'Z'
pale=['#f6e2bd','#d3e9e4','#eedcf0','#fadbe2','#e2ecc8','#fbf3e2']
bold=[('#e8b83a','#f7dc8a'),('#3bb8c4','#9adbe0'),('#a766bd','#d3aee0'),('#e46a9e','#f6b4cd'),('#7fae5a','#bcd89a'),('#e8933c','#f8c88a'),('#5a86c8','#a8c2ea')]
R=62; W=R*math.sqrt(3); n=0
for row in range(15):
    y=row*R*1.5
    for col in range(17):
        x=col*W+(W/2 if row%2 else 0); n+=1
        edge=abs(x-800)/800
        strong = y>900 or (edge>.68 and y>260)
        if strong: base,light=random.choice(bold)
        else: base=random.choice(pale) if y>420 else random.choice(['#fbf3e2','#fbf3e2','#f8ecd2','#f4eadc']); light='#fffaf0'
        v.P(hexp(x,y,R-2),base,"stroke='#fffaf0' stroke-width='5'")
        k=random.randrange(4)
        if k==0:
            for dx,dy in [(0,0),(-24,-14),(24,-14),(-24,16),(24,16),(0,-30),(0,30)]: v.C(f'{x+dx:.0f}',y+dy,5,light)
        elif k==1:
            for r in (38,24,10): v.P(hexp(x,y,r),'none',f"stroke='{light}' stroke-width='4'")
        elif k==2:
            for d in (-26,-9,8,25): v.P(f'M{x-34:.0f} {y+d+10}L{x+34:.0f} {y+d-14}','none',f"stroke='{light}' stroke-width='5' stroke-linecap='round'")
        else:
            for a in range(0,360,60):
                t=math.radians(a); v.C(f'{x+17*math.cos(t):.0f}',f'{y+17*math.sin(t):.0f}',9,light)
            v.C(f'{x:.0f}',y,8,base)
        v.P(hexp(x,y,R-10),'none',"stroke='#b89a78' stroke-width='1.5' stroke-dasharray='5 6' opacity='.55'")
ink=f"stroke='{INK}' stroke-width='4' stroke-linejoin='round' stroke-linecap='round'"
def sleeper(x,y,s,fur,dark,light,flip=1):
    v.g(f"transform='translate({x} {y}) scale({s*flip} {s})' {ink}")
    v.a("<ellipse cx='0' cy='20' rx='150' ry='96' fill='%s'/>"%fur)
    for d in ['M20 -74q14 26 4 48','M62 -64q10 24-2 44','M100 -44q6 20-8 36','M-22 -74q12 22 4 40']: v.P(d,'none',f"stroke='{dark}' stroke-width='13'")
    v.P('M138 44C160 118 40 150 -92 106C-120 96 -112 66 -82 74C20 100 100 84 112 46Z',fur)
    for d in ['M70 90l8 34','M20 98l0 34','M-34 94l-8 30']: v.P(d,'none',f"stroke='{dark}' stroke-width='11'")
    v.P('M-148 -30L-140 -104 -96 -66ZM-74 -66L-24 -94 -28 -26Z',fur); v.P('M-134 -46L-132 -82 -110 -64ZM-62 -62L-38 -76 -40 -46Z','#f2a9a0')
    v.C(-86,-6,70,fur); v.a("<ellipse cx='-86' cy='22' rx='40' ry='28' fill='%s' stroke='none'/>"%light)
    for d in ['M-86 -74v26','M-108 -70l6 22','M-64 -70l-6 22']: v.P(d,'none',f"stroke='{dark}' stroke-width='8'")
    v.P('M-126 -10q14 14 28 0M-74 -10q14 14 28 0','none'); v.P('M-96 12h20l-10 11Z','#e46a7a'); v.P('M-86 23q-6 14-18 8M-86 23q6 14 18 8','none')
    v.P('M-112 22l-48-8M-112 32l-46 8M-60 22l48-8M-60 32l46 8','none',"stroke-width='2.5'")
    for px in (-52,0): v.a(f"<ellipse cx='{px}' cy='96' rx='28' ry='18' fill='{light}'/>")
    v.end()
def yarn(x,y,r,f,l):
    v.C(x,y,r,f,ink)
    for k in (-.55,-.15,.25,.65):
        v.P(f'M{x-r*.85:.0f} {y+r*k*.6:.0f}Q{x} {y+r*(k-.55):.0f} {x+r*.85:.0f} {y+r*k:.0f}','none',f"stroke='{l}' stroke-width='5' stroke-linecap='round'")
    v.P(f'M{x+r*.6} {y+r*.8}C{x+r*1.5} {y+r*1.5} {x+r*2} {y+r*.5} {x+r*2.8} {y+r*1.05}','none',f"stroke='{f}' stroke-width='6' stroke-linecap='round'")
def button(x,y,r,f):
    v.C(x,y,r,f,ink); v.C(x,y,r*.66,'none',"stroke='#fffaf0' stroke-width='3'")
    for dx,dy in [(-1,-1),(1,-1),(-1,1),(1,1)]: v.C(x+dx*r*.2,y+dy*r*.2,r*.1,INK)
sleeper(190,1040,1.35,GINGER,DG,LG)
sleeper(1455,760,.95,'#8d8a94','#55505e','#e8e4ea',-1)
sleeper(1060,1130,.85,'#f4ead8','#4a3a34','#fffaf0',-1)
yarn(1350,1085,70,PINK,'#f6a4c8'); yarn(130,640,48,TEAL,'#b8eaee'); yarn(640,1140,52,PUR,'#cf9ade')
for x,y,r,f in [(420,1120,30,MUST),(1530,1120,36,TEAL),(90,830,26,PINK),(1545,520,24,PUR),(850,1160,24,GREEN)]: button(x,y,r,f)
v.save('calico')
