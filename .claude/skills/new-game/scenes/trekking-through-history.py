import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
INK,CREAM,GOLD,BRASS,ORANGE,TEAL,PINK,GREEN,BLUE,PUR='#3a2457','#fdf4d2','#e0b44c','#a8802c','#e8913f','#2f9a92','#d4546c','#6fae5c','#3586b8','#7a4a96'
v=S(CREAM)
CX,CY=800,1260
def wedge(a,b,f,r0=0,r1=1900):
    A,B=math.radians(a),math.radians(b)
    v.P(f'M{CX+r0*math.cos(A):.0f} {CY+r0*math.sin(A):.0f}L{CX+r1*math.cos(A):.0f} {CY+r1*math.sin(A):.0f}L{CX+r1*math.cos(B):.0f} {CY+r1*math.sin(B):.0f}L{CX+r0*math.cos(B):.0f} {CY+r0*math.sin(B):.0f}Z',f)
# the fan of eras opening out of the clock, as on the box; the middle one stays pale behind the title
for a,b,main,light in [(180,203,ORANGE,'#f2b36c'),(206,229,TEAL,'#5fb8ae'),(232,254,PINK,'#e58596'),(257,283,'#f8e6ac','#fbeec2'),(286,308,GREEN,'#98c882'),(311,334,BLUE,'#66a9d2'),(337,360,PUR,'#a276ba')]:
    wedge(a,b,main); wedge(a+4,b-4,light,520,1000)
    for k in (.3,.62):
        m=a+(b-a)*k; wedge(m,m+.7,CREAM,380,1900)
ST=f"stroke='{INK}' stroke-width='4' stroke-linejoin='round' stroke-linecap='round'"
def at(x,y,s,rot=0): v.g(f"transform='translate({x} {y}) rotate({rot}) scale({s})' {ST}")
# hot air balloon (upper right), biplane (upper left)
at(1478,420,1)
v.P('M0 -105C68 -105 98 -55 88 -5C80 40 36 62 20 82H-20C-36 62 -80 40 -88 -5C-98 -55 -68 -105 0 -105Z','#f6d56a'); v.P('M0 -105C28 -100 42 -50 36 -5C32 36 18 62 10 82H-10C-18 62 -32 36 -36 -5C-42 -50 -28 -100 0 -105Z',PINK)
v.P('M-20 82L-18 112M20 82L18 112','none'); v.R(-24,112,48,36,'#a86a3c',"rx='6'"); v.end()
at(125,365,.95,-9)
v.R(-105,-52,190,18,CREAM,"rx='9'"); v.R(-95,16,180,18,CREAM,"rx='9'"); v.P('M-70 -36V16M-18 -36V16M40 -36V16','none')
v.P('M-120 -4H70Q96 -2 96 8Q70 18 -110 12L-142 -26H-120Z',ORANGE); v.C(0,-14,13,'#f0cfae'); v.P('M104 -30V42','none',"stroke-width='9'"); v.C(-45,48,13,INK); v.C(35,48,13,INK); v.end()
# Ferris wheel (right)
at(1500,760,1)
v.C(0,0,128,'none',"stroke-width='10'"); v.C(0,0,104,'none')
for i in range(12):
    a=math.radians(i*30); x,y=128*math.cos(a),128*math.sin(a)
    v.P(f'M0 0L{x:.0f} {y:.0f}','none'); v.R(f'{x-13:.0f}',f'{y-4:.0f}',26,22,[PINK,'#f6d56a',TEAL][i%3],"rx='6'")
