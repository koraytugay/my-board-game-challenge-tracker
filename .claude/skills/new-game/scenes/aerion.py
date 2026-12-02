import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
INK,PUR,DEEP,MAG,PINK,BLUE,SKY,CREAM,YEL,RED='#2e1c45','#7e508a','#4b3172','#a53277','#d884ac','#2f8fd0','#8287a8','#f9ede4','#f4cf4a','#d63a3a'
ST=f"stroke='{INK}' stroke-width='4' stroke-linejoin='round' stroke-linecap='round'"
v=S('#8a5698'); random.seed(18)
# painted sky patches and pink lightning
for x,y,r,f in [(800,420,420,'#9660a0'),(800,420,270,'#a36ba8'),(120,430,330,'#7a4a90'),(1520,640,380,'#6c4488'),(260,1000,360,'#9a4f8c')]: v.C(x,y,r,f)
for _ in range(34):
    x,y=random.randrange(-80,1600),random.randrange(60,1100)
    v.P(f'M{x} {y}q{random.randrange(60,150)} {random.randrange(-26,26)} {random.randrange(170,300)} {random.randrange(-12,12)}','none',f"stroke='{random.choice(['#9a649f','#75488c','#a86a9e'])}' stroke-width='{random.randrange(7,16)}' stroke-linecap='round'")
for d in ['M-20 330L150 360 120 390 330 372','M1620 960L1450 920 1486 892 1300 905','M30 820L120 760 118 800 240 730']:
    v.P(d,'none',"stroke='#f2559f' stroke-width='7' stroke-linejoin='bevel'")
def cloud(x,y,s,f,shade):
    v.g(f"transform='translate({x} {y}) scale({s})'")
    def blob(dy,c):
        v.R(-170,-10+dy,340,70,c,"rx='35'")
        for cx,cy,r in [(-105,-5,52),(-35,-32,70),(55,-22,62),(120,2,45)]: v.C(cx,cy+dy,r,c)
    blob(14,shade); blob(0,f); v.end()
