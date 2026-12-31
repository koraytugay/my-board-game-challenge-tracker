import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Palette: blood red night, ink black, bone white, map brown, a little toxic green
TOWER='#5e1c1f'
SKY,SKY2,FAR,MID,INK,BONE,BROWN,RED,GREEN,SKIN,SKIN2='#8f1a20','#a3252a','#6b1418','#43100f','#171213','#efe6da','#8a6a58','#d3202b','#58813f','#93a07c','#75835f'
v=S(SKY); random.seed(1200)
v.C(800,640,470,SKY2); v.C(800,640,330,'#b63337')
def skyline(base,lo,hi,f,win,wmin,wmax):
    x=-20
    while x<1620:
        w=random.randrange(wmin,wmax); edge=abs(x+w/2-800)/800; h=lo+(hi-lo)*edge*random.uniform(.75,1.1)
        v.R(x,round(base-h),w,round(h)+5,f)
        if random.random()<.5: v.R(x+w//2-3,round(base-h)-34,6,36,f)
        for yy in range(round(base-h)+22,base-20,34):
            for xx in range(x+14,x+w-20,28):
                if random.random()<.16: v.R(xx,yy,12,16,win)
        x+=w
skyline(940,110,430,FAR,'#a3252a',70,130)
skyline(960,70,560,MID,'#e0a04a',90,150)
# left: a clock tower stuck close to midnight
v.R(40,470,170,500,TOWER); v.P('M20 470H230L200 420H50Z','#4a1618'); v.P('M70 420L125 330 180 420Z',TOWER); v.R(121,290,8,44,TOWER)
v.R(30,466,190,12,RED); v.C(125,570,74,BONE); v.C(125,570,74,'none',f"stroke='{RED}' stroke-width='8'")
for k in range(12):
    a=k*math.pi/6; v.C(round(125+58*math.sin(a),1),round(570-58*math.cos(a),1),7 if k==0 else 4,RED if k==0 else INK)
v.P('M125 570L125 520M125 570L104 537','none',f"stroke='{INK}' stroke-width='8' stroke-linecap='round'"); v.C(125,570,8,INK)
for y in range(690,930,70):
    for x in (68,112,156): v.R(x,y,26,42,'#3f1214')
v.R(112,760,26,42,'#e0a04a')
# right: a street front with blank glowing signs
v.R(1375,400,225,570,TOWER); v.R(1360,392,240,14,RED)
for y in range(440,900,84):
    for x in (1465,1515,1562): v.R(x,y,30,48,'#3f1214' if random.random()<.75 else '#e0a04a')
v.R(1390,440,50,230,RED); v.R(1397,447,36,216,BONE)
for y in (480,535,590,635): v.C(1415,y,11,RED)
v.R(1390,700,50,120,GREEN); v.P('M1407 725H1423V749H1435V765H1423V789H1407V765H1395V749H1407Z',BONE)
# a pale haze low behind the crossing
v.R(0,905,1600,45,'#7d2427')
# street and the big crossing
v.R(0,950,1600,250,'#2a2122'); v.R(0,950,1600,14,'#5a4644')
for k in range(-9,10):
    x=800+k*92; X=800+k*150; v.P(f'M{x-22} 985H{x+22}L{X+40} 1125H{X-40}Z',BONE,"opacity='.82'")
v.R(0,1150,1600,50,'#1d1617')
# barricades and a wrecked car in the bottom middle
mark=len(v.o)
def barrier(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})'")
    v.R(-70,0,10,74,INK); v.R(60,0,10,74,INK); v.R(-90,0,180,34,BONE)
    for k in range(4): v.P(f'M{-84+k*46} 34L{-64+k*46} 0H{-42+k*46}L{-62+k*46} 34Z',RED)
    v.end()
