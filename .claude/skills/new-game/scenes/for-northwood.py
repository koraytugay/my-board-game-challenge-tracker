import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: peach sky, autumn orange and marigold, olive hills, lion tan, dark brown lines
SKY,CLOUD,ORA,DORA,MARI,DMARI,OLIVE,DOLIVE,DDOL,TRUNK,TAN,DTAN,PINK,RED,INK,WHITE='#ffbf80','#ffd2a0','#f47b38','#d9602a','#f8a51c','#e08a12','#919330','#7f8f2c','#5f6a20','#8a5a3a','#f9c48a','#ee862c','#f2a4ac','#d8111d','#3b2a1a','#ffffff'
v=S(SKY); random.seed(334590)
def cloud(x,y,w):
    h=w*.32; v.a(f"<rect x='{x}' y='{y}' width='{w}' height='{h:.0f}' rx='{h/2:.0f}' fill='{CLOUD}'/>"); v.C(x+w*.38,y,h*.7,CLOUD); v.C(x+w*.62,y+h*.1,h*.55,CLOUD)
for c in [(120,260,240),(1250,250,260),(560,560,200),(980,600,180),(80,620,160),(1420,560,150)]: cloud(*c)
# far hills
v.P('M0 820C200 760 380 740 560 780S900 860 1100 800 1420 740 1600 780V1200H0Z','#a7a548')
def tree(x,y,s,f,df,trunk=True):
    v.g(f"transform='translate({x} {y}) scale({s})'")
    if trunk:
        v.P('M-14 0L-10 -170 -46 -230 -36 -236 -6 -196 -4 -260 6 -260 8 -200 40 -250 50 -244 12 -170 14 0Z',TRUNK)
    v.a(f"<ellipse cx='0' cy='-290' rx='120' ry='150' fill='{f}'/>")
    v.P('M0 -440A120 150 0 0 1 0 -140A80 130 0 0 0 0 -440Z',df)
    for dx,dy,r in [(-50,-330,1),(40,-260,1),(-30,-220,1),(60,-360,1),(-70,-270,1)]:
        v.a(f"<ellipse cx='{dx}' cy='{dy}' rx='14' ry='7' fill='{df}' transform='rotate(-30 {dx} {dy})'/>")
    v.end()
for x,s,f,df in [(300,.55,MARI,DMARI),(420,.45,ORA,DORA),(1180,.5,ORA,DORA),(1300,.6,MARI,DMARI),(760,.35,MARI,DMARI),(880,.3,ORA,DORA)]: tree(x,800,s,f,df)
v.P('M0 900C260 850 520 880 800 870S1300 840 1600 880V1200H0Z',OLIVE)
v.P('M0 1010C300 960 600 1000 900 990S1350 960 1600 990V1200H0Z',DOLIVE)
# big framing trees at the edges
tree(70,1000,1.5,ORA,DORA); tree(-30,760,1.0,MARI,DMARI,False); tree(1540,1010,1.45,MARI,DMARI); tree(1640,780,1.0,ORA,DORA,False)
# grass blades and red leaf sprigs
def blade(x,y,h,f): v.P(f'M{x} {y}Q{x+6} {y-h*.6} {x+18} {y-h}Q{x+10} {y-h*.5} {x+12} {y}Z',f)
for i in range(40): blade(random.randrange(0,1600),random.randrange(1000,1200),random.randrange(30,70),random.choice([DDOL,DOLIVE]))
def sprig(x,y,s,f):
    v.g(f"transform='translate({x} {y}) scale({s})'"); v.P('M0 0V-80',f,f"stroke='{f}' stroke-width='6'")
    for k,(dx,dy) in enumerate([(-22,-30),(22,-44),(-20,-60),(18,-74),(0,-92)]): v.a(f"<ellipse cx='{dx}' cy='{dy}' rx='16' ry='8' fill='{f}' transform='rotate({-30 if dx<0 else 30} {dx} {dy})'/>")
    v.end()
