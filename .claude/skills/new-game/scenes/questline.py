import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: sunset sky, misty sage hills, autumn ochre and orange trees, dark pines, a dirt road, gold and red banners
SKY,SUN,HAZE,HILL,DHILL,PINE,DPINE,OCHRE,ORA,RED,ROAD,DROAD,INK,GOLD,CREAM='#e9c891','#f6dca6','#b9b98f','#8a937a','#717d65','#3f5240','#2c3b2e','#c99a3a','#e17d3d','#b8322e','#c9a874','#a8875a','#3a2a1e','#e0b04a','#f8f0dc'
v=S(SKY); random.seed(470190)
v.C(800,640,150,SUN)
# a distant castle on the far hill, behind the title area but small and pale
v.P('M0 640C300 560 520 600 800 560S1300 590 1600 620V1200H0Z',HAZE)
CAS='#a5a585'
v.R(750,560,100,70,CAS); v.R(734,536,30,94,CAS); v.R(836,536,30,94,CAS); v.R(785,520,30,50,CAS)
for x in (734,752,836,854): v.R(x,526,12,12,CAS)
for x in (785,803): v.R(x,510,12,12,CAS)
v.P('M0 760C260 680 560 720 800 690S1360 700 1600 740V1200H0Z',HILL)
# the road winding up from the bottom to the castle hill
v.P('M560 1200C640 1060 700 940 760 860S800 740 800 700C800 740 820 760 860 860S960 1060 1040 1200Z',ROAD)
v.P('M800 720C790 800 780 880 760 960','none',f"stroke='{DROAD}' stroke-width='4' stroke-dasharray='10 14'")
# autumn trees and pines in the side columns
def tree(x,y,r,c):
    v.R(x-8,y-r,16,r,'#5a4430'); v.C(x,y-r*1.3,r*.85,c); v.C(x-r*.5,y-r*1.0,r*.55,c); v.C(x+r*.5,y-r*1.05,r*.6,c)
def pine(x,y,h):
    v.R(x-7,y-30,14,30,'#4a3626')
    for k in range(4): w=h*.32-k*h*.06; yy=y-30-k*h*.2; v.P(f'M{x-w:.0f} {yy:.0f}L{x} {yy-h*.32:.0f} {x+w:.0f} {yy:.0f}Z',PINE if k%2 else DPINE)
for x,h in [(40,420),(1560,440),(330,300),(1270,320)]: pine(x,900,h)
for x,y,r,c in [(160,980,110,ORA),(1440,990,120,OCHRE),(420,1010,80,OCHRE),(1180,1020,84,ORA),(60,1120,90,OCHRE),(1560,1130,96,RED)]: tree(x,y,r,c)
v.P('M0 1000C200 960 420 1000 560 1040V1200H0Z',DHILL); v.P('M1600 1000C1400 960 1180 1000 1040 1040V1200H1600Z',DHILL)
# a signpost by the road, left column
def signpost(x,y):
    v.R(x-8,y-260,16,260,'#6a4a30',f"stroke='{INK}' stroke-width='4'")
    v.P(f'M{x} {y-240}H{x+150}L{x+176} {y-216} {x+150} {y-192}H{x}Z',CREAM,f"stroke='{INK}' stroke-width='4' stroke-linejoin='round'")
    v.P(f'M{x} {y-180}H{x-140}L{x-166} {y-156} {x-140} {y-132}H{x}Z',GOLD,f"stroke='{INK}' stroke-width='4' stroke-linejoin='round'")
signpost(230,1180)
# hanging banners in the right column
def banner(x,y,c):
    v.R(x-50,y,100,8,INK); v.P(f'M{x-42} {y+8}V{y+170}L{x} {y+140} {x+42} {y+170}V{y+8}Z',c,f"stroke='{INK}' stroke-width='4' stroke-linejoin='round'")
    v.P(f'M{x} {y+50}l10 22 24 2 -18 16 6 24 -22 -12 -22 12 6 -24 -18 -16 24 -2Z',GOLD)
banner(1400,330,RED); banner(1520,380,'#3f5a7a')
# leaves drifting
for i in range(24):
    x=random.choice([random.randrange(20,400),random.randrange(1200,1580)]); y=random.randrange(200,860)
    v.a(f"<ellipse cx='{x}' cy='{y}' rx='10' ry='5' fill='{random.choice([ORA,OCHRE,RED])}' transform='rotate({random.randrange(0,180)} {x} {y})'/>")
v.save('questline')