v.C(0,0,17,GOLD); v.P('M0 0L-76 200M0 0L76 200M-48 128H48','none',"stroke-width='10'"); v.end()
# a pharaoh's pyramid and palm (left)
at(105,820,1)
v.P('M-170 110L-20 -120 130 110Z','#f2c36a'); v.P('M-20 -120L130 110H20Z','#d89a45')
for y in (-50,0,55): v.P(f'M{-20-(y+120)*.65:.0f} {y}H{-20+(y+120)*.65:.0f}','none',"stroke-width='2.5'")
v.P('M118 110C132 40 128 -10 140 -46','none',"stroke='#8a5a34' stroke-width='13'")
for d in ['C110 -90 76 -80 62 -48 94 -62 116 -56 140 -46','C132 -96 156 -108 188 -90 166 -80 152 -66 140 -46','C168 -70 192 -50 194 -20 174 -42 158 -46 140 -46','C112 -52 96 -30 98 -6 110 -30 122 -40 140 -46']: v.P('M140 -46'+d+'Z',GREEN)
v.end()
# viking ship on a wave (lower left)
at(150,1040,1)
v.P('M0 -170V10','none',"stroke-width='8'")
v.P('M-72 -158Q0 -138 72 -158L62 -52Q0 -34 -62 -52Z',CREAM)
for x in (-44,0,44): v.P(f'M{x-9} -150L{x-7} -48H{x+9}L{x+9} -148Z',PINK,"stroke='none'")
v.P('M-130 0Q-90 66 0 70Q96 68 132 -6C150 -34 128 -56 118 -40C130 -30 118 -12 104 6Q0 30 -104 4C-122 -14 -128 -36 -112 -46C-134 -58 -148 -28 -130 0Z','#a8603a')
for x in (-72,-36,0,36,72): v.C(x,24,15,GOLD); v.C(x,24,5,INK)
v.end()
# old motorcar (lower right)
at(1450,1060,1)
v.P('M-105 20V-18H-62L-48 -70H30L38 -18H100Q114 -14 112 20Z',TEAL); v.R(-36,-60,54,34,CREAM); v.P('M-62 -86H40','none',"stroke-width='9'")
for x,r in [(-70,36),(76,30)]:
    v.C(x,30,r,CREAM,"stroke-width='9'"); v.P(f'M{x-r} 30H{x+r}M{x} {30-r}V{30+r}M{x-r*.7:.0f} {30-r*.7:.0f}L{x+r*.7:.0f} {30+r*.7:.0f}M{x+r*.7:.0f} {30-r*.7:.0f}L{x-r*.7:.0f} {30+r*.7:.0f}','none',"stroke-width='3'"); v.C(x,30,7,INK)
v.end()
# clouds of time along the bottom
for x,y,s,f in [(60,1195,1.5,'#fffaea'),(330,1215,1.2,CREAM),(1290,1210,1.3,CREAM),(1560,1195,1.5,'#fffaea'),(540,1225,1,'#fffaea'),(1070,1225,1,'#fffaea')]:
    v.g(f"transform='translate({x} {y}) scale({s})' fill='{f}'"); v.R(-130,-8,260,70,f,"rx='35'")
    for cx,cy,r in [(-70,-8,40),(-5,-30,55),(68,-12,42)]: v.C(cx,cy,r,f)
    v.end()
# the brass pocket watch the trek starts from, and the three travellers on it
v.C(CX,CY,300,GOLD,ST); v.C(CX,CY,272,BRASS); v.C(CX,CY,252,CREAM,ST)
for i in range(60):
    a=math.radians(i*6); r0=216 if i%5==0 else 228
    v.P(f'M{CX+r0*math.cos(a):.0f} {CY+r0*math.sin(a):.0f}L{CX+240*math.cos(a):.0f} {CY+240*math.sin(a):.0f}','none',f"stroke='{INK}' stroke-width='{5 if i%5==0 else 2}'")
v.P(f'M{CX} {CY}L{CX-150} {CY-120}M{CX} {CY}L{CX+185} {CY-90}','none',f"stroke='{INK}' stroke-width='11' stroke-linecap='round'")
for x,s in [(752,.9),(800,1.05),(850,.95)]:
    v.g(f"transform='translate({x} 958) scale({s})' fill='{INK}'"); v.C(0,-78,13,INK); v.P('M-18 -62H18L22 -18 12 -20 15 4H4L0 -22 -4 4H-15L-12 -20 -22 -18Z',INK); v.end()
v.save('trekking-through-history')