cloud(210,350,.6,'#cbb0d4','#ab8cbc'); cloud(1180,230,.45,'#cbb0d4','#ab8cbc'); cloud(500,760,.8,'#b794c2','#9a76ac'); cloud(1120,800,.9,'#b794c2','#9a76ac')
# the great blue kite-beast, looming on the right
v.g(f"transform='translate(1485 520) rotate(8) scale(1.05)' {ST}")
v.P('M0 -235L190 -75 105 230 -150 150 -175 -120Z',BLUE)
v.P('M0 -235L0 5 -175 -120Z','#55b2e4'); v.P('M0 -235L190 -75 0 5Z','#2574b8'); v.P('M0 5L190 -75 105 230Z','#1e5c9e'); v.P('M0 5L105 230 -150 150Z','#2a7fc2')
v.P('M-108 -18C-70 -70 55 -76 100 -22C105 60 55 132 -8 138C-72 126 -112 62 -108 -18Z','#7a2760')
v.P('M-106 -20L-86 20 -66 -42 -44 8 -22 -54 2 2 24 -56 46 4 66 -46 86 8 98 -22C60 -74 -66 -74 -106 -20Z',CREAM)
v.P('M-88 70L-66 38 -48 96 -26 62 -6 122 14 66 34 104 54 48 72 78C50 120 20 138 -8 138C-42 132 -70 108 -88 70Z',CREAM)
v.P('M-104 -100l62 26M96 -108l-60 30','none',"stroke-width='11'")
v.P('M105 230C150 300 70 330 130 400','none')
for x,y in [(122,285),(98,342)]: v.P(f'M{x-22} {y-12}L{x} {y} {x-22} {y+12}ZM{x+22} {y-12}L{x} {y} {x+22} {y+12}Z',MAG)
v.end()
# cloud banks along the bottom
cloud(230,1040,1.5,'#e6d3e4','#bb9cc6'); cloud(1370,1055,1.55,'#e6d3e4','#bb9cc6'); cloud(800,1175,2.1,'#f6eaf0','#cbb0d4'); cloud(-20,1190,1.5,'#f6eaf0','#cbb0d4'); cloud(1610,1190,1.5,'#f6eaf0','#cbb0d4')
def owlship(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' {ST}")
    v.P('M-62 20H62L44 105 22 88 0 108 -22 88 -44 105Z',CREAM)
    for dx in (-34,0,34): v.R(dx-9,40,18,26,'#8fd0e0',"rx='9'")
    v.P('M-70 22L-72 -88 -40 -58H40L72 -88 70 22Z','#d99a3c')
    for dx in (-30,30): v.C(dx,-24,22,CREAM); v.C(dx,-24,8,INK)
    v.P('M-12 -2H12L0 18Z',YEL); v.P('M0 -88V-58','none'); v.P('M0 -118L40 -105 0 -92Z',RED); v.P('M0 -92V-70','none'); v.end()
def redship(x,y,s,flip=1):
    v.g(f"transform='translate({x} {y}) scale({s*flip} {s})' {ST}")
    for dx in (-45,30):
        v.P(f'M{dx} 30L{dx-12} 92','none',"stroke-width='8'"); v.P(f'M{dx-46} 112C{dx-46} 84 {dx-6} 78 {dx+18} 96C{dx+22} 118 {dx-30} 124 {dx-46} 112Z',YEL)
    v.P('M-105 20C-100 -80 40 -105 100 -30C80 -42 52 -30 52 -8C20 -34 -4 -24 -8 0C-40 -22 -70 -8 -105 20Z',RED)
    v.P('M-105 20C-70 -8 -40 -22 -8 0C-4 -24 20 -34 52 -8C52 -30 80 -42 100 -30C100 30 40 55 -30 48C-70 45 -98 38 -105 20Z',INK)
    for d,c in [('M88 -36C130 -60 140 -90 175 -92',(175,-92)),('M92 -22C140 -26 152 -44 190 -40',(190,-40))]: v.P(d,'none'); v.C(c[0],c[1],9,PINK)
    v.C(20,18,10,CREAM); v.C(52,6,10,CREAM); v.end()
def glider(x,y,s,flip=1):
    v.g(f"transform='translate({x} {y}) scale({s*flip} {s}) rotate(-8)' {ST}")
    v.P('M-130 -20L40 -62 62 -38 -105 6Z','#8fc47a'); v.P('M-100 42L72 4 94 28 -76 70Z','#8fc47a')
    v.P('M-70 -34L-45 52M20 -52L45 12','none')
    v.P('M-30 8C-20 -30 60 -34 82 -4L96 14 -18 38Z',CREAM); v.C(40,-26,26,YEL); v.C(48,-30,6,INK); v.P('M66 -26l26 6 -26 12Z','#e8822a')
    v.P('M-150 8L-112 -6M-160 40L-110 26','none'); v.end()
def hexship(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' {ST}")
    pts=[(95*math.cos(math.radians(60*i)),95*math.sin(math.radians(60*i))) for i in range(6)]
    v.P('M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in pts)+'Z','none',"stroke='#8a4a30' stroke-width='13'")
    for a,b in pts: v.P(f'M0 0L{a:.0f} {b:.0f}','none',"stroke='#8a4a30' stroke-width='7'")
    for a,b in pts: v.C(f'{a:.0f}',f'{b:.0f}',27,'#e8a23a'); v.C(f'{a:.0f}',f'{b:.0f}',15,CREAM); v.C(f'{a-5:.0f}',f'{b-2:.0f}',3,INK); v.C(f'{a+5:.0f}',f'{b-2:.0f}',3,INK)
    v.C(0,0,18,YEL); v.P('M-4 -8C-40 -150 -4 -165 4 -10ZM4 8C40 150 4 165 -4 10Z','#5f9a4a'); v.end()
owlship(105,560,1.05); redship(125,850,.9); hexship(1480,975,.85); glider(150,1110,.85); redship(1150,1150,.6,-1)
owlship(520,1085,.6); glider(850,1120,.65,-1)
def die(x,y,s,rot,n):
    v.g(f"transform='translate({x} {y}) rotate({rot}) scale({s})' {ST}"); v.R(-34,-34,68,68,'#55b2e4',"rx='14'")
    for a,b in {2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],5:[(-1,-1),(1,-1),(0,0),(-1,1),(1,1)]}[n]: v.C(a*17,b*17,6.5,CREAM,"stroke='none'")
    v.end()
die(300,1150,.9,-16,5); die(1330,1150,.8,20,3); die(70,990,.65,28,2)
# arrows of the wind
for x,y,r in [(305,560,-12),(1270,300,160),(300,745,20)]:
    v.g(f"transform='translate({x} {y}) rotate({r})' fill='{INK}'"); v.P('M-34 0H30','none',f"stroke='{INK}' stroke-width='5'"); v.P('M30 -11L58 0 30 11ZM-34 0L-52 -14 -38 0 -52 14Z',INK); v.end()
v.save('aerion')
