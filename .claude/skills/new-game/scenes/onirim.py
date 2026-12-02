import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
INK='#0d0b1c'
v=S('#2a2660'); random.seed(12)
for x,y,r,c in [(800,380,520,'#302c6e'),(800,360,330,'#38357e'),(120,300,260,'#432a6a'),(1500,420,300,'#243f7a')]: v.C(x,y,r,c)
def swirl(d,c,w): v.P(d,'none',f"stroke='{c}' stroke-width='{w}' stroke-linecap='round'")
for i in range(26):
    x=random.randrange(-100,1600); y=random.randrange(0,800)
    swirl(f'M{x} {y}q{random.randrange(60,170)} {random.randrange(-70,70)} {random.randrange(180,330)} {random.randrange(-30,30)}',random.choice(['#3b3787','#46338a','#2f4a90']),random.randrange(8,20))
# the Nightmare's shadow hands reaching in from the top corners
for flip,x in [(1,-20),(-1,1620)]:
    v.g(f"transform='translate({x} 0) scale({flip} 1)'")
    v.P('M0 130C90 150 150 230 205 300C235 330 285 330 325 372C285 362 250 370 235 362C262 392 270 425 300 460C255 435 232 405 205 392C215 428 205 465 220 505C185 462 178 420 158 385C110 340 60 330 0 330Z','#17122e')
    v.end()
# crescent moon
v.C(1455,470,62,'#f1f3ff'); v.C(1482,453,54,'#2d3a78')
for _ in range(60):
    x,y=random.randrange(1600),random.randrange(0,760); r=random.choice([3,4,6])
    v.P(f'M{x} {y-r*2}Q{x} {y} {x+r*2} {y}Q{x} {y} {x} {y+r*2}Q{x} {y} {x-r*2} {y}Q{x} {y} {x} {y-r*2}Z','#8fd3f2')
# labyrinth blocks (the box's crayon-blue maze)
def block(x,y,w,h,top,side,face):
    s=f"stroke='{INK}' stroke-width='5' stroke-linejoin='round'"
    v.P(f'M{x} {y}L{x+34} {y-30}H{x+w+34}L{x+w} {y}Z',top,s); v.P(f'M{x+w} {y}L{x+w+34} {y-30}V{y+h-30}L{x+w} {y+h}Z',side,s); v.R(x,y,w,h,face,s)
for x,y,w,h in [(-20,760,150,90),(190,800,110,70),(1290,790,120,80),(1470,745,160,110),(420,860,170,50),(1010,865,190,48),(700,890,150,40)]:
    block(x,y,w,h,'#8fd3f2','#2474b1','#4a9bd4')
def maze(y0,f,l):
    v.R(0,y0,1600,1200-y0,f)
    for y in range(y0+26,1200,58):
        x=random.randrange(-60,20)
        while x<1600:
            w=random.randrange(70,190); v.P(f'M{x} {y}H{x+w}v{random.choice([-30,30])}h{random.randrange(24,60)}','none',f"stroke='{l}' stroke-width='13' stroke-linejoin='miter' fill='none'") if False else v.P(f'M{x} {y}H{x+w}v{random.choice([-28,28])}h38','none',f"stroke='{l}' stroke-width='13'")
            x+=w+90
maze(900,'#1c1a48','#2f4f9a')
def door(x,y,s,f,hi):
    v.g(f"transform='translate({x} {y}) scale({s})' stroke='{INK}' stroke-width='6' stroke-linejoin='round'")
    v.P('M-96 0V-190A96 96 0 0 1 96 -190V0Z','#6f66a8'); v.P('M-70 0V-188A70 70 0 0 1 70 -188V0Z',f)
    v.P('M-44 -14V-186A44 44 0 0 1 44 -186V-14Z','none',f"stroke='{hi}' stroke-width='5'"); v.P('M0 -232V-14','none',f"stroke='{hi}' stroke-width='5'")
    v.C(36,-100,11,'#f2c94c'); v.R(-116,0,232,22,'#4a4488'); v.end()
door(115,1085,1.35,'#c22f3f','#f08a8a'); door(1480,1085,1.35,'#2474b1','#8fd3f2'); door(335,990,.78,'#3f8f55','#a8dc9a'); door(1265,990,.78,'#8a5a34','#d9ae7a')
def key(x,y,s,rot):
    v.g(f"transform='translate({x} {y}) rotate({rot}) scale({s})' fill='none' stroke='#f2c94c' stroke-width='10' stroke-linecap='round'")
    v.C(0,0,24,'none'); v.P('M24 0H105M82 0v24M103 0v30','none'); v.end()
key(120,620,.95,-24); key(1420,640,.85,200); key(620,1120,1.1,12); key(970,1150,.9,-160)
# watching eyes in the dark
for x,y,s in [(485,1050,1),(1110,1075,.8)]:
    for dx in (-26,26):
        v.P(f'M{x+dx-18*s} {y}Q{x+dx} {y-16*s} {x+dx+18*s} {y}Q{x+dx} {y+14*s} {x+dx-18*s} {y}Z','#f2c94c'); v.C(x+dx,y,4*s,INK)
v.save('onirim')
