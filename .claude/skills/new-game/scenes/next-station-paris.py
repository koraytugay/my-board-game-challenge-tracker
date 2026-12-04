import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: lemon sky, sky-blue line art, Metro navy, mint platform, balloon red/white/blue, park greens
SKY,LINE,NAVY,MINT,DMINT,BLUE,RED,GREEN,DGREEN,WHITE='#f1efa0','#7cc8ee','#233a7a','#85c9b1','#5fae95','#25aced','#e4333f','#58b56a','#3c8f50','#ffffff'
v=S(SKY); random.seed(403116)
L=f"stroke='{LINE}' stroke-width='6' stroke-linejoin='round' stroke-linecap='round'"
def eiffel(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' fill='none' {L}")
    v.P('M-150 0C-90 -120 -40 -300 -14 -560H14C40 -300 90 -120 150 0','none')
    v.P('M-100 -100H100M-58 -260H58M-30 -420H30M-90 0Q0 -110 90 0','none')
    for k in range(-4,5): v.P(f'M{k*22} -100L{k*12} -260','none',"stroke-width='3'")
    v.P('M0 -560V-640','none')
    v.end()
def sacrecoeur(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' fill='none' {L}")
    v.P('M-160 0V-160H160V0M-120 -160V-230H120V-160','none')
    v.P('M-60 -230C-60 -330 60 -330 60 -230M0 -310V-370M-130 -230C-130 -280 -90 -280 -90 -230M90 -230C90 -280 130 -280 130 -230','none')
    for k in range(-3,4): v.P(f'M{k*40} 0V-100','none',"stroke-width='3'")
    v.end()
def arc(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' fill='none' {L}")
    v.P('M-120 0V-220H120V0H60V-80C60 -150 -60 -150 -60 -80V0Z','none'); v.P('M-130 -220H130M-130 -250H130V-220M-130 -250V-220','none')
    v.end()
def tree(x,y,r): v.R(x-6,y-r,12,r,'#8a6a44'); v.C(x,y-r*1.4,r*.9,GREEN); v.C(x+r*.3,y-r*1.6,r*.5,'#7cc47a')
sacrecoeur(230,900,1.0); eiffel(1420,900,1.0); arc(820,900,.8)
for x,y,r in [(60,900,60),(430,900,46),(1180,900,50),(1560,900,56),(600,900,34),(1040,900,38)]: tree(x,y,r)
# the striped balloon, top right but clear of the Sign in button
def balloon(x,y,r):
    v.a(f"<clipPath id='bl'><circle cx='{x}' cy='{y}' r='{r}'/></clipPath><g clip-path='url(#bl)'>")
    v.R(x-r,y-r,r*.66,2*r,NAVY); v.R(x-r*.34,y-r,r*.68,2*r,WHITE); v.R(x+r*.34,y-r,r*.66,2*r,RED); v.end()
    v.C(x,y,r,'none',f"stroke='{NAVY}' stroke-width='5'"); v.P(f'M{x-r*.6} {y+r*.8}L{x-14} {y+r+40}H{x+14}L{x+r*.6} {y+r*.8}','none',f"stroke='{NAVY}' stroke-width='4'"); v.R(x-16,y+r+40,32,24,'#e8b04a',f"stroke='{NAVY}' stroke-width='4'")
balloon(1190,370,46)
# the Seine: a stone quay, the river, a bridge in the middle and a boat
STONE,DSTONE,WATER,DWATER='#e8dcc0','#c9b98f','#7cc8ee','#25aced'
v.R(0,900,1600,70,STONE); v.R(0,900,1600,10,NAVY)
for x in range(0,1600,60): v.P(f'M{x} 910v60','none',f"stroke='{DSTONE}' stroke-width='3'")
v.R(0,970,1600,230,WATER)
for i in range(40):
    x,y=random.randrange(0,1600),random.randrange(1000,1190); v.P(f'M{x} {y}q16 -8 32 0q16 8 32 0','none',f"stroke='{DWATER}' stroke-width='4' stroke-linecap='round'")
def bridge(x,y,w):
    v.P(f'M{x-w/2} {y}H{x+w/2}V{y+40}'+''.join(f'H{x+w/2-k*w/3:.0f}Q{x+w/2-k*w/3-w/6:.0f} {y+150} {x+w/2-(k+1)*w/3:.0f} {y+40}' for k in range(3))+'Z',STONE,f"stroke='{NAVY}' stroke-width='6' stroke-linejoin='round'")
    for k in range(8): v.R(x-w/2+20+k*(w-40)/7-6,y-30,12,30,NAVY)
    v.R(x-w/2,y-36,w,8,NAVY)
bridge(800,960,560)
def boat(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' stroke='{NAVY}' stroke-width='5' stroke-linejoin='round'")
    v.P('M-160 0H160L130 40H-130Z',RED); v.R(-110,-50,200,50,WHITE)
    v.end()
    for k in range(4): v.R(x+(-96+k*48)*s,y-40*s,28*s,24*s,'#d4f0fb',f"stroke='{NAVY}' stroke-width='3'")
boat(250,1090,1.0); boat(1350,1120,.9)
def person(x,y,coat):
    v.g(f"transform='translate({x} {y})' stroke='{NAVY}' stroke-width='5' stroke-linejoin='round'")
    v.R(-14,-70,28,70,coat,"rx='10'"); v.C(0,-88,16,'#f4c7a1'); v.P('M-10 0v30M10 0v30','none'); v.end()
for x,c in [(90,RED),(200,BLUE),(310,'#e8b04a'),(1290,GREEN),(1400,RED),(1510,NAVY)]: person(x,935,c)
v.save('next-station-paris')