v.g("transform='translate(800 1105)'")
v.P('M-170 0V-46L-110 -58 -72 -104H62L112 -56 170 -44V0Z','#5b2a2b'); v.P('M-96 -58L-64 -94H-8V-58ZM6 -58V-94H54L92 -58Z','#cdbfb4')
v.P('M20 -94L34 -76 24 -70 42 -58','none',f"stroke='{INK}' stroke-width='4'")
for x in (-100,102): v.C(x,0,30,INK); v.C(x,0,13,BROWN)
v.R(-170,-34,22,14,'#e0a04a'); v.end()
barrier(560,1075,1); barrier(1045,1080,1)
car=v.o[mark:]; del v.o[mark:]
# the infected: black shapes against the red night, with a thin red edge on the side facing the moon
RIM='#c2323a'
def limb(pts):  # [(x, y, half width), ...] drawn as one tapering limb
    x,y,a=pts[0]; o=[f'M{x-a:.0f} {y:.0f}a{a} {a} 0 1 0 {2*a} 0a{a} {a} 0 1 0 {-2*a} 0Z']
    for (x,y,a),(X,Y,b) in zip(pts,pts[1:]):
        L=math.hypot(X-x,Y-y) or 1; nx,ny=(y-Y)/L,(X-x)/L
        o.append(f'M{x+nx*a:.0f} {y+ny*a:.0f}L{X+nx*b:.0f} {Y+ny*b:.0f} {X-nx*b:.0f} {Y-ny*b:.0f} {x-nx*a:.0f} {y-ny*a:.0f}Z')
        o.append(f'M{X-b:.0f} {Y:.0f}a{b} {b} 0 1 0 {2*b} 0a{b} {b} 0 1 0 {-2*b} 0Z')
    return ''.join(o)
def claw(x,y,dx,dy,k=1):  # four thin crooked fingers
    a=math.atan2(dy,dx); o=''
    for t,l in ((-.55,26),(-.18,36),(.16,34),(.5,24)):
        m=(x+l*.55*k*math.cos(a+t),y+l*.55*k*math.sin(a+t)); e=(x+l*k*math.cos(a+t*.4),y+l*k*math.sin(a+t*.4))
        o+=limb([(x,y,5*k),(*m,3.4*k),(*e,1.2*k)])
    return o
def figure(x,y,k,d,eyes=(),flip=1,rim=5,col=INK):
    t=lambda dx:f"transform='translate({x+dx} {y}) scale({k*flip} {k})'"
    parts=['M'+p for p in d.split('M')[1:]]
    for f,dx in ((RIM,rim),(col,0)):
        v.g(t(dx)+f" fill='{f}'"); [v.a(f"<path d='{p}'/>") for p in parts]; v.end()
    v.g(t(0))
    for ex,ey,r in eyes: v.P(f'M{ex-r} {ey-r*.5}L{ex+r} {ey+r*.15} {ex+r*.5} {ey+r*.8} {ex-r*.7} {ey+r*.5}Z','#ff4a3d')
    v.end()
# a shambler: head lolling to one side, one shoulder dropped, a dragging foot
SHAMBLE=('M-46 -300Q-20 -322 14 -314L50 -290 44 -230 50 -168 34 -140 26 -156 12 -130 0 -150 -16 -126 -26 -150 -44 -134 -50 -200Z'
  +limb([(-22,-160,21),(-32,-84,14),(-26,-8,10)])+'M-38 -10L-10 -12 2 0H-42Z'+limb([(20,-160,21),(40,-88,14),(70,-10,9)])+'M58 -14L84 -10 104 0H60Z'
  +limb([(-42,-284,16),(-66,-214,11),(-58,-146,8)])+claw(-58,-146,.1,1)+limb([(42,-280,15),(66,-222,11),(92,-172,8)])+claw(92,-172,.5,1)
  +limb([(4,-306,13),(18,-334,12)])+'M-4 -346Q-10 -386 24 -394 58 -396 64 -362L60 -336 48 -314 30 -312 8 -326ZM-6 -350L-14 -316 -2 -330 2 -304 12 -326 14 -350Z')
