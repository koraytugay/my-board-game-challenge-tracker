import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: cherry pink sky, deeper pink line art, loop-line green, navy, cream, red accents
SKY,LINE,GREEN,DGREEN,NAVY,CREAM,RED,WHITE,BLOSSOM='#f48895','#c95468','#51a85a','#3d8a46','#2b2a5a','#fffdf6','#e04a5f','#ffffff','#fbc3cb'
v=S(SKY); random.seed(380165)
L=f"stroke='{LINE}' stroke-width='6' stroke-linejoin='round' stroke-linecap='round'"
# Mount Fuji behind the middle, low and flat so the title area stays calm
v.P('M420 900L760 600H840L1180 900Z','#f6a0ab'); v.P('M720 636L760 600H840L880 636L850 660 820 640 790 664 760 642Z',CREAM)
def pagoda(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' fill='none' {L}")
    for k in range(5):
        w=120-k*16; yy=-k*90
        v.P(f'M{-w*.5} {yy}V{yy-60}H{w*.5}V{yy}','none'); v.P(f'M{-w} {yy-56}Q0 {yy-90} {w} {yy-56}','none')
    v.P('M0 -450V-560','none'); v.a("<circle cx='0' cy='-500' r='8'/>")
    v.end()
def tower(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' fill='none' {L}")
    v.P('M-110 0L-24 -420H24L110 0M-70 -200H70M-40 -330H40M-24 -420V-470H24V-420M0 -470V-600','none')
    for k in range(4): v.P(f'M{-92+k*12} {-60-k*45}L{92-k*12} {-105-k*45}M{92-k*12} {-60-k*45}L{-92+k*12} {-105-k*45}','none',"stroke-width='3'")
    v.end()
pagoda(150,900,1.0); tower(1440,900,1.0)
# cherry trees in the side columns
def cherry(x,y,r):
    v.R(x-8,y-r*1.2,16,r*1.2,'#6a4a3a')
    for dx,dy,rr in [(0,-1.6,.9),(-.7,-1.3,.6),(.7,-1.3,.6),(0,-2.2,.55)]: v.C(x+dx*r,y+dy*r,rr*r,BLOSSOM,f"stroke='{LINE}' stroke-width='4'")
for x,r in [(330,60),(40,46),(1250,58),(1570,44)]: cherry(x,900,r)
# falling petals in the side columns
for i in range(30):
    x=random.choice([random.randrange(20,330),random.randrange(1270,1590)]); y=random.randrange(120,820)
    v.a(f"<ellipse cx='{x}' cy='{y}' rx='9' ry='5' fill='{BLOSSOM}' transform='rotate({random.randrange(0,180)} {x} {y})'/>")
# street, then the elevated green loop line with its train
v.R(0,900,1600,300,CREAM); v.R(0,900,1600,12,NAVY)
v.R(0,1010,1600,40,GREEN); v.R(0,1050,1600,10,NAVY)
for x in range(30,1600,140): v.R(x,1060,24,140,'#e9e2cf',f"stroke='{NAVY}' stroke-width='4'")
def train(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' stroke='{NAVY}' stroke-width='6' stroke-linejoin='round'")
    v.P('M-420 0V-150Q-420 -180 -390 -180H330Q400 -180 420 -110V0Z','#d9dde3')
    v.R(-420,-60,840,26,GREEN); v.P('M330 -180Q400 -180 420 -110V0H330Z',NAVY)
    for k in range(5): v.R(-390+k*135,-160,100,80,WHITE)
    v.end()
train(800,1010,.95)
v.save('next-station-tokyo')
