import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
INK,PLUM,DPL,CRIM,DCR,SKY,CLOUD,OCH,DOCH,SKIN='#2a181c','#703743','#57333c','#8a2b3a','#5e2130','#fae49d','#fdf3c8','#cfa04e','#b38654','#d9936a'
v=S(SKY); random.seed(36)
v.C(1000,720,330,'#fbe9ab'); v.C(1000,720,210,'#fcefbc')
def cloud(x,y,w):
    v.P(f'M{x} {y}q{w*.2} -26 {w*.45} -14q{w*.15} -22 {w*.32} -2q{w*.2} -4 {w*.23} 16q{-w*.25} 12 {-w*.5} 2q{-w*.25} 14 {-w*.5} -2Z',CLOUD)
for c in [(330,520,300),(880,560,260),(1180,430,230),(480,640,200),(1080,660,320)]: cloud(*c)
v.P('M0 760C180 700 330 640 520 700S820 780 1000 720 1320 650 1600 700V1200H0Z','#d9b268')
v.P('M0 830C260 760 520 850 760 820S1180 740 1600 800V1200H0Z',DOCH)
def pine(x,y,h,f):
    v.P(f'M{x} {y-h}L{x+h*.28:.0f} {y}H{x-h*.28:.0f}Z',f)
for x in range(300,820,17): pine(x,800+random.randrange(-12,30)+(x-300)*.04,random.randrange(24,50),'#7c6a3a')
def house(x,y,w,h):
    v.R(x,y-h,w,h,'#8a5a4a'); v.P(f'M{x-7} {y-h}L{x+w/2} {y-h-w*.38:.0f} {x+w+7} {y-h}Z',DPL); v.R(x+w*.4,y-h*.65,w*.2,h*.32,INK)
for a in [(900,905,58,36),(955,918,70,34),(1100,915,62,40),(1160,900,48,32),(850,925,46,28)]: house(*a)
v.R(1038,815,46,102,'#9a6a52'); v.P('M1032 815L1061 784 1090 815Z',DPL); v.R(1052,832,18,26,INK,"rx='9'"); v.P('M1061 784v-24M1052 770h18','none',f"stroke='{DPL}' stroke-width='4'")
for x in range(790,1260,23): pine(x,935+random.randrange(-6,14),random.randrange(20,38),'#6b5a34')
v.P('M0 960C300 900 600 990 900 950S1350 900 1600 940V1200H0Z',OCH)
for i in range(70):
    x,y=random.randrange(420,1600),random.randrange(975,1090); v.P(f'M{x} {y}q14 -5 30 0','none',f"stroke='{DOCH}' stroke-width='4' stroke-linecap='round'")
v.P('M0 930C180 960 330 1050 560 1085S900 1100 1100 1150 1400 1120 1600 1070V1200H0Z',PLUM)
v.P('M0 1120C250 1090 480 1160 760 1155S1200 1190 1600 1140V1200H0Z',DPL)
def rock(x,y,s):
    v.P(f'M{x-40*s} {y}L{x-26*s} {y-24*s} {x+8*s} {y-30*s} {x+40*s} {y-8*s} {x+46*s} {y}Z','#8c7078'); v.P(f'M{x+8*s} {y-30*s}L{x+40*s} {y-8*s} {x+46*s} {y}H{x+4*s}Z',DPL)
for a in [(560,1180,1.4),(660,1165,.8),(980,1190,1),(1120,1180,1.7),(1230,1195,.9),(430,1140,.9)]: rock(*a)
def tuft(x,y,s,f):
    for dx,dy in [(-22,-26),(-10,-44),(4,-50),(17,-38),(27,-20)]:
        v.P(f'M{x} {y}Q{x+dx*.3*s} {y+dy*.7*s} {x+dx*s} {y+dy*s}Q{x+dx*.7*s} {y+dy*.4*s} {x+9*s} {y}Z',f)
for i in range(34): tuft(random.randrange(0,1600),random.randrange(1100,1200),random.uniform(.6,1.2),random.choice([DPL,'#9a5668',CRIM]))
def trunk(x,y,s,flip=1):
    v.g(f"transform='translate({x} {y}) scale({s*flip} {s})'")
    v.P('M-70 0C-24 -90 -36 -300 -44 -460C-50 -580 -46 -700 -70 -830L40 -830C26 -720 34 -620 50 -540C100 -600 170 -640 280 -650L290 -615C190 -590 100 -540 58 -430C42 -300 38 -110 96 0Z',DPL)
    v.P('M-16 -40C6 -200 -20 -330 -14 -520M24 -90C14 -230 30 -300 16 -420M-30 -600C-20 -660 -34 -700 -26 -760','none',"stroke='#8c5a62' stroke-width='6' stroke-linecap='round'")
    v.end()
