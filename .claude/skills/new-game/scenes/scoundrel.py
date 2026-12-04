import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Playmat palette: dark leather browns and tan lines; firelight orange; card cream; suit black and red
BG,STONE,DSTONE,MORT,TAN,FIRE,FLAME,CREAM,BLACK,RED='#2d1509','#4a2a18','#3c1d0e','#24100a','#c88a4a','#e07a2a','#f6c04a','#f4e6cf','#1c120c','#b8322e'
v=S(BG); random.seed(191095)
# stone block wall across the picture
for row,y in enumerate(range(0,900,70)):
    for x in range(-((row%2)*70),1600,140):
        v.R(x+4,y+4,132,62,STONE if random.random()>.25 else DSTONE,"rx='6'")
# an archway into darkness in the middle (low, below the title)
v.P('M560 900V640C560 500 1040 500 1040 640V900Z',MORT,f"stroke='{TAN}' stroke-width='6'")
# torches in both side columns with a warm glow (flat rings, no gradient)
def torch(x,y):
    for r,o in [(130,'.08'),(90,'.12'),(56,'.18')]: v.C(x,y-40,r,FIRE,f"opacity='{o}'")
    v.P(f'M{x-14} {y}L{x-8} {y+90}H{x+8}L{x+14} {y}Z','#6a3a1e',f"stroke='{BLACK}' stroke-width='4'")
    v.R(x-22,y-6,44,14,'#5a5048',f"stroke='{BLACK}' stroke-width='4'")
    v.P(f'M{x} {y-80}C{x+30} {y-40} {x+24} {y-8} {x} {y-8}C{x-24} {y-8} {x-30} {y-40} {x} {y-80}Z',FIRE)
    v.P(f'M{x} {y-50}C{x+14} {y-30} {x+12} {y-12} {x} {y-12}C{x-12} {y-12} {x-14} {y-30} {x} {y-50}Z',FLAME)
torch(130,520); torch(1470,520)
# floor
v.R(0,900,1600,300,'#3a1e10'); v.R(0,900,1600,10,MORT)
for i in range(40):
    x,y=random.randrange(0,1600),random.randrange(930,1190); v.P(f'M{x} {y}h{random.randrange(20,60)}','none',f"stroke='{MORT}' stroke-width='4' stroke-linecap='round'")
# playing cards on the floor: monsters, a weapon, a potion
def suit(kind,x,y,s,c):
    if kind=='spade': v.P(f'M{x} {y-14*s}C{x+18*s} {y} {x+14*s} {y+12*s} {x} {y+6*s}C{x-14*s} {y+12*s} {x-18*s} {y} {x} {y-14*s}ZM{x} {y+4*s}L{x+6*s} {y+16*s}H{x-6*s}Z',c)
    if kind=='heart': v.P(f'M{x} {y+14*s}C{x-20*s} {y} {x-14*s} {y-14*s} {x} {y-6*s}C{x+14*s} {y-14*s} {x+20*s} {y} {x} {y+14*s}Z',c)
    if kind=='diamond': v.P(f'M{x} {y-16*s}L{x+12*s} {y} {x} {y+16*s} {x-12*s} {y}Z',c)
    if kind=='club':
        for dx,dy in [(0,-7),(-7,3),(7,3)]: v.C(x+dx*s,y+dy*s,6*s,c)
        v.P(f'M{x} {y}L{x+5*s} {y+15*s}H{x-5*s}Z',c)
def card(x,y,rot,rank,kind):
    c=RED if kind in ('heart','diamond') else BLACK
    v.g(f"transform='translate({x} {y}) rotate({rot})'")
    v.R(-60,-84,120,168,CREAM,f"rx='10' stroke='{BLACK}' stroke-width='4'")
    v.a(f"<text x='-40' y='-50' font-family='Georgia,serif' font-weight='700' font-size='30' text-anchor='middle' fill='{c}'>{rank}</text>")
    suit(kind,0,6,2.6,c)
    v.end()
card(120,1060,-12,'K','spade'); card(250,1110,8,'7','heart'); card(1350,1100,-6,'5','diamond'); card(1490,1050,14,'A','club')
# a dagger lying on the floor, like the mat's weapon icon
def dagger(x,y,rot):
    v.g(f"transform='translate({x} {y}) rotate({rot})' stroke='{BLACK}' stroke-width='4' stroke-linejoin='round'")
    v.P('M0 -110L12 -20H-12Z','#c9c2b4'); v.R(-34,-22,68,14,TAN,"rx='4'"); v.R(-8,-8,16,50,'#6a3a1e'); v.C(0,50,10,TAN)
    v.end()
dagger(400,1080,70)
# a skull in the right column, the mat's dungeon marker
def skull(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})'")
    v.P('M0 -60C-40 -60 -60 -34 -60 -6C-60 14 -48 28 -34 34V56H34V34C48 28 60 14 60 -6C60 -34 40 -60 0 -60Z',TAN)
    v.P('M-34 -10L-12 -2L-16 14H-36ZM34 -10L12 -2L16 14H36Z',BG)
    for dx in (-16,0,16): v.R(dx-4,36,8,20,BG)
    v.end()
skull(1530,830,.7)
v.save('scoundrel')
