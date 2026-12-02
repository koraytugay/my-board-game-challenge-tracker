import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
DEEP='#4b2189'
v=S(DEEP); random.seed(11)
for x,y,r in [(260,420,330),(1340,760,380),(760,1180,420)]: v.C(x,y,r,'#55258f')
# faint line icons like the box pattern
line="fill='none' stroke='#7a4ab8' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'"
icons=["<circle r='20'/><path d='M-17 -9q17 9 34 0M-18 8q18 9 36 0'/>","<path d='M8 -20a20 20 0 1 0 12 28a16 16 0 0 1-12-28Z'/>","<circle r='13'/><ellipse rx='28' ry='8' transform='rotate(-18)'/>","<path d='M0 -24C12 -12 12 8 8 16H-8C-12 8-12-12 0-24ZM-8 6l-9 14h9M8 6l9 14H8'/><circle cy='-6' r='4'/>","<path d='M-22 6l32-20 8 13-32 20ZM-4 8l-8 18M-4 8l10 18'/>","<rect x='-8' y='-8' width='16' height='16'/><path d='M-8 0H-14M8 0h6'/><rect x='-30' y='-9' width='16' height='18'/><rect x='14' y='-9' width='16' height='18'/>"]
k=0
for row in range(10):
    for col in range(13):
        x=col*128+(64 if row%2 else 0)+random.randrange(-12,12); y=row*128+40+random.randrange(-12,12)
        v.a(f"<g transform='translate({x} {y}) rotate({random.randrange(-25,25)})' {line}>{icons[(k*5+row)%6]}</g>"); k+=1
def star(x,y,r,f='#f6d6ff'): v.P(f'M{x} {y-r}Q{x} {y} {x+r} {y}Q{x} {y} {x} {y+r}Q{x} {y} {x-r} {y}Q{x} {y} {x} {y-r}Z',f)
for _ in range(90): v.C(random.randrange(1600),random.randrange(1200),random.choice([1.5,2,3]),'#e8c8ff')
for x,y,r in [(180,300,16),(1420,250,20),(300,700,12),(1310,520,14),(640,1000,11),(1010,900,14),(80,560,10),(1540,900,12)]: star(x,y,r)
n=0
def planet(x,y,r,base,band,shade,ring=None,spots=False):
    global n; n+=1
    if ring: v.P(f'M{x-r*1.7} {y}A{r*1.7} {r*.45} 0 0 1 {x+r*1.7} {y}','none',f"stroke='{ring}' stroke-width='{r*.12}' transform='rotate(-18 {x} {y})'")
    v.C(x,y,r,base); v.a(f"<clipPath id='p{n}'><circle cx='{x}' cy='{y}' r='{r}'/></clipPath><g clip-path='url(#p{n})'>")
    if spots:
        for dx,dy,s in [(-.4,-.2,.22),(.3,.35,.3),(.35,-.45,.14),(-.2,.55,.16)]: v.C(x+r*dx,y+r*dy,r*s,band)
    else:
        for dy,h in [(-.55,.16),(-.12,.26),(.42,.14)]:
            v.P(f'M{x-r} {y+r*dy}Q{x-r*.3} {y+r*(dy-.28)} {x+r} {y+r*(dy+.05)}V{y+r*(dy+.05+h)}Q{x-r*.3} {y+r*(dy-.28+h)} {x-r} {y+r*(dy+h)}Z',band)
    v.P(f'M{x+r*.35} {y-r*1.1}A{r*1.15} {r*1.15} 0 0 1 {x-r*1.1} {y+r*.55}L{x-r*1.2} {y+r*1.2}H{x+r*1.2}V{y-r*1.2}Z',shade,"opacity='.45'")
    v.C(x-r*.45,y-r*.5,r*.14,'#ffffff',"opacity='.65'"); v.end()
    if ring: v.P(f'M{x-r*1.7} {y}A{r*1.7} {r*.45} 0 0 0 {x+r*1.7} {y}','none',f"stroke='{ring}' stroke-width='{r*.12}' transform='rotate(-18 {x} {y})'")
planet(70,620,150,'#6cbf3f','#c6e86a','#2c6e4a')
planet(1510,470,125,'#f08a3c','#f7c36a','#a83a5a',ring='#e9b6f5')
planet(215,905,62,'#2ea3df','#9fe0f7','#274a9a',spots=True)
planet(1370,860,48,'#e0509a','#f7a8d0','#7a2a8a')
planet(1540,1130,210,'#2ea3df','#8fd8f2','#2a3a9a')
planet(60,1160,230,'#e0509a','#f59ac8','#6a2490',ring='#f7c36a')
planet(560,1175,125,'#f08a3c','#f9cf7a','#b0425a',spots=True)
planet(840,1230,175,'#6cbf3f','#bde465','#2a6a55')
planet(1130,1150,82,'#9a6ad8','#d4b4f5','#4a2480',ring='#9fe0f7')
planet(335,1060,30,'#d9d2ee','#b3a8d4','#6a5a95',spots=True)
# a rocket on its way
v.g("transform='translate(1485 700) rotate(32) scale(1.1)' stroke='#2a0c4f' stroke-width='4' stroke-linejoin='round'")
v.P('M-16 52C-14 90 0 105 0 122C0 105 14 90 16 52Z','#f7c36a'); v.P('M-26 20L-52 62 -22 52ZM26 20L52 62 22 52Z','#e0509a')
v.P('M0 -78C34 -48 34 20 24 54H-24C-34 20 -34 -48 0 -78Z','#ffffff'); v.C(0,-18,14,'#2ea3df'); v.end()
v.save('point-galaxy')
