import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: lilac sky, deep purple line art, tram yellow, brick orange-red, park greens
SKY,LINE,DEEP,YEL,BRICK,DBRICK,WHITE,GREEN,RED='#a983b5','#5b2a63','#3b1842','#ffd400','#d55b35','#a8432a','#ffffff','#2f9a5a','#e0453a'
v=S(SKY); random.seed(464261)
L=f"stroke='{LINE}' stroke-width='6' stroke-linejoin='round' stroke-linecap='round'"
def tvtower(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' fill='none' {L}")
    v.P('M-22 0L-12 -460H12L22 0M0 -560V-720M-8 -460V-520H8V-460','none')
    v.a(f"<circle cx='0' cy='-545' r='46' fill='{SKY}'/>"); v.P('M-46 -545H46','none',"stroke-width='3'")
    v.end()
def gate(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' fill='none' {L}")
    v.P('M-200 0V-200H200V0M-210 -200H210V-250H-210ZM-120 -250V-290H120V-250','none')
    for k in range(6): xx=-180+k*72; v.P(f'M{xx} 0V-200M{xx+16} 0V-200','none',"stroke-width='4'")
    v.P('M-40 -290L-20 -330H20L40 -290','none')
    v.end()
def reichstag(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' fill='none' {L}")
    v.P('M-200 0V-180H200V0M-200 -180L-200 -210H200V-180M-90 -210C-90 -330 90 -330 90 -210','none')
    for k in range(-2,3): v.P(f'M{k*70} 0V-150','none',"stroke-width='4'")
    for xx in (-170,170): v.P(f'M{xx-30} 0V-240H{xx+30}V0','none')
    v.end()
def tree(x,y,r,c): v.R(x-6,y-r,12,r,'#6a3f2a'); v.C(x,y-r*1.4,r*.9,c)
reichstag(330,860,1.0); gate(820,860,.8); tvtower(1430,860,1.0)
for x,r,c in [(70,60,GREEN),(570,40,RED),(1100,46,GREEN),(1230,38,RED),(1560,52,GREEN)]: tree(x,860,r,c)
# birds as in the box sky, kept to the side columns
for x,y in [(150,440),(210,480),(1180,400),(1230,360)]: v.P(f'M{x-14} {y}l14 10 14 -10','none',f"stroke='{LINE}' stroke-width='4' stroke-linecap='round' stroke-linejoin='round'")
# a brick S-Bahn viaduct along the bottom with a yellow train on top
v.R(0,860,1600,16,DEEP)
v.R(0,876,1600,324,BRICK)
for k in range(8):
    cx=100+k*200; v.P(f'M{cx-70} 1200V1040Q{cx-70} 960 {cx} 960Q{cx+70} 960 {cx+70} 1040V1200Z','#7a4a8a',f"stroke='{DEEP}' stroke-width='6'")
for y in range(900,1200,36):
    for x in range((y//36%2)*40,1600,80): v.P(f'M{x} {y}h40','none',f"stroke='{DBRICK}' stroke-width='3'")
for k in range(8):
    cx=100+k*200; v.P(f'M{cx-70} 1200V1040Q{cx-70} 960 {cx} 960Q{cx+70} 960 {cx+70} 1040V1200Z','#7a4a8a',f"stroke='{DEEP}' stroke-width='6'")
def train(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' stroke='{DEEP}' stroke-width='6' stroke-linejoin='round'")
    v.P('M-420 0V-150Q-420 -180 -390 -180H310Q400 -180 420 -90V0Z',YEL)
    v.P('M310 -180Q400 -180 420 -90V0H310Z',RED)
    for k in range(5): v.R(-390+k*130,-156,100,74,WHITE)
    v.R(-420,-40,840,16,DEEP)
    v.end()
train(1280,860,.55)
v.save('next-station-berlin')
