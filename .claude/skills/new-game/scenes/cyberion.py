import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
INK,RUST,ORANGE,MUST,YEL,MAR,PINK,PUR,PAPER='#4a2418','#c0541d','#e07a2c','#f0b429','#f7d84a','#7a2038','#d9628a','#6f4a80','#ded8c8'
v=S(PAPER); random.seed(4)
# watercolour blotches and drafting lines
for _ in range(38):
    v.C(random.randrange(0,1600),random.randrange(0,1200),random.randrange(30,120),random.choice(['#d3ccba','#e8e2d2','#c9c6bc','#ece0a8']),"opacity='.55'")
for y,c in [(150,'#c8c25a'),(172,'#9aa86a'),(430,'#d9894a'),(640,'#c8c25a')]: v.R(0,y,1600,5,c,"opacity='.6'")
for x,c in [(250,'#c8c25a'),(272,'#9aa86a'),(1350,'#c8c25a')]: v.R(x,0,5,1200,c,"opacity='.6'")
ink=f"stroke='{INK}' stroke-width='4' stroke-linejoin='round'"
def cog(x,y,r,n,f,hub):
    v.P(cogpath(x,y,r,n),f,ink); v.C(x,y,r*.56,hub,ink)
    for i in range(6):
        a=math.pi*i/3; v.a(f"<path d='M{x} {y}L{x+r*.56*math.cos(a):.0f} {y+r*.56*math.sin(a):.0f}' stroke='{INK}' stroke-width='6'/>")
    v.C(x,y,r*.17,MAR,ink)
cog(1530,560,200,14,ORANGE,YEL); cog(1330,800,115,10,MAR,PINK); cog(60,900,190,13,'#b88a14',ORANGE); cog(620,1010,120,11,RUST,YEL); cog(860,1060,80,9,MAR,PINK)
# the Devious Cog looming on the left
cx,cy=120,600
v.P(cogpath(cx,cy,255,16,.13),'#a8381c',ink)
v.C(cx,cy,196,'#c2491b',ink)
for a in (-150,-112,-70,-30):
    r=math.radians(a); v.a(f"<path d='M{cx} {cy}L{cx+196*math.cos(r):.0f} {cy+196*math.sin(r):.0f}' stroke='{INK}' stroke-width='4'/>")
for x,y,t in [(62,495,24),(188,495,-24),(-10,575,50),(262,575,-50)]:
    v.g(f"transform='translate({x} {y}) rotate({t})'"); v.R(-30,-15,60,30,YEL,ink+" rx='6'"); v.R(-20,-4,40,8,INK); v.end()
v.P('M20 640Q120 560 220 640Q200 735 120 740T20 640Z',YEL,ink); v.P('M30 640L62 690 88 645 120 700 152 645 178 690 210 640Q120 585 30 640Z',MAR,ink)
# pipes of the organ, top right
for i,h in enumerate([250,285,315,290,255,220]): v.R(1385+i*36,-10,32,h,MUST if i%2 else YEL,ink+" rx='12'")
v.R(1372,190,244,22,MAR,ink)
# hanging cables
for i in range(6):
    v.a(f"<path d='M{1345+i*14} -10C{1320+i*10} {320+i*28} {1470+i*10} {350+i*24} {1500+i*22} {205}' fill='none' stroke='{MAR}' stroke-width='4'/>")
for i in range(4):
    v.a(f"<path d='M{240+i*22} -10C{190+i*20} {200+i*30} {60+i*10} {230+i*20} -10 {170+i*34}' fill='none' stroke='{MAR}' stroke-width='4'/>")
# factory floor: duct, belt, rollers
v.R(-10,925,1620,34,'#d99a3a',ink)
for x in range(80,1600,230): v.P(f'M{x} 934H{x+60}V928L{x+90} 942 {x+60} 956V950H{x}Z',RUST,ink)
v.R(-10,1085,1620,46,PINK,ink); v.R(-10,1131,1620,80,'#8d4a2c',ink)
for x in range(30,1600,92): v.C(x,1131,26,ORANGE,ink); v.C(x,1131,8,MAR)
def bot(x,y,s,flip=1):
    v.g(f"transform='translate({x} {y}) scale({s*flip} {s})' {ink}")
    for w in (-42,0,42): v.C(w,-8,11,MAR)
    v.P('M-70 -14C-70 -100 -40 -122 0 -122S70 -100 70 -14Z',YEL)
    v.P('M52 -70C100 -70 78 -150 122 -150L132 -138C102 -134 122 -48 64 -46Z',MUST)
    v.P('M122 -150L146 -168M130 -142L156 -142','none')
    v.C(18,-78,7,INK); v.C(48,-72,7,INK); v.end()
def tall(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' {ink}")
    v.R(-48,-60,32,60,PUR); v.R(16,-60,32,60,PUR); v.R(-62,-170,124,115,PUR,"rx='14'")
    v.R(-44,-152,88,30,PINK); v.R(-44,-114,42,28,MUST); v.R(6,-114,38,28,PINK)
    v.R(-34,-230,68,62,PUR,"rx='20'"); v.C(-12,-200,8,YEL); v.C(14,-200,8,YEL)
    v.R(-92,-150,28,90,PUR,"rx='12'"); v.R(64,-150,28,90,PUR,"rx='12'"); v.end()
bot(330,1085,1.15); bot(1150,1085,1.15,-1); bot(770,1085,.8); tall(1475,1090,1.15)
v.save('cyberion')
