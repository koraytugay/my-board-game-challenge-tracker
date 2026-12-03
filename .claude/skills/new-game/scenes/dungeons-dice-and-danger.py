import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: dungeon blue, sketch navy, gold, coin orange, bone
BLUE,MID,LINE,NAVY,GOLD,DGOLD,COIN,DCOIN,BONE,WOOD,DWOOD,IRON='#3b5c94','#33528a','#2a4478','#1d2f55','#f2cf6b','#c99a2e','#e8a33a','#c36b24','#efe6cf','#7a4a2a','#4e2d1a','#9aa7bd'
v=S(BLUE); random.seed(349463)
# stone courses: faint brick lines over the whole wall
for row in range(0,1200,64):
    v.P(f'M0 {row}H1600','none',f"stroke='{MID}' stroke-width='3'")
    off=0 if (row//64)%2 else 60
    for x in range(off,1600,120): v.P(f'M{x} {row}v64','none',f"stroke='{MID}' stroke-width='3'")
SK=f"stroke='{LINE}' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'"
# sketched monsters in the box's line style, outer columns only
def cyclops(x,y,s,flip=1):
    v.g(f"transform='translate({x} {y}) scale({s*flip} {s})'")
    v.P('M-90 60C-110 -40 -70 -130 0 -130S110 -40 90 60C60 90 -60 90 -90 60Z',MID,f"stroke='{LINE}' stroke-width='6'")
    v.C(0,-50,36,BLUE,f"stroke='{LINE}' stroke-width='6'"); v.C(6,-46,14,LINE)
    v.P('M-50 20Q0 50 50 20','none',SK); v.P('M-30 26l8 16 8 -12 8 14 8 -12 8 16','none',SK)
    v.P('M-70 -100L-96 -150M70 -100L96 -150','none',SK)
    v.end()
def tentacle(x,y,s,flip=1):
    v.g(f"transform='translate({x} {y}) scale({s*flip} {s})'")
    v.P('M0 0C40 -120 -60 -200 10 -300S120 -380 60 -440C30 -470 0 -440 20 -410','none',f"stroke='{LINE}' stroke-width='46' stroke-linecap='round'")
    v.P('M0 0C40 -120 -60 -200 10 -300S120 -380 60 -440C30 -470 0 -440 20 -410','none',f"stroke='{MID}' stroke-width='34' stroke-linecap='round'")
    for i,(cx,cy) in enumerate([(14,-60),(-8,-150),(6,-250),(50,-330),(78,-400)]): v.C(cx+12,cy,7,BLUE,f"stroke='{LINE}' stroke-width='4'")
    v.end()
def skull(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})'")
    v.P('M-60 0C-70 -80 70 -80 60 0C58 22 40 30 34 48H-34C-40 30 -58 22 -60 0Z',MID,f"stroke='{LINE}' stroke-width='6'")
    v.C(-24,-10,15,LINE); v.C(24,-10,15,LINE); v.P('M0 8l-8 16h16Z',LINE)
    for dx in (-18,-6,6,18): v.P(f'M{dx} 48v14','none',SK)
    v.end()
def bat(x,y,s):
    v.P(f'M{x} {y}q{-14*s} {-14*s} {-34*s} {-8*s}q{6*s} {6*s} {2*s} {14*s}q{-8*s} {-6*s} {-18*s} {2*s}q{22*s} {2*s} {50*s} {10*s}q{28*s} {-8*s} {50*s} {-10*s}q{-10*s} {-8*s} {-18*s} {-2*s}q{-4*s} {-8*s} {2*s} {-14*s}q{-20*s} {-6*s} {-34*s} {8*s}Z',LINE)