# a reacher: bent forward, both arms out
REACH=('M-52 -262Q-30 -304 22 -304L58 -284 46 -226 30 -168 34 -138 14 -152 2 -128 -14 -148 -32 -126 -40 -160Z'
  +limb([(-22,-156,20),(-44,-84,14),(-70,-8,9)])+'M-82 -12L-56 -12 -44 0H-86Z'+limb([(10,-156,21),(34,-88,15),(26,-8,10)])+'M14 -12L40 -12 58 0H12Z'
  +limb([(40,-282,15),(98,-262,11),(150,-286,7)])+claw(150,-286,1,-.25)+limb([(30,-264,15),(86,-226,11),(134,-222,7)])+claw(134,-222,1,.2)
  +limb([(26,-296,14),(48,-316,12)])+'M30 -330Q26 -372 62 -376 96 -376 98 -342L96 -322 80 -300 60 -300 40 -312Z M88 -312L80 -292 62 -296Z')
# the Boss: a wall of shoulders with a small sunken head
TITAN=('M-150 -330Q-130 -430 -40 -436L40 -436Q130 -430 150 -330L112 -230 92 -120 60 -140 30 -108 0 -136 -34 -106 -62 -138 -92 -120 -112 -230Z'
  +limb([(-50,-150,44),(-70,-70,32),(-66,-14,26)])+limb([(50,-150,44),(70,-70,32),(66,-14,26)])+'M-104 -16H-34V0H-110ZM34 -16H104L110 0H34Z'
  +limb([(-128,-340,46),(-176,-230,32),(-158,-116,24)])+claw(-158,-112,.1,1,2)+limb([(128,-340,46),(176,-230,32),(158,-116,24)])+claw(158,-112,-.1,1,2)
  +'M-44 -420Q-50 -496 0 -500 50 -496 44 -420L26 -392H-26Z'+'M-12 -496Q-24 -532 2 -536 26 -530 12 -496Z')
HOUND=(limb([(-84,-96,24),(-20,-92,26),(36,-104,30),(74,-126,19)])+'M62 -146L70 -172 82 -146 98 -150 142 -122 140 -114 112 -112 136 -102 104 -92 70 -104Z'
  +limb([(-88,-92,20),(-108,-54,10),(-92,-28,7),(-100,-2,6)])+limb([(-72,-88,18),(-74,-50,10),(-54,-28,7),(-60,-2,6)])
  +limb([(40,-92,17),(52,-48,9),(46,-2,6)])+limb([(56,-92,15),(78,-54,8),(84,-2,6)])+limb([(-100,-104,8),(-140,-96,4),(-164,-112,2)])
  +'M-60 -114L-52 -134 -42 -118 -30 -136 -20 -116 -6 -134 4 -120Z')
# far down the street, small and many
for x,k,d,f in [(330,.3,SHAMBLE,1),(395,.33,REACH,1),(470,.29,SHAMBLE,-1),(1130,.3,REACH,-1),(1195,.33,SHAMBLE,1),(1262,.3,REACH,-1),(700,.24,SHAMBLE,1),(752,.26,REACH,1),(860,.25,SHAMBLE,-1),(915,.24,REACH,-1)]:
    figure(x,985,k,d,(),f,2)
v.o+=car
figure(1490,1140,1.12,TITAN,[(-17,-452,11)],1,-7); v.P('M1520 638L1498 645 1504 654 1514 650Z','#ff4a3d')
figure(1432,1178,.98,REACH,[(76,-340,7)],-1,-5)
figure(1560,1190,.95,SHAMBLE,[(28,-352,6),(48,-350,6)],-1,-5)
figure(100,1165,1.2,SHAMBLE,[(28,-352,6),(48,-350,6)])
figure(262,1182,.95,HOUND,[(98,-134,6)])
v.save('biozero-tokyo')
