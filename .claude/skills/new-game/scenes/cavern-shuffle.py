import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: pale/mid/dark stone greys outlined in near-black, moss green, copper rivets
BG,PALE,MID,DARK,INK,MOSS,DMOSS,COPPER,WHITE='#d9d8d7','#e8e8e6','#c4c4c4','#9a9b9d','#282422','#9ad281','#5aa847','#e2a27a','#f6f6f4'
v=S(BG); random.seed(421233)
OUT=f"stroke='{INK}' stroke-width='5' stroke-linejoin='round'"
# outlined brick courses across the wall
for row,y in enumerate(range(0,1200,80)):
    for x in range(-((row%2)*90),1600,180):
        f=random.choice([PALE,PALE,MID,MID,DARK])
        v.R(x+6,y+6,168,68,f,f"rx='4' {OUT}")
        if random.random()<.35: v.P(f'M{x+30} {y+44}h{random.randrange(16,40)}','none',f"stroke='{INK}' stroke-width='4' stroke-linecap='round'")
# moss tufts on top of some bricks
def moss(x,y,w):
    n=int(w//26); d=f'M{x} {y}'+''.join(f'a13 13 0 0 1 26 0' for _ in range(n))+'Z'
    v.P(d,MOSS,f"stroke='{INK}' stroke-width='4'")
for x,y in [(40,166),(1390,246),(1250,566),(110,646),(1460,886),(260,406),(30,966),(1300,1046)]: moss(x,y,104)
# a big keyhole door low in the middle
v.P('M560 1200V900Q560 760 800 740Q1040 760 1040 900V1200Z',MID,OUT)
for k in range(1,4): v.P(f'M{560+k*120} 760V1200','none',f"stroke='{INK}' stroke-width='4'")
v.P('M800 900a34 34 0 0 1 18 63L832 1060H768L782 963A34 34 0 0 1 800 900Z',INK)
for x,y in [(600,920),(1000,920),(600,1160),(1000,1160)]: v.C(x,y,9,COPPER,f"stroke='{INK}' stroke-width='3'")
# round class badges in the side columns, like the box corners
def badge(x,y,kind):
    v.C(x,y,70,MID,OUT); v.C(x,y,54,WHITE,OUT)
    v.g(f"transform='translate({x} {y}) scale(2.6)' fill='{INK}'")
    if kind=='axe': v.a("<path d='M-1 -12h2v24h-2zM-8 -10q-6 6 0 12h7v-12zM8 -10q6 6 0 12h-7v-12z'/>")
    if kind=='shield': v.a("<path d='M0 -11l10 4v7q0 8 -10 12q-10 -4 -10 -12v-7z'/>")
    if kind=='arrow': v.a("<path d='M0 11l-9 -20 9 5 9 -5z'/>")
    if kind=='dagger': v.a("<path d='M-10 10l2 2 3 -3 2 2 2 -2 -2 -2 12 -14 -1 -3 -3 1 -14 12 -2 -2 -2 2 2 2z'/>")
    v.end()
badge(130,330,'axe'); badge(1470,330,'shield'); badge(130,860,'arrow'); badge(1470,860,'dagger')
v.save('cavern-shuffle')
