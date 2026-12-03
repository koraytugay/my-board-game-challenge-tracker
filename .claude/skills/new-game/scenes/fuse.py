import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: ship navy, steel blue panels, orange wires and LED, red/yellow/green/blue/black dice
BG,PANEL,STEEL,LINE,ORA,LED,RED,YEL,GRN,BLU,BLK,WHITE='#141a36','#1e2850','#3a4a86','#26326a','#f26a21','#f7a531','#e2382b','#f2c230','#2f9a4f','#2e74d6','#26262c','#f4f6fb'
v=S(BG); random.seed(171273)
# circuit traces across the wall
TR=f"stroke='{LINE}' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'"
for i in range(26):
    x,y=random.randrange(0,1600),random.randrange(60,1100); pts=[(x,y)]
    for k in range(4):
        dx,dy=random.choice([(1,0),(0,1),(1,1),(-1,0),(0,-1)]); L=random.randrange(60,200); x+=dx*L; y+=dy*L; pts.append((x,y))
    v.P('M'+'L'.join(f'{a} {b}' for a,b in pts),'none',TR); v.C(pts[-1][0],pts[-1][1],9,LINE)
v.a(f"<ellipse cx='800' cy='330' rx='480' ry='160' fill='{BG}'/>")
# console panels at the sides and bottom
def panel(x,y,w,h): v.R(x,y,w,h,PANEL,f"rx='26' stroke='{STEEL}' stroke-width='8'")
panel(-40,420,300,500); panel(1340,420,300,500); panel(240,930,1120,320)
# a bomb card with die slots
def bomb(x,y,s,rot,slots,pts):
    v.g(f"transform='translate({x} {y}) rotate({rot}) scale({s})'")
    v.R(0,0,240,160,'#2b3566',f"rx='14' stroke='{WHITE}' stroke-width='5'")
    v.C(212,28,18,ORA); v.a(f"<text x='212' y='36' font-family='sans-serif' font-weight='700' font-size='24' text-anchor='middle' fill='{WHITE}'>{pts}</text>")
    for k,c in enumerate(slots): v.R(24+k*56,70,46,46,c,f"rx='8' stroke='{WHITE}' stroke-width='3'")
    v.end()
bomb(10,470,.95,-4,[RED,'none',YEL],2); bomb(20,700,.95,5,[BLU,GRN,'none'],3)
bomb(1360,480,.95,4,['none',RED,BLU],3); bomb(1355,710,.95,-5,[YEL,'none',BLK],4)
# dice: flat cube with a darker side, a number on top
def die(x,y,s,f,n,rot=0):
    d={RED:'#a8241b',YEL:'#b98d12',GRN:'#1f6a36',BLU:'#1e4f96',BLK:'#111114'}[f]
    v.g(f"transform='translate({x} {y}) rotate({rot}) scale({s})'")
    v.P('M0 0L40 -20 80 0 80 70 40 90 0 70Z',d); v.P('M0 0L40 -20 80 0 40 20Z',f); v.P('M0 0L40 20 40 90 0 70Z',f,"opacity='.85'")
    v.a(f"<text x='20' y='60' font-family='sans-serif' font-weight='700' font-size='34' text-anchor='middle' fill='{WHITE}' transform='skewY(26) translate(0 -20)'>{n}</text>")
    v.end()
# a stack of dice at each side and dice along the bottom console
for k,(f,n) in enumerate([(GRN,3),(RED,5),(BLU,2)]): die(150,1060-k*72,1.1,f,n)
for k,(f,n) in enumerate([(YEL,1),(BLK,6)]): die(1420,1060-k*72,1.1,f,n)
for x,f,n in [(330,RED,4),(450,YEL,6),(1070,BLU,1),(1190,GRN,5),(1310,BLK,3)]: die(x,1110,1.0,f,n)
# orange wires with sparks, arching between the bottom terminals
def spark(x,y,r):
    for a in range(0,360,45):
        t=math.radians(a); v.P(f'M{x} {y}L{x+r*math.cos(t):.0f} {y+r*math.sin(t):.0f}','none',f"stroke='{YEL}' stroke-width='5' stroke-linecap='round'")
    v.C(x,y,r*.35,WHITE)
for x0,x1 in [(560,700),(700,840),(840,980)]:
    v.P(f'M{x0} 1000C{x0} 900 {x1} 900 {x1} 1000','none',f"stroke='{ORA}' stroke-width='12' stroke-linecap='round'"); v.R(x0-22,996,44,20,STEEL,"rx='4'")
v.R(958,996,44,20,STEEL,"rx='4'"); spark(560,996,26); spark(1000,996,22)
# a small LED countdown in the bottom middle
v.R(640,1040,320,110,'#0a0d1c',f"rx='16' stroke='{STEEL}' stroke-width='8'")
v.a(f"<text x='800' y='1124' font-family='monospace' font-weight='700' font-size='84' text-anchor='middle' fill='{LED}'>09:58</text>")
v.save('fuse')
