import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: pale sky, lagoon teal, sand yellow, jungle greens, driftwood browns, pirate red eyes
SKY,SEA,DSEA,SAND,DSAND,JUNGLE,LEAF,DLEAF,TRUNK,DTRUNK,WOOD,INK,EYE,WHITE='#cfeee9','#5fb8b0','#3f948d','#eddf4a','#d4c23a','#35530b','#5f8a1e','#24400a','#8a6a3a','#5e4520','#7b5a2a','#241711','#e2382b','#ffffff'
v=S(SKY); random.seed(43570)
# clouds high in the side columns
def cloud(x,y,s): v.C(x,y,40*s,WHITE); v.C(x+44*s,y-14*s,50*s,WHITE); v.C(x+96*s,y,38*s,WHITE); v.R(x,y,96*s,38*s,WHITE)
cloud(40,180,1.0)
# the sea, a wrecked ship on the horizon
v.R(0,640,1600,260,SEA)
for i in range(30):
    x,y=random.randrange(0,1600),random.randrange(670,880); v.P(f'M{x} {y}q14 -7 28 0q14 7 28 0','none',f"stroke='{DSEA}' stroke-width='4' stroke-linecap='round'")
def wreck(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' stroke='{INK}' stroke-width='5' stroke-linejoin='round'")
    v.P('M-120 0L-100 -40H110L130 -10 90 10H-90Z',WOOD); v.P('M-20 -40L-30 -170M40 -40L60 -140','none'); v.P('M-30 -160L20 -150 10 -100Z',WHITE)
    v.end()
wreck(330,690,.75)
# the beach
v.P('M0 820C300 780 600 840 900 810S1400 760 1600 800V1200H0Z',SAND)
for i in range(70):
    x,y=random.randrange(0,1600),random.randrange(860,1180); v.C(x,y,3,DSAND)
# Friday's footprints wandering across the sand, under the panels
for k in range(9):
    x=420+k*90; y=1000+(-1)**k*22
    v.a(f"<ellipse cx='{x}' cy='{y}' rx='12' ry='20' fill='{DSAND}' transform='rotate(80 {x} {y})'/>")
# palms in the side columns
def palm(x,y,h,lean):
    tx,ty=x+lean,y-h
    v.P(f'M{x-14} {y}Q{x+lean*.4} {y-h*.5} {tx-6} {ty}H{tx+6}Q{x+lean*.4+18} {y-h*.5} {x+14} {y}Z',TRUNK,f"stroke='{DTRUNK}' stroke-width='4'")
    for a in (-160,-120,-70,-30,10,200):
        t=math.radians(a); ex,ey=tx+170*math.cos(t),ty+170*math.sin(t)+60
        v.P(f'M{tx} {ty}Q{(tx+ex)/2:.0f} {min(ty,ey)-60:.0f} {ex:.0f} {ey:.0f}Q{(tx+ex)/2:.0f} {min(ty,ey)-20:.0f} {tx} {ty}Z',LEAF,f"stroke='{DLEAF}' stroke-width='4'")
    for dx in (-14,10): v.C(tx+dx,ty+12,13,'#6a4a1a')
palm(120,960,560,70); palm(1490,980,500,-60)
# jungle bushes along the bottom corners with red pirate eyes
def bush(x,y,r): v.C(x,y,r,JUNGLE); v.C(x+r*.7,y+r*.2,r*.8,DLEAF); v.C(x-r*.7,y+r*.25,r*.75,'#2a4708')
for x,y,r in [(40,1160,140),(250,1190,110),(1560,1150,140),(1360,1190,110)]:
    bush(x,y,r)
for x,y in [(90,1090),(1500,1080),(260,1150)]:
    for dx in (-16,16): v.P(f'M{x+dx-10} {y}Q{x+dx} {y-10} {x+dx+10} {y}Q{x+dx} {y+6} {x+dx-10} {y}Z',EYE)
# Robinson's spear stuck in the sand by the left palm
v.P('M50 1040L30 740','none',f"stroke='{DTRUNK}' stroke-width='8' stroke-linecap='round'"); v.P('M30 740L20 700 42 732Z',INK)
v.save('friday')
