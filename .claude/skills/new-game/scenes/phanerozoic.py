import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: warm paper, greens into teal, sky blue, bark brown, stone grey
PAPER,SPECK,G1,G2,G3,TEAL,SKY,BARK,STONE,INK='#ece8e0','#e0dbd0','#7fb56a','#4f9a5a','#2f7a4c','#3a8c8c','#a8d0ec','#5a4232','#a8a296','#2c3a30'
v=S(PAPER); random.seed(414864)
for i in range(260): v.C(random.randrange(1600),random.randrange(1200),random.choice([2,3,4]),SPECK)
# a pale sky window behind the hills, low
v.P('M0 820Q400 700 800 740T1600 700V1200H0Z',SKY,"opacity='.45'")
# rolling hills
v.P('M0 900Q300 820 600 880T1200 860T1600 840V1200H0Z',G1); v.P('M0 1000Q400 930 800 990T1600 960V1200H0Z',G2); v.P('M0 1100Q500 1050 1000 1100T1600 1080V1200H0Z',G3)
# a tree in each side column: trunk plus round crowns
def tree(x,y,s):
    v.P(f'M{x-18*s} {y}L{x-10*s} {y-260*s}H{x+10*s}L{x+18*s} {y}Z',BARK)
    for dx,dy,r,c in [(0,-330,110,G2),(-90,-260,80,G3),(90,-260,80,G3),(-50,-380,70,G1),(60,-390,70,G1)]: v.C(x+dx*s,y+dy*s,r*s,c)
tree(150,920,1.0); tree(1460,900,.9)
# a bird soaring at the top left
v.P('M40 160q40 -40 80 0q40 -40 80 0q-40 -10 -80 10q-40 -20 -80 -10Z',BARK)
# a small turtle by the water at bottom left
v.C(1480,1130,40,'#8a7a5a',f"stroke='{INK}' stroke-width='3'"); v.C(1530,1126,14,'#8a7a5a',f"stroke='{INK}' stroke-width='3'")
v.save('phanerozoic')
