import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: blood-orange sky with a yellow burst, dark brown silhouettes, cream, sky-blue flying cards
RED,ORA,GLOW,SUN,BROWN,DBROWN,CREAM,BLUE,DBLUE='#e8452c','#f06a34','#f4a55a','#f2d97c','#4a2418','#2a1410','#efe2c4','#6fc8f0','#3a8fc0'
v=S(RED); random.seed(429861)
# the burst behind the gunslinger: flat rings, centred low
for r,c in [(620,ORA),(440,GLOW),(260,SUN)]: v.C(800,900,r,c)
# rays from the burst
for k in range(18):
    a=math.pi*k/9; v.P(f'M800 900L{800+1400*math.cos(a-.05):.0f} {900+1400*math.sin(a-.05):.0f}L{800+1400*math.cos(a+.05):.0f} {900+1400*math.sin(a+.05):.0f}Z',ORA,"opacity='.35'")
# a western street in silhouette along the bottom
def building(x,w,h,sign=False):
    v.P(f'M{x} 1200V{1200-h}H{x+w*.15}V{1200-h-40}H{x+w*.85}V{1200-h}H{x+w}V1200Z',DBROWN)
    for k in range(2): v.R(x+w*.2+k*w*.38,1200-h+50,w*.22,60,'#6a3a20')
    if sign: v.R(x+w*.1,1200-h-30,w*.8,24,BROWN)
building(0,260,360,True); building(240,200,280); building(1140,220,300,True); building(1340,260,380)
v.R(0,1150,1600,50,DBROWN)
# cacti and a windmill in the side columns
def cactus(x,y,h):
    v.R(x-14,y-h,28,h,BROWN,"rx='14'"); v.R(x-50,y-h*.7,22,h*.35,BROWN,"rx='11'"); v.R(x-50,y-h*.45,50,20,BROWN,"rx='10'")
    v.R(x+28,y-h*.8,22,h*.3,BROWN,"rx='11'"); v.R(x,y-h*.55,50,20,BROWN,"rx='10'")
cactus(330,860,200); cactus(1270,880,180)
# flying sky-blue cards, slanted, in the side columns
def card(x,y,rot,s=1):
    v.g(f"transform='translate({x} {y}) rotate({rot}) scale({s})'")
    v.R(-34,-48,68,96,BLUE,f"rx='6' stroke='{DBLUE}' stroke-width='4'"); v.P('M0 -26c8 10 16 14 16 22a8 8 0 0 1-13 6l3 10h-12l3-10a8 8 0 0 1-13-6c0-8 8-12 16-22Z','#e8f7ff')
    v.end()
for x,y,r,s in [(110,260,-30,1),(240,430,20,.8),(80,620,45,1.1),(1490,250,30,1),(1380,450,-20,.8),(1520,640,-50,1.1),(300,160,10,.7),(1300,150,-10,.7)]: card(x,y,r,s)
# a dropped cowboy hat
v.P('M1440 1100Q1500 1060 1560 1100Q1580 1112 1540 1116H1460Q1420 1112 1440 1100ZM1470 1100Q1470 1050 1500 1046Q1530 1050 1530 1100Z',DBROWN)
v.save('ace-of-spades')
