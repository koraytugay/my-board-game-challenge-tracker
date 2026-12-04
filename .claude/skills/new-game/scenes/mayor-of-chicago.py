import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: night sky, soot black skyline, old brick reds, poster cream, campaign red, brass
NIGHT,SKY2,SOOT,BRICK,DBRICK,MORT,CREAM,RED,BRASS,BEAM='#2a2230','#3a2f3e','#1c1a1a','#8a524a','#6e3f39','#5a3530','#e9dfc8','#a8342a','#f2b134','#f3e6b0'
v=S(NIGHT); random.seed(413252)
v.R(0,300,1600,300,SKY2)
# searchlights sweeping the night sky, flat translucent wedges
v.P('M300 640L80 0H220Z',BEAM,"opacity='.14'"); v.P('M1300 640L1380 0H1520Z',BEAM,"opacity='.14'")
# an art deco skyline in soot black
for x,w,h in [(0,140,260),(130,90,380),(210,120,300),(320,100,220),(1180,110,240),(1280,90,400),(1360,140,300),(1490,110,250)]:
    v.R(x,640-h,w,h,SOOT)
    for yy in range(640-h+30,620,40):
        for xx in range(x+14,x+w-14,26):
            if random.random()<.3: v.R(xx,yy,10,14,BRASS,"opacity='.8'")
v.P('M1325 240L1325 200 1335 160 1345 200 1345 240Z',SOOT)
# the brick wall from y=640 down
v.R(0,640,1600,560,BRICK)
for row,y in enumerate(range(640,1200,34)):
    v.P(f'M0 {y}H1600','none',f"stroke='{MORT}' stroke-width='4'")
    for x in range((row%2)*45,1600,90): v.P(f'M{x} {y}v34','none',f"stroke='{MORT}' stroke-width='4'")
    for x in range((row%2)*45,1600,90):
        if random.random()<.12: v.R(x+4,y+4,82,26,DBRICK)
# torn campaign posters pasted in the side columns
def poster(x,y,w,h,rot,kind):
    v.g(f"transform='translate({x} {y}) rotate({rot})'")
    v.P(f'M{-w/2} {-h/2}H{w/2}V{h/2-20}L{w/2-30} {h/2}L{w/2-60} {h/2-14}L{w/2-90} {h/2}H{-w/2}Z',CREAM,f"stroke='{SOOT}' stroke-width='4'")
    if kind=='vote':
        v.a(f"<text x='0' y='{-h/2+70}' font-family='Oswald,Impact,sans-serif' font-weight='700' font-size='64' text-anchor='middle' fill='{RED}'>VOTE</text>")
        v.R(-w/2+20,-h/2+90,w-40,8,SOOT)
        for k in range(3): v.P(f'M{-40+k*40} {-h/2+140}l8 16 18 2 -13 12 4 18 -17 -9 -17 9 4 -18 -13 -12 18 -2Z',BRASS,f"stroke='{SOOT}' stroke-width='2'")
    else:
        v.C(0,-h/2+90,52,'#b8b0a0',f"stroke='{SOOT}' stroke-width='4'"); v.P(f'M-30 {-h/2+100}q30 26 60 0','none',f"stroke='{SOOT}' stroke-width='5'")
        v.R(-w/2+20,-h/2+164,w-40,10,RED); v.R(-w/2+20,-h/2+184,w-70,10,SOOT)
    v.end()
poster(150,860,220,300,-4,'vote'); poster(1450,870,220,300,5,'face'); poster(330,1060,180,220,6,'face'); poster(1270,1070,180,220,-6,'vote')
# a street lamp at each side
for x in (40,1560):
    v.R(x-6,700,12,500,SOOT); v.P(f'M{x-26} 700L{x-16} 660H{x+16}L{x+26} 700Z',SOOT); v.C(x,690,14,BRASS)
v.save('mayor-of-chicago')
