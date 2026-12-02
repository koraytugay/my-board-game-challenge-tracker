import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
SUN,GOLD,OCH,BROWN,PLUM,TEAL,BLUE,NAVY,BRIGHT='#f6d968','#e9b93e','#d08a2a','#a6602a','#8a5f78','#2c7a78','#227ca4','#274f73','#2f9bd6'
v=S('#f6db6e')
# sun and flat rays
for i in range(18):
    a=math.radians(180+i*10); b=math.radians(185+i*10)
    v.P(f'M800 640L{800+1500*math.cos(a):.0f} {640+1500*math.sin(a):.0f} {800+1500*math.cos(b):.0f} {640+1500*math.sin(b):.0f}Z','#f9e48c')
v.C(800,640,300,'#fae9a0'); v.C(800,640,200,'#fcf0b8')
for x,y,s in [(170,300,1),(1470,420,.75)]:
    v.g(f"transform='translate({x} {y}) scale({s})' fill='#fdf3c8'"); v.R(-110,0,220,40,'#fdf3c8',"rx='20'"); v.C(-30,4,36,'#fdf3c8'); v.C(32,-2,46,'#fdf3c8'); v.end()
# far hills, mountains
v.P('M0 640C220 540 420 650 660 620S1060 560 1260 600 1500 540 1600 560V1200H0Z','#e8b65a')
v.P('M1080 760L1240 470 1310 560 1420 360 1640 760Z',PLUM); v.P('M1420 360L1482 473 1448 458 1425 495 1395 450 1362 465Z','#f4e6d0')
v.P('M1420 360L1640 760H1500Z','#6f4a64'); v.P('M1240 470L1310 560 1270 760H1190Z','#a67590')
v.P('M0 735C190 650 380 760 610 730S1010 690 1200 740 1460 700 1600 730V1200H0Z','#d99a3c')
v.P('M0 830C250 760 450 880 760 840S1240 790 1600 850V1200H0Z','#f1c64a')
for k in range(5):
    v.P(f'M0 {865+k*24}C250 {795+k*24} 450 {915+k*24} 760 {875+k*24}S1240 {825+k*24} 1600 {885+k*24}','none',f"stroke='#e3ac36' stroke-width='4'")
def pine(x,y,s,f):
    v.g(f"transform='translate({x} {y}) scale({s})'"); v.R(-4,-34,8,34,BROWN); v.P('M0 -190C20 -140 34 -90 34 -34H-34C-34 -90 -20 -140 0 -190Z',f)
    v.P('M0 -170V-34M0 -110L16 -130M0 -85L-18 -108M0 -62L20 -82','none',"stroke='#fdf3c8' stroke-width='2' opacity='.6'"); v.end()
for x,y,s,f in [(60,800,1.5,TEAL),(135,825,1.1,NAVY),(205,790,.85,'#5f9a7a'),(275,812,.65,TEAL),(1330,800,.6,TEAL),(1385,815,.85,NAVY),(560,760,.45,'#5f9a7a'),(600,768,.35,TEAL),(990,745,.45,TEAL),(1565,880,1.2,TEAL)]: pine(x,y,s,f)
# the striped river
top='M0 975C240 925 470 1040 780 1000S1280 935 1600 995'
v.P(top+'V1200H0Z',NAVY)
v.a("<clipPath id='r'><path d='"+top+"V1200H0Z'/></clipPath><g clip-path='url(#r)'>")
random.seed(7); x=-20
while x<1640:
    w=random.choice([8,14,22,34]); v.P(f'M{x} 900C{x+30} 1000 {x-30} 1100 {x+10} 1220H{x+10+w}C{x-30+w} 1100 {x+30+w} 1000 {x+w} 900Z',random.choice([BLUE,TEAL,'#3a5f8a',GOLD,'#6f5775',BRIGHT])); x+=w+random.choice([10,18,30])
v.end()
v.P(top,'none',"stroke='#fdf3c8' stroke-width='6'")
def bush(x,y,r,f,line):
    v.P(f'M{x-r} {y}A{r} {r} 0 0 1 {x+r} {y}Z',f)
    for a in range(-150,-20,26):
        t=math.radians(a); v.P(f'M{x} {y}Q{x+r*.3*math.cos(t):.0f} {y-r*.6} {x+r*.85*math.cos(t):.0f} {y+r*.85*math.sin(t):.0f}','none',f"stroke='{line}' stroke-width='3'")
bush(90,1215,190,TEAL,'#a8d8c8'); bush(330,1210,95,BLUE,'#bfe4f2'); bush(690,1215,80,PLUM,'#f0c8d8'); bush(900,1220,120,TEAL,'#a8d8c8'); bush(1490,1215,170,NAVY,'#9cc4ea')
# the lion resting on the right bank
v.g("transform='translate(1470 830)'")
v.P('M-95 140C-175 130 -180 40 -140 10','none',f"stroke='{BROWN}' stroke-width='12' stroke-linecap='round'")
v.P('M-140 18C-175 -10 -150 -55 -128 -70C-135 -40 -105 -28 -112 2Z',GOLD,f"stroke='{BROWN}' stroke-width='4'")
v.P('M-100 160C-110 60 100 60 110 160Z',BROWN)
v.C(0,0,120,BROWN); v.C(0,0,104,'none',"stroke='#f4d155' stroke-width='26' stroke-dasharray='7 8.07'"); v.C(0,0,92,BLUE)
for r in (74,56): v.P(f'M{-r} 10C{-r} {-r} {r*.4} {-r*1.1} {r} {-r*.2}','none',"stroke='#63c4ee' stroke-width='4' stroke-linecap='round'")
for sx in (-1,1): v.C(34*sx,-30,17,'#f4d155'); v.C(34*sx,-30,8,'#d9542f')
v.P('M-42 -12L-18 -22 0 -6 18 -22 42 -12C40 30 18 50 0 50S-40 30 -42 -12Z','#f4d155')
v.P('M-28 0q10 9 20 0M8 0q10 9 20 0M-10 19H10L0 29ZM0 29v8m-12 0q6 8 12 0q6 8 12 0M-18 28l-44-6M-18 34l-42 6M18 28l44-6M18 34l42 6','none',"stroke='#3a2a30' stroke-width='3' stroke-linecap='round'")
for x in (-70,34): v.R(x,142,52,26,'#f6e8c8',f"rx='13' stroke='{BROWN}' stroke-width='3'")
v.end()
v.save('harmonies')