cyclops(120,560,1.1); cyclops(1490,700,1.0,-1); tentacle(1530,1120,1.1,-1); tentacle(70,1150,.9)
skull(1480,360,.9); skull(150,860,.8)
for x,y,s in [(330,330,1),(400,290,.8),(1220,350,.9),(1290,300,.7),(260,420,.7),(1340,420,.8)]: bat(x,y,s)
# torches on brackets at both sides
def torch(x,y):
    v.R(x-6,y,12,70,DWOOD); v.R(x-22,y+60,44,10,IRON)
    v.P(f'M{x} {y-70}C{x+34} {y-30} {x+24} {y} {x} {y}C{x-24} {y} {x-34} {y-30} {x} {y-70}Z',COIN)
    v.P(f'M{x} {y-38}C{x+16} {y-18} {x+10} {y} {x} {y}C{x-10} {y} {x-16} {y-18} {x} {y-38}Z',GOLD)
    v.C(x,y+6,14,DWOOD)
torch(300,640); torch(1300,640)
# floor: flagstones
v.P('M0 960C400 930 1200 930 1600 960V1200H0Z',LINE)
for row,y0 in enumerate(range(980,1200,44)):
    for x in range(-60+(row%2)*70,1660,140): v.R(x,y0,132,38,MID,"rx='6'")
# treasure chest with its coin heap, centre bottom
def chest(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' stroke='{NAVY}' stroke-width='5' stroke-linejoin='round'")
    v.P('M-300 40C-220 -30 220 -30 300 40Z',DCOIN)
    v.P('M-150 -250L-170 -380C-170 -430 170 -430 170 -380L150 -250Z',DWOOD)  # open lid
    v.P('M-130 -270L-145 -370C-140 -400 140 -400 145 -370L130 -270Z',WOOD)
    v.P('M-160 -250H160L170 -140H-170Z','#2a1a12')
    for i in range(30):
        cx,cy=random.randrange(-140,140),random.randrange(-250,-170); v.a(f"<ellipse cx='{cx}' cy='{cy}' rx='22' ry='11' fill='{random.choice([COIN,GOLD])}'/>")
    v.R(-170,-170,340,190,WOOD); v.R(-170,-170,340,40,IRON); v.R(-170,-20,340,40,IRON)
    v.R(-40,-130,80,90,IRON); v.C(0,-95,12,NAVY,"stroke='none'"); v.P('M-5 -95h10l4 30h-18Z',NAVY,"stroke='none'")
    v.R(80,-120,70,70,NAVY,"rx='10'")
    for cx,cy in [(97,-103),(133,-67),(115,-85)]: v.C(cx,cy,6,BONE,"stroke='none'")
    v.end()
    for i in range(70):
        cx=x+random.gauss(0,130)*s; cy=y+random.uniform(-10,30)*s
        v.a(f"<ellipse cx='{cx:.0f}' cy='{cy:.0f}' rx='{22*s:.0f}' ry='{11*s:.0f}' fill='{random.choice([COIN,GOLD,COIN])}' stroke='{NAVY}' stroke-width='3'/>")
chest(800,1150,.9)
# a sword stuck in the heap and two gems
v.g(f"transform='translate(1010 1120) rotate(28)' stroke='{NAVY}' stroke-width='5'"); v.R(-12,-260,24,220,BONE); v.R(-50,-50,100,18,DGOLD); v.R(-9,-32,18,60,DWOOD); v.C(0,36,14,'#9fd36b'); v.end()
for x,y,f in [(600,1165,'#5fb0a0'),(980,1180,'#c0577a')]: v.P(f'M{x-22} {y}l12 -16h20l12 16 -22 24Z',f,f"stroke='{NAVY}' stroke-width='4'")
# the five dice: four white, one black, scattered at the sides of the floor
def die(x,y,s,rot,f,pip):
    v.g(f"transform='translate({x} {y}) rotate({rot}) scale({s})'"); v.R(-40,-40,80,80,f,f"rx='12' stroke='{NAVY}' stroke-width='5'")
    for px,py in [(-18,-18),(18,18),(18,-18),(-18,18),(0,0)][:5]: v.C(px,py,8,pip)
    v.end()
die(240,1120,1,-12,BONE,NAVY); die(360,1160,.8,20,BONE,NAVY); die(1250,1130,1,10,'#1a1a22',BONE); die(1380,1170,.85,-18,BONE,NAVY); die(130,1050,.7,8,BONE,NAVY)
v.save('dungeons-dice-and-danger')