trunk(60,1110,1.05); trunk(1560,1100,1.0,-1)
def leaves(cx,cy,rx,ry,n,f):
    for i in range(n):
        a=random.uniform(0,6.283); k=random.random()**.5; x=cx+rx*k*math.cos(a); y=cy+ry*k*math.sin(a)
        v.a(f"<ellipse cx='{x:.0f}' cy='{y:.0f}' rx='{random.randrange(16,28)}' ry='{random.randrange(8,14)}' fill='{f}' transform='rotate({random.randrange(180)} {x:.0f} {y:.0f})'/>")
for cx,cy,rx,ry in [(40,250,330,190),(1600,240,300,180),(-20,470,170,120),(1620,450,150,130),(350,120,260,90),(1280,110,250,90)]:
    v.a(f"<ellipse cx='{cx}' cy='{cy}' rx='{rx*.8:.0f}' ry='{ry*.75:.0f}' fill='{DCR}'/>")
    leaves(cx,cy,rx,ry,int(rx*ry/420),DCR); leaves(cx,cy-18,rx*.85,ry*.75,int(rx*ry/700),CRIM); leaves(cx,cy-40,rx*.6,ry*.5,int(rx*ry/1800),'#a8404a')
def maquis(x,y,s,coat,trousers,flip=1,woman=False,raise_=False):
    v.g(f"transform='translate({x} {y}) scale({s*flip} {s})' stroke='{INK}' stroke-width='4' stroke-linejoin='round'")
    if raise_: v.P('M-18 -176L-58 -232 -62 -290 -44 -292 -36 -240 6 -196Z',coat); v.C(-54,-304,13,SKIN)
    v.P('M-22 -80L-50 -4H-22L0 -62 22 -40 20 -2H48L50 -58 24 -92Z',trousers)
    v.P('M-54 -12h34v16h-42q-2 -10 8 -16ZM20 -12h30q14 4 14 16H20Z','#6a3b34')
    v.P('M-30 -184Q0 -200 30 -182L36 -118 28 -76H-26L-32 -126Z',coat)
    v.R(-27,-92,54,12,INK)
    if woman: v.P('M-26 -226C-42 -196 -34 -176 -14 -178L24 -180C40 -196 34 -220 24 -232Z',INK)
    v.C(4,-214,26,SKIN)
    v.P('M-24 -224Q-18 -252 10 -248Q34 -244 34 -230L50 -224Q20 -216 -24 -224Z','#8c7a6a' if not woman else DCR)
    v.C(16,-213,3.4,INK,"stroke='none'"); v.P('M12 -198h14','none')
    # rifle held across the body
    v.P('M-52 -112L-16 -140 8 -128 -4 -116 -44 -92Z','#8a5a34'); v.P('M0 -140L108 -166 112 -154 6 -124Z','#3a3038'); v.P('M70 -156l6 24 12 -3 -5 -25Z','#3a3038')
    v.P('M-26 -172Q-40 -128 -8 -118L36 -134 40 -150 -6 -140 -4 -170Z',coat); v.C(42,-144,10,SKIN)
    v.end()
maquis(212,1075,1.02,'#4a4258','#3a2a34',1,False)
maquis(130,1105,1.12,'#7d7488','#4a2c38',1,True,True)
maquis(62,1150,1.2,'#5e3340','#33222c',1,False)
maquis(1480,1125,1.18,'#6b4a44','#3a2a34',-1,False)
for x,y,s in [(230,1105,1.4),(40,1190,1.9),(300,1180,1),(1385,1150,1.2),(1565,1185,2),(1450,1195,1.3)]: tuft(x,y,s,CRIM); tuft(x+34,y+8,s*.8,DPL)
for cx,cy,rx,ry in [(335,455,105,62),(1265,470,105,62)]:
    v.a(f"<ellipse cx='{cx}' cy='{cy}' rx='{rx*.7:.0f}' ry='{ry*.65:.0f}' fill='{DCR}'/>")
    leaves(cx,cy,rx,ry,34,DCR); leaves(cx,cy-12,rx*.75,ry*.65,18,CRIM); leaves(cx,cy-26,rx*.5,ry*.4,7,'#a8404a')
for x,y in [(380,380),(420,520),(1260,560),(1215,760),(330,700),(1330,880)]: leaves(x,y,10,6,1,CRIM)
v.save('resist')
