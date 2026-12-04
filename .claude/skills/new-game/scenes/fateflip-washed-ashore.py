import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Watercolour box palette as flat translucent washes: mist white, sea-glass teal, slate, sand, rust, peach sky
BG,TEAL,DTEAL,SLATE,SAND,RUST,PEACH,WOOD,INK='#e9f1ef','#7fbfb4','#357f75','#5d6f73','#dcd3bd','#b5643a','#f2c9a4','#7a5a40','#1f3438'
v=S(BG); random.seed(401493)
def wash(d,c,o): v.P(d,c,f"opacity='{o}'")
def blob(cx,cy,rx,ry,c,o,n=14):
    pts=[]
    for k in range(n):
        a=2*math.pi*k/n; r=1+random.uniform(-.12,.12)
        pts.append((cx+rx*r*math.cos(a),cy+ry*r*math.sin(a)))
    d='M'+' '.join(f'{x:.0f} {y:.0f}' for x,y in pts[:1])+''.join(f'Q{pts[k][0]:.0f} {pts[k][1]:.0f} {(pts[k][0]+pts[(k+1)%n][0])/2:.0f} {(pts[k][1]+pts[(k+1)%n][1])/2:.0f}' for k in range(n))+'Z'
    wash(d,c,o)
# sky washes: peach glow at the top left, teal mist at the top right
blob(240,200,320,200,PEACH,.45); blob(1380,260,300,220,TEAL,.25); blob(1250,150,200,120,PEACH,.3)
# the volcano in the right column, layered washes
wash('M1060 860L1360 300Q1400 270 1440 300L1600 560V860Z',SLATE,.35)
wash('M1160 860L1380 360Q1400 340 1420 360L1600 640V860Z',SLATE,.35)
wash('M1350 310Q1400 220 1460 250Q1520 200 1560 260Q1600 300 1560 330Q1480 300 1430 320Z','#ffffff',.8)
# sea and surf
wash('M0 760Q400 730 800 760T1600 750V1200H0Z',TEAL,.55)
wash('M0 860Q400 820 800 860T1600 850V1200H0Z',TEAL,.45)
for i in range(16):
    x=random.randrange(0,1600); y=random.randrange(800,960); v.P(f'M{x} {y}q30 -12 60 0','none',f"stroke='#ffffff' stroke-width='5' stroke-linecap='round' opacity='.8'")
# sand bar along the bottom
wash('M0 1010Q500 960 1000 1010T1600 1000V1200H0Z',SAND,.9)
wash('M0 1080Q600 1040 1200 1090T1600 1080V1200H0Z','#cfc3a6',.7)
# the broken ship in the left column, ink lines over a rust wash
def ship(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s}) rotate(-8)'")
    v.P('M-200 0L-170 70H170L220 -10Z',RUST,"opacity='.75'")
    v.P('M-200 0L-170 70H170L220 -10Z','none',f"stroke='{INK}' stroke-width='5' stroke-linejoin='round'")
    for k in range(5): v.P(f'M{-160+k*70} 20V60','none',f"stroke='{WOOD}' stroke-width='4'")
    v.P('M-40 0L-60 -330M80 -10L120 -240','none',f"stroke='{INK}' stroke-width='7' stroke-linecap='round'")
    v.P('M-56 -300L40 -260M-50 -220L60 -190M110 -220L160 -200','none',f"stroke='{INK}' stroke-width='4'")
    v.P('M-55 -290Q10 -250 -40 -200Z','#fbf8f0',f"opacity='.9' stroke='{INK}' stroke-width='3'")
    v.end()
ship(200,880,1.0)
# a few gulls in the left sky
for x,y in [(80,500),(140,470),(60,600)]: v.P(f'M{x-18} {y}q9 -10 18 0q9 -10 18 0','none',f"stroke='{INK}' stroke-width='4' stroke-linecap='round'")
# driftwood and a rope coil on the sand, side columns
v.P('M60 1120L330 1090','none',f"stroke='{WOOD}' stroke-width='16' stroke-linecap='round'")
for r in (18,30,42): v.C(1420,1120,r,'none',f"stroke='#a98a5a' stroke-width='7'")
v.save('fateflip-washed-ashore')
