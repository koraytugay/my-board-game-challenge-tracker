import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
INK,N,PL,CR,YEL,RED='#1f1b33','#4f5998','#382a4a','#f4eed8','#f2c53d','#a12f38'
v=S(N); random.seed(21)
for _ in range(110): v.C(random.randrange(1600),random.randrange(0,720),random.choice([1.4,2,2.6]),'#dfe0f4')
v.C(1190,420,150,'#6a73b0'); v.C(1190,420,112,CR)
for x,y,r in [(1155,390,20),(1225,455,28),(1215,380,11)]: v.C(x,y,r,'#e0d8bc')
v.R(1090,455,230,18,N,"rx='9'"); v.R(1180,476,150,12,N,"rx='6'")
v.P('M0 760C200 660 420 770 640 730S1040 640 1260 720 1500 680 1600 700V1200H0Z','#434a86')
v.P('M0 850C240 780 480 880 800 850S1300 780 1600 830V1200H0Z','#353a6c')
for x in range(0,1620,30):
    d=abs(x-800)/800; y=850-d*30+random.randrange(-8,14); s=.5+d*.5+random.random()*.25
    v.P(f'M{x} {y-70*s:.0f}L{x+22*s:.0f} {y}H{x-22*s:.0f}Z','#2c305c')
def house(x,y,w,h):
    v.R(x,y-h,w,h,'#2a2748'); v.P(f'M{x-12} {y-h}L{x+w/2} {y-h-w*.7:.0f} {x+w+12} {y-h}Z',INK); v.R(x+w*.38,y-h*.72,w*.24,h*.36,YEL)
for x,y,w,h in [(520,900,66,54),(600,915,84,48),(930,905,70,60),(1016,920,90,46),(440,925,58,44)]: house(x,y,w,h)
v.R(720,820,44,100,'#2a2748'); v.P('M708 820L742 730 776 820Z',INK); v.R(734,845,16,26,YEL)
v.P('M0 945C260 880 500 1000 820 985S1320 900 1600 950V1200H0Z','#292647')
v.P('M0 1085C300 1030 560 1140 860 1120S1340 1060 1600 1095V1200H0Z',INK)
def tree(x,y,s,flip=1):
    v.g(f"transform='translate({x} {y}) scale({s*flip} {s})'")
    v.P('M-62 0C-20 -60 -26 -200 -40 -330C-52 -440 -20 -520 -30 -640L34 -640C24 -520 52 -420 36 -310C26 -200 30 -70 84 0Z',PL)
    for d,w in [('M-20 -330C40 -380 100 -370 150 -450C170 -480 210 -490 235 -480',24),('M-30 -450C-90 -500 -100 -560 -170 -590',22),('M0 -560C50 -610 60 -650 120 -690',18),('M130 -430l75 22M165 -470l8 -66M-110 -540l-66 4M-130 -570l-4 -62M82 -650l60 4',9),('M-24 -200C-80 -230 -90 -270 -140 -275',17)]:
        v.P(d,'none',f"stroke='{PL}' stroke-width='{w}' stroke-linecap='round'")
    v.P('M-14 -60C8 -180 -14 -260 -6 -420M22 -100C14 -180 28 -240 14 -300M-8 -470C4 -520 -10 -560 0 -610','none',"stroke='#8a86c0' stroke-width='5' stroke-linecap='round'")
    v.a(f"<ellipse cx='2' cy='-262' rx='11' ry='17' fill='{INK}'/>"); v.end()
tree(70,1085,1.35); tree(1535,1095,1.3,-1)
# the bonfire
v.C(240,1090,125,'#3a2f52'); v.C(240,1100,80,'#523456')
v.g("transform='translate(240 1135) scale(.8)'")
v.P('M-62 0C-80 -52 -36 -70 -32 -118C-6 -96 -12 -70 4 -60C8 -108 44 -124 32 -170C86 -126 84 -66 62 -44C80 -46 86 -62 86 -72C108 -32 84 -4 60 0Z',RED)
v.P('M-34 0C-46 -36 -14 -50 -12 -82C14 -58 6 -44 20 -36C24 -64 42 -78 40 -102C68 -68 60 -22 36 0Z','#e8822a')
v.P('M-12 0C-20 -22 4 -30 6 -50C26 -28 30 -12 18 0Z',YEL)
v.R(-72,-4,152,16,'#4a2f2a',"rx='8' transform='rotate(8)'"); v.R(-76,-4,152,16,'#5c3b30',"rx='8' transform='rotate(-9)'"); v.end()
def witch(x,y,s,dress,flip=1,lantern=False):
    v.g(f"transform='translate({x} {y}) scale({s*flip} {s})' stroke='{INK}' stroke-width='4' stroke-linejoin='round'")
    v.P('M-70 80C-50 10 -40 -60 -24 -92H28C46 -50 52 20 78 80Z',dress)
    v.P('M-10 -88L-20 80H16L14 -88Z',CR)
    v.P('M20 -72C54 -66 66 -46 100 -66L106 -48C72 -22 44 -36 24 -42Z',dress)
    if lantern:
        v.P('M104 -56v22','none'); v.R(90,-36,30,38,YEL,"rx='8'")
    else:
        v.R(84,-80,40,30,'#8a5a3a',"rx='3' transform='rotate(-14 104 -65)'")
    v.C(2,-120,32,'#f0cfae'); v.P('M-30 -130C-44 -90 -34 -70 -16 -72C-22 -96 -14 -118 -4 -132Z','#6a3f34')
    v.a(f"<ellipse cx='2' cy='-142' rx='62' ry='13' fill='{PL}'/>"); v.P('M-30 -144C-22 -180 -10 -210 -46 -232C0 -232 22 -190 34 -144Z',PL); v.P('M-29 -148Q2 -138 33 -149L36 -140Q2 -128 -31 -139Z',RED)
    v.C(18,-118,4,INK,"stroke='none'"); v.end()
witch(85,1060,1.2,'#5c4a7a'); witch(1495,1060,1.3,'#7a2f45',-1,True); witch(1245,1105,.95,'#3f5470',-1)
# a black cat watching
v.g(f"transform='translate(1340 1135)' fill='{INK}' stroke='#8a86c0' stroke-width='3'")
v.P('M34 40C86 40 92 -10 66 -30','none',"stroke='#1f1b33' stroke-width='13' stroke-linecap='round'")
v.P('M-36 44C-40 0 -22 -26 0 -26S40 0 36 44Z',INK); v.P('M-28 -42L-26 -82 -8 -66H10L28 -82 30 -42C26 -16 -24 -16 -28 -42Z',INK)
for dx in (-10,12): v.a(f"<ellipse cx='{dx}' cy='-44' rx='5' ry='7' fill='{YEL}' stroke='none'/>")
v.end()
for _ in range(34): v.C(random.randrange(170,320),random.randrange(780,1000),random.choice([2,3,4]),random.choice([YEL,'#e8822a']))
# bats
for x,y,s in [(300,330,1),(390,270,.65),(1440,230,.8)]:
    v.P(f'M{x} {y}q{18*s} {-22*s} {52*s} {-10*s}q{-14*s} {4*s} {-16*s} {20*s}q{-10*s} {-12*s} {-22*s} 0q{-4*s} {10*s} {-14*s} {12*s}q{-10*s} {-2*s} {-14*s} {-12*s}q{-12*s} {-12*s} {-22*s} 0q{-2*s} {-16*s} {-16*s} {-20*s}q{34*s} {-12*s} {52*s} {10*s}Z',INK)
v.save('witchcraft')
