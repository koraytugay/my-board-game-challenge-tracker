import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
INK,DK,CRIM,SKY,RED,COR,PEACH,CREAM,TEAL,DTEAL,CYAN='#21030f','#3d0518','#620724','#7a0d2e','#c3404a','#e19380','#f3d4b4','#faf6e7','#388c93','#14414c','#5ecfcf'
v=S(CRIM); random.seed(7)
# light from the mothership's eye
for pts,f in [('600 0H1000L1330 900H270','#721030'),('670 0H930L1160 900H440','#8e1c3c'),('730 0H870L1010 900H590','#a62f45'),('770 0H830L890 900H710','#bb4650')]:
    v.P(f'M{pts}Z',f)
for _ in range(60): v.C(random.randrange(1600),random.randrange(200,760),random.choice([1.5,2,3]),COR)
# the mothership, hanging over everything
v.P('M0 0H1600V190C1480 210 1420 170 1330 175S1150 150 1040 165 880 120 800 118 660 165 560 165 380 150 270 175 120 210 0 190Z',DK)
v.P('M0 0H1600V100C1400 130 1200 70 1000 90S600 60 400 92 150 120 0 100Z',INK)
def claw(d,w,f=DK): v.P(d,'none',f"stroke='{f}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round'")
for sx,tx in [(1,0),(-1,1600)]:
    v.g(f"transform='translate({tx} 0) scale({sx} 1)'")
    claw('M90 150C130 280 250 290 235 420',30); claw('M235 420l-34 52',14); claw('M205 330l56 24',10)
    claw('M20 170C10 320 110 390 70 520',24); claw('M70 520l34 46',11); claw('M45 330l-45 30',9)
    claw('M290 160C340 240 430 230 440 320',18); claw('M440 320l-18 42',9); claw('M470 150C500 190 540 185 545 232',12)
    for x,y,r in [(110,150,16),(250,135,11),(390,120,8)]: v.C(x,y,r,RED); v.C(x,y,r*.4,PEACH)
    v.end()
v.P('M740 118L800 205 860 118Z',DK); v.P('M770 128L800 180 830 128Z',RED); v.P('M787 135L800 160 813 135Z',PEACH)
def alien(x,y,s,f=INK):
    v.g(f"transform='translate({x} {y}) scale({s})'")
    v.P('M0 -20C26 -20 38 -4 36 8L62 -6 52 30 34 26 26 52 14 24H-14L-26 52 -34 26 -52 30 -62 -6 -36 8C-38 -4 -26 -20 0 -20Z',f)
    v.C(0,4,10,RED); v.C(0,4,4,PEACH); v.P('M-3 26V150H3V26Z','#d4606a',"opacity='.55'"); v.end()
for x,y,s in [(330,500,.8),(205,640,1.1),(1290,440,.65),(1420,590,1),(1500,360,.75),(390,720,.55),(1190,700,.5)]: alien(x,y,s)
# the city
def towers(base,f,lo,hi,step,win=None):
    x=-20
    while x<1620:
        w=random.randrange(34,70); d=abs(x+w/2-800)/800; h=random.randrange(lo,hi)*(.4+.75*d)
        v.R(x,base-h,w,h+260,f)
        if random.random()<.4: v.R(x+w/2-3,base-h-26,6,28,f)
        if win:
            for wy in range(int(base-h+14),int(base),30):
                if random.random()<.45: v.R(x+9,wy,w-18,6,win)
        x+=w+step
towers(850,'#6d3f55',90,250,4)
towers(900,'#2f6770',70,230,14,'#5aa6a8')
towers(950,DTEAL,40,150,20,TEAL)
def jet(x,y,s,flip=1,tilt=14):
    v.g(f"transform='translate({x} {y}) scale({s*flip} {s}) rotate({tilt})' stroke='{INK}' stroke-width='4' stroke-linejoin='round'")
    for yy in (-12,22): v.P(f'M-110 {yy-9}L-230 {yy}L-110 {yy+9}Z','#f0873c',"stroke='none'"); v.P(f'M-110 {yy-5}L-170 {yy}L-110 {yy+5}Z','#fbe08a',"stroke='none'")
    v.P('M-30 0L-95 -78H-62L40 -8Z','#7d2f45')
    v.P('M-115 -20L40 -24 150 4 40 28 -115 30Z','#b4505a'); v.P('M-115 8L150 4 40 28 -115 30Z','#7d2f45')
    v.P('M-20 8L-110 92H-68L66 18Z','#b4505a')
    v.P('M-100 -20L-122 -66H-92L-52 -22Z','#b4505a')
    v.P('M36 -23Q72 -34 100 -9L40 -7Z',CYAN); v.end()
jet(135,745,1.05,1,-8); jet(1470,790,.95,-1,-12)
# the command room
v.P('M0 975C260 950 520 985 800 985S1340 950 1600 975V1200H0Z',DK)
def console(x,y,w,h):
    v.R(x,y,w,h,INK,"rx='10'"); v.R(x+10,y+10,w-20,h-34,DTEAL,"rx='4'")
    pts=' L'.join(f'{x+16+i*(w-32)/6:.0f} {y+18+random.random()*(h-52):.0f}' for i in range(7))
    v.P('M'+pts,'none',f"stroke='{CYAN}' stroke-width='4'")
    for i in range(int((w-20)/22)): v.R(x+12+i*22,y+h-17,12,7,random.choice([CYAN,TEAL,TEAL,'#f0b43c',RED]))
for a in [(-30,1030,180,110),(165,1000,150,100),(335,1045,170,105),(520,1015,130,90),(950,1015,130,90),(1095,1045,170,105),(1285,1000,150,100),(1450,1030,180,110)]: console(*a)
v.C(800,1070,86,'none',f"stroke='{CYAN}' stroke-width='5' opacity='.8'"); v.C(800,1070,46,'none',f"stroke='{CYAN}' stroke-width='4' opacity='.8'")
v.P('M660 1070H730M870 1070H940M800 940V1000M800 1140V1180','none',f"stroke='{CYAN}' stroke-width='4' opacity='.8'")
def operator(x,y,s,flip=1,point=False):
    v.g(f"transform='translate({x} {y}) scale({s*flip} {s})' fill='{INK}' stroke='{CYAN}' stroke-width='3.5' stroke-linejoin='round'")
    if point: v.P('M20 -80L74 -150 82 -208 100 -204 100 -140 52 -50Z',INK)
    v.P('M-92 90C-88 -20 -58 -68 -24 -76L-18 -98H18L24 -76C58 -68 88 -20 92 90Z',INK)
    v.C(0,-130,42,INK)
    v.P('M-44 -128C-46 -194 46 -194 44 -128','none',f"stroke='{CYAN}' stroke-width='7'")
    v.R(32,-146,20,36,TEAL,"rx='8'"); v.P('M42 -110Q42 -86 14 -90','none')
    v.end()
operator(105,1130,1.15,1); operator(1495,1140,1.2,-1); operator(1255,1185,.85,-1); operator(800,1165,.8,1,True)
v.save('under-falling-skies')
