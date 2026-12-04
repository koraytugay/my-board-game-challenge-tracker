import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Base game box palette: misty spring green, sun shafts, deep greens, bark browns, fox orange, berry red
MIST,MIST2,SHAFT,LEAF,LEAF2,DLEAF,BARK,DBARK,FOX,CREAM,BERRY,INK='#cfe0a8','#bcd492','#f4f6d8','#8fae5a','#6f9a3a','#2f4a1e','#6a5a44','#4a3e2e','#d8742a','#faf6ea','#b8223a','#2a2a1c'
v=S(MIST); random.seed(391163)
# soft distant trunks across the back, then sun shafts
for x in range(60,1600,110): v.R(x,0,30,1200,MIST2)
for x0,x1 in [(300,520),(900,1120)]: v.P(f'M{x0} 0H{x0+120}L{x1+160} 1200H{x1}Z',SHAFT,"opacity='.35'")
# big trunks in the side columns
for x,w in [(40,90),(190,50),(1380,60),(1500,100)]: v.R(x,0,w,1200,BARK); v.R(x+w*.6,0,w*.15,1200,DBARK)
# hanging leaves at the top corners
def leaf(x,y,rot,s,c):
    v.g(f"transform='translate({x} {y}) rotate({rot}) scale({s})'"); v.P('M0 0Q30 -30 90 0Q30 30 0 0Z',c); v.P('M0 0H86','none',f"stroke='{DLEAF}' stroke-width='3'"); v.end()
for x,y,r in [(1300,40,30),(1360,90,70),(1440,60,110),(1520,120,140),(240,60,150),(170,120,110),(90,80,60)]: leaf(x,y,r,1.2,LEAF2)
# the forest floor with ferns
v.P('M0 1040Q400 1000 800 1030T1600 1020V1200H0Z',LEAF2); v.P('M0 1110Q500 1080 1000 1110T1600 1100V1200H0Z',DLEAF)
def fern(x,y,h,ang):
    v.g(f"transform='translate({x} {y}) rotate({ang})'"); v.P(f'M0 0V{-h}','none',f"stroke='{DLEAF}' stroke-width='5'")
    for k in range(1,8):
        yy=-h*k/8; l=40*(1-k/9)
        v.P(f'M0 {yy:.0f}q{l*.6:.0f} -10 {l:.0f} -18q{-l*.4:.0f} 14 {-l:.0f} 18Z',LEAF); v.P(f'M0 {yy:.0f}q{-l*.6:.0f} -10 {-l:.0f} -18q{l*.4:.0f} 14 {l:.0f} 18Z',LEAF)
    v.end()
for x,h,a in [(100,260,-14),(250,200,10),(1350,240,-8),(1500,280,12)]: fern(x,1120,h,a)
# a fox sitting on the left, berries on the right
def fox(x,y):
    v.g(f"transform='translate({x} {y})' stroke='{INK}' stroke-width='4' stroke-linejoin='round'")
    v.P('M30 36Q110 36 110 -30Q96 20 34 14Z',FOX); v.P('M-40 40Q-50 -40 0 -60Q50 -40 40 40Z',FOX); v.P('M-20 40Q0 -10 20 40Z',CREAM)
    v.P('M-36 -96L-30 -140 -8 -110ZM36 -96L30 -140 8 -110Z',FOX); v.P('M-40 -90Q0 -130 40 -90L0 -50Z',FOX); v.P('M-20 -76L0 -50 20 -76Q0 -66 -20 -76Z',CREAM)
    v.C(-14,-88,4,INK); v.C(14,-88,4,INK); v.C(0,-52,5,INK)
    v.end()
fox(180,1060)
for x,y in [(1420,1010),(1450,990),(1440,1030),(1470,1015)]: v.C(x,y,13,BERRY,f"stroke='{INK}' stroke-width='3'")
# a butterfly at the top left
v.g("transform='translate(130 300)'"); v.P('M0 0Q-40 -40 -50 -10Q-40 10 0 0ZM0 0Q40 -40 50 -10Q40 10 0 0Z',FOX,f"stroke='{INK}' stroke-width='3'"); v.P('M0 0Q-30 30 -20 36Q-6 30 0 0ZM0 0Q30 30 20 36Q6 30 0 0Z','#e89a5a',f"stroke='{INK}' stroke-width='3'"); v.end()
v.save('forest-shuffle')
