import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: sky blue with white line-art landmarks, hot pink, sunshine yellow, deep navy
SKY,LINE,PINK,YEL,NAVY,WHITE,BLUE,GREEN='#82d0f6','#ffffff','#e71576','#feed01','#28235d','#ffffff','#3a7fd5','#2e9a5a'
v=S(SKY); random.seed(353545)
W=f"stroke='{LINE}' stroke-width='6' stroke-linejoin='round' stroke-linecap='round'"
# white line-art skyline (outlines only), outer columns get the big landmarks
def bigben(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' fill='none' {W}")
    v.P('M-40 0V-420H40V0M-40 -300H40M-48 -420H48L40 -470H-40ZM-40 -470L0 -560 40 -470M0 -560V-600','none')
    v.a("<circle cx='0' cy='-360' r='26'/>"); v.P('M0 -360V-378M0 -360L12 -352','none')
    for yy in range(-280,-20,40): v.P(f'M-24 {yy}h16M8 {yy}h16','none')
    v.end()
def gherkin(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' fill='none' {W}")
    v.P('M-70 0C-90 -160 -60 -330 0 -380C60 -330 90 -160 70 0Z','none')
    for k in range(-3,4): v.P(f'M{k*20} 0Q{k*30} -200 0 -380','none',"stroke-width='3'")
    v.end()
def eye(x,y,r):
    v.a(f"<circle cx='{x}' cy='{y}' r='{r}' fill='none' {W}/>"); v.a(f"<circle cx='{x}' cy='{y}' r='{r*.2:.0f}' fill='none' {W}/>")
    for a in range(0,360,30):
        t=math.radians(a); v.P(f'M{x} {y}L{x+r*math.cos(t):.0f} {y+r*math.sin(t):.0f}','none',"stroke='#ffffff' stroke-width='3'"); v.C(f'{x+r*math.cos(t):.0f}',f'{y+r*math.sin(t):.0f}',9,SKY,"stroke='#ffffff' stroke-width='3'")
    v.P(f'M{x-50} {y+r+90}L{x} {y}L{x+50} {y+r+90}','none',W)
def block(x,y,w,h):
    v.a(f"<rect x='{x}' y='{y-h}' width='{w}' height='{h}' fill='none' {W}/>")
    for yy in range(y-h+24,y-10,34):
        for xx in range(x+14,x+w-14,30): v.R(xx,yy,14,16,'none',"stroke='#ffffff' stroke-width='3'")
for x,w,h in [(330,120,260),(470,90,200),(1100,110,240),(1230,90,300),(600,80,150),(920,90,170)]: block(x,900,w,h)
bigben(140,900,1.0); gherkin(1460,900,1.0); eye(380,620,110)
# balloon at top left, clear of the back link
v.C(300,400,44,PINK,f"stroke='{NAVY}' stroke-width='5'"); v.P('M270 430L286 470H314L330 430','none',f"stroke='{NAVY}' stroke-width='4'"); v.R(286,470,28,18,YEL,f"stroke='{NAVY}' stroke-width='4'")
# the platform: yellow band, navy edge, a pink-fronted train in the middle
v.R(0,900,1600,300,YEL); v.R(0,900,1600,14,NAVY)
for x in range(0,1600,80): v.R(x,940,40,12,'#f5d400')
def train(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' stroke='{NAVY}' stroke-width='6' stroke-linejoin='round'")
    v.P('M-420 0V-160Q-420 -200 -380 -200H300Q400 -200 420 -100V0Z',WHITE)
    v.P('M300 -200Q400 -200 420 -100V0H300Z',PINK); v.R(-420,-60,840,24,PINK)
    for k in range(5): v.R(-390+k*130,-170,100,80,'#cfeefc')
    v.C(360,-130,26,WHITE); v.a(f"<text x='360' y='-120' font-family='sans-serif' font-weight='800' font-size='30' text-anchor='middle' fill='{PINK}' stroke='none'>M</text>")
    v.end()
train(800,1150,1.0)
# commuters with umbrellas at both ends of the platform
def person(x,y,coat,umb=None):
    v.g(f"transform='translate({x} {y})' stroke='{NAVY}' stroke-width='5' stroke-linejoin='round'")
    v.R(-14,-70,28,70,coat,"rx='10'"); v.C(0,-88,16,'#f4c7a1'); v.P('M-10 0v30M10 0v30','none')
    if umb: v.P('M0 -110V-150M-50 -150Q0 -200 50 -150Z',umb)
    v.end()
for x,c,u in [(80,BLUE,PINK),(200,GREEN,None),(300,PINK,YEL),(1300,NAVY,None),(1420,PINK,BLUE),(1530,GREEN,YEL)]: person(x,1080,c,u)
v.save('next-station-london')
