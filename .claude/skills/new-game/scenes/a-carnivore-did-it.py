import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: paper grey-white, fox red-orange, mint and peach circles, salmon triangle, near-black ink
BG,PAPER,RED,MINT,PEACH,SALMON,INK,CORK,DCORK,WHITE='#ebe7e6','#fdf9f6','#d64734','#c4d69a','#e0ad97','#f0b8a8','#2a1f22','#c9a27a','#a9825a','#ffffff'
v=S(BG); random.seed(451594)
# a big salmon triangle with a halftone dot field, as on the box, low behind the panels
v.P('M200 1200L800 380 1400 1200Z',SALMON)
for y in range(440,1200,22):
    for x in range(200,1400,22):
        if abs(x-800) < (y-380)*0.73-10: v.C(x+(11 if (y//22)%2 else 0),y,3.2,'#e79d8a')
# small decorative circles like the box confetti
for x,y,r,c in [(80,120,40,MINT),(1520,160,34,PEACH),(330,360,14,RED),(1270,340,16,MINT),(60,860,18,PEACH),(1550,820,22,MINT),(1180,120,12,RED),(420,130,10,PEACH)]:
    v.C(x,y,r,c,f"stroke='{INK}' stroke-width='4'")
# suspect portrait circles with silhouettes, joined by red string, in the side columns
def portrait(x,y,r,fill,kind):
    v.C(x,y,r+10,PAPER,f"stroke='{INK}' stroke-width='5'"); v.C(x,y,r,fill)
    v.a(f"<clipPath id='p{x}{y}'><circle cx='{x}' cy='{y}' r='{r}'/></clipPath><g clip-path='url(#p{x}{y})' fill='{INK}'>")
    v.C(x,y+r*.95,r*.75,INK)  # shoulders
    if kind=='shark': v.P(f'M{x-r*.35} {y+r*.4}Q{x} {y-r*.7} {x+r*.35} {y+r*.4}ZM{x} {y-r*.62}L{x+r*.18} {y-r*.95} {x+r*.2} {y-r*.45}Z',INK)
    if kind=='horse': v.P(f'M{x-r*.2} {y+r*.4}L{x-r*.3} {y-r*.3}Q{x-r*.1} {y-r*.7} {x+r*.35} {y-r*.35}L{x+r*.4} {y-r*.1}H{x+r*.05}L{x+r*.2} {y+r*.4}Z',INK); v.P(f'M{x-r*.25} {y-r*.45}l-6 -26 18 16Z',INK)
    if kind=='bear': v.C(x,y-r*.1,r*.38,INK); v.C(x-r*.3,y-r*.42,r*.13,INK); v.C(x+r*.3,y-r*.42,r*.13,INK)
    if kind=='bird': v.C(x,y-r*.1,r*.3,INK); v.P(f'M{x+r*.25} {y-r*.15}L{x+r*.6} {y-r*.05} {x+r*.25} {y+r*.02}Z',INK); v.P(f'M{x-r*.1} {y-r*.38}L{x-r*.3} {y-r*.8}M{x} {y-r*.4}V{y-r*.85}M{x+r*.1} {y-r*.38}L{x+r*.3} {y-r*.8}','none',f"stroke='{INK}' stroke-width='5'")
    v.end()
pins=[(150,470,90,MINT,'shark'),(170,760,80,PEACH,'bear'),(1450,450,90,PEACH,'horse'),(1440,760,80,MINT,'bird')]
v.P(f'M150 470L170 760M1450 450L1440 760M170 760Q800 980 1440 760','none',f"stroke='{RED}' stroke-width='5'")
for x,y,r,f,k in pins: portrait(x,y,r,f,k); v.C(x,y-r-6,10,RED,f"stroke='{INK}' stroke-width='3'")
# paw prints walking up the bottom
def paw(x,y,s,rot):
    v.g(f"transform='translate({x} {y}) rotate({rot}) scale({s})' fill='{INK}'")
    v.a("<ellipse cx='0' cy='8' rx='14' ry='12'/>")
    for dx,dy in [(-16,-10),(-6,-18),(6,-18),(16,-10)]: v.a(f"<ellipse cx='{dx}' cy='{dy}' rx='5' ry='7'/>")
    v.end()
for k in range(6): paw(80+k*60 if k<3 else 1350+(k-3)*70, 1150-(k%3)*50, 1.2, 20 if k<3 else -20)
# a big magnifying glass in the bottom-right corner
v.P('M1420 1060L1560 1180','none',f"stroke='{INK}' stroke-width='26' stroke-linecap='round'")
v.C(1360,1010,90,MINT,f"stroke='{INK}' stroke-width='14'"); v.P('M1300 980a62 62 0 0 1 52 -42','none',f"stroke='{WHITE}' stroke-width='10' stroke-linecap='round'")
v.save('a-carnivore-did-it')