sprig(1380,1160,1.1,RED); sprig(1340,1170,.8,'#6a2a12'); sprig(260,1180,.9,RED)
# a small speech bubble
def bubble(x,y,w,flip=1):
    h=w*.55; v.a(f"<ellipse cx='{x}' cy='{y}' rx='{w/2}' ry='{h/2:.0f}' fill='{WHITE}'/>"); v.P(f'M{x+flip*w*.1:.0f} {y+h*.4:.0f}l{flip*w*.12:.0f} {h*.5:.0f} {flip*w*.12:.0f} {-h*.62:.0f}Z',WHITE)
    for k in (-1,0,1): v.C(x+k*w*.18,y,w*.05,INK)
# the lion ruler with his crown
def lion(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})'")
    v.a(f"<ellipse cx='0' cy='-60' rx='90' ry='80' fill='{DTAN}'/>")
    v.a(f"<ellipse cx='0' cy='-50' rx='66' ry='60' fill='{TAN}'/>")
    for a in range(0,360,30):
        r=math.radians(a); v.C(f'{math.cos(r)*82:.0f}',f'{-170+math.sin(r)*78:.0f}',30,DTAN)
    v.C(0,-170,74,TAN); v.C(-52,-232,16,DTAN); v.C(52,-232,16,DTAN)
    v.C(-28,-175,6,INK); v.C(28,-175,6,INK); v.P('M-12 -150q12 14 24 0q-12 -8 -24 0Z','#c98a5a'); v.P('M-10 -128q10 8 20 0','none',f"stroke='{INK}' stroke-width='3'")
    v.P('M-34 -236L-40 -276 -18 -258 0 -284 18 -258 40 -276 34 -236Z','#fcc93a')
    for dx in (-50,50): v.a(f"<ellipse cx='{dx}' cy='-6' rx='30' ry='22' fill='{DTAN}'/>"); v.C(dx,-4,11,PINK)
    v.end()
lion(200,1110,1.0)
# an owl on the right
def owl(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})'")
    v.a(f"<ellipse cx='0' cy='-90' rx='70' ry='90' fill='#9a6a42'/>"); v.a(f"<ellipse cx='0' cy='-70' rx='46' ry='60' fill='#e8c79a'/>")
    v.P('M-62 -170L-48 -210 -20 -176ZM62 -170L48 -210 20 -176Z','#9a6a42')
    for dx in (-26,26): v.C(dx,-140,24,WHITE); v.C(dx,-140,11,INK)
    v.P('M-8 -118L0 -104 8 -118Z',DMARI)
    for k in range(3): v.P(f'M{-24+k*24} -60q8 8 16 0','none',f"stroke='#b98a5a' stroke-width='4'")
    v.P('M-22 0l-8 10M0 0v12M22 0l8 10','none',f"stroke='{DMARI}' stroke-width='5' stroke-linecap='round'")
    v.end()
owl(1420,1140,1.0)
# a fox peeking from the bottom middle and a sparrow on the far hills
def fox(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})'")
    v.P('M-70 0C-80 -60 -60 -110 0 -110S80 -60 70 0Z',ORA)
    v.P('M-60 -80L-74 -150 -24 -108ZM60 -80L74 -150 24 -108Z',ORA); v.P('M-58 -96L-66 -134 -38 -108ZM58 -96L66 -134 38 -108Z',INK)
    v.P('M-70 0C-50 -50 -20 -50 0 -30C20 -50 50 -50 70 0Z',WHITE); v.C(0,-34,9,INK); v.C(-26,-66,7,INK); v.C(26,-66,7,INK)
    v.end()
fox(800,1210,1.1)
def sparrow(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})'"); v.a(f"<ellipse cx='0' cy='0' rx='30' ry='22' fill='#a8744a'/>"); v.C(24,-16,16,'#a8744a'); v.P('M38 -18l14 4 -14 4Z',DMARI); v.C(28,-20,3,INK); v.P('M-26 -4l-26 -10 6 18Z','#7a5232'); v.end()
sparrow(470,870,1); sparrow(1110,860,.9)
bubble(330,860,120); bubble(1270,880,110,-1)
v.save('for-northwood')
