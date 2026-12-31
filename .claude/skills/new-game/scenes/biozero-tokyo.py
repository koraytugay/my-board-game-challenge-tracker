import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Palette: blood red night, ink black, bone white, map brown, a little toxic green
SKY,SKY2,FAR,MID,INK,BONE,BROWN,RED,GREEN,SKIN,SKIN2='#8f1a20','#a3252a','#6b1418','#43100f','#171213','#efe6da','#8a6a58','#d3202b','#6fae4a','#93a07c','#75835f'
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
v.R(40,470,170,500,INK); v.P('M20 470H230L200 420H50Z','#2b2223'); v.P('M70 420L125 330 180 420Z',INK); v.R(121,290,8,44,INK)
v.R(30,466,190,12,RED); v.C(125,570,74,BONE); v.C(125,570,74,'none',f"stroke='{RED}' stroke-width='8'")
for k in range(12):
    a=k*math.pi/6; v.C(round(125+58*math.sin(a),1),round(570-58*math.cos(a),1),7 if k==0 else 4,RED if k==0 else INK)
v.P('M125 570L125 520M125 570L104 537','none',f"stroke='{INK}' stroke-width='8' stroke-linecap='round'"); v.C(125,570,8,INK)
for y in range(690,930,70):
    for x in (68,112,156): v.R(x,y,26,42,'#3a2c2c')
v.R(112,760,26,42,'#e0a04a')
# right: a street front with blank glowing signs
v.R(1375,400,225,570,INK); v.R(1360,392,240,14,RED)
for y in range(440,900,84):
    for x in (1465,1515,1562): v.R(x,y,30,48,'#3a2c2c' if random.random()<.75 else '#e0a04a')
v.R(1390,440,50,230,RED); v.R(1397,447,36,216,BONE)
for y in (480,535,590,635): v.C(1415,y,11,RED)
v.R(1390,700,50,120,GREEN); v.P('M1407 725H1423V749H1435V765H1423V789H1407V765H1395V749H1407Z',BONE)
# street and the big crossing
v.R(0,950,1600,250,'#2a2122'); v.R(0,950,1600,14,'#5a4644')
for k in range(-9,10):
    x=800+k*92; X=800+k*150; v.P(f'M{x-22} 985H{x+22}L{X+40} 1125H{X-40}Z',BONE,"opacity='.82'")
v.R(0,1150,1600,50,'#1d1617')
# barricades and a wrecked car in the bottom middle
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
# zombies
def zombie(x,y,s,shirt,trous,hair,flip=1,arm=1):
    v.g(f"transform='translate({x} {y}) scale({s*flip} {s})' stroke='{INK}' stroke-width='5' stroke-linejoin='round'")
    v.P('M-34 -10L-30 -130H2L-4 -10ZM4 -10L4 -130H36L46 -10Z',trous); v.P('M-42 0V-14H-2V0ZM2 0V-14H54V0Z',INK)
    v.P('M-44 -262Q0 -284 44 -262L40 -122 24 -132 10 -118 -8 -132 -24 -118 -38 -128Z',shirt)
    v.P('M8 -236L14 -196 26 -206 20 -170 34 -176',"none",f"style='stroke:{RED}'")
    v.P('M30 -258L104 -238 150 -250 154 -230 104 -212 30 -224Z',SKIN); v.P('M150 -252L172 -262 166 -246 180 -240 164 -234 170 -222 152 -230Z',SKIN)
    if arm: v.P('M-40 -256L-62 -190 -50 -130 -34 -134 -42 -188 -22 -236Z',SKIN2)
    v.R(-14,-282,28,24,SKIN2)
    v.P('M-40 -340Q-40 -384 0 -384 42 -384 42 -340L36 -296 18 -276H-14L-34 -298Z',SKIN)
    v.P(hair[0],hair[1])
    v.C(-10,-334,11,BONE); v.C(22,-334,11,BONE); v.C(-7,-333,4,RED); v.C(25,-333,4,RED)
    v.P('M-12 -304H28L24 -288H-8Z',INK); v.P('M-6 -303V-296M4 -303V-296M14 -303V-296','none',f"style='stroke:{BONE};stroke-width:5'")
    v.P('M-34 -318L-20 -308M-30 -310L-24 -318','none',f"style='stroke:{RED};stroke-width:4'")
    v.end()
SPIKY=('M-44 -336L-52 -376 -30 -372 -26 -400 -4 -384 14 -404 24 -380 48 -384 44 -344 26 -362 4 -354 -18 -364Z','#2f2324')
CAP=('M-46 -350Q-44 -396 2 -396 46 -396 46 -352H66V-342H-46Z','#2f3f5e')
NURSE=('M-46 -330Q-52 -388 0 -390 48 -390 44 -336L34 -362H-28L-32 -290H-50Z','#5b2a2b')
zombie(1450,1130,.95,'#2f3f5e','#1f2a42',CAP,-1)
zombie(1555,1165,1.05,BROWN,'#3b3330',SPIKY,-1)
zombie(72,1165,1.05,'#dfe5df','#dfe5df',NURSE)
v.R(40,934,30,10,RED); v.R(50,924,10,30,RED)
# the hound in the lower left
v.g(f"transform='translate(240 1165)' stroke='{INK}' stroke-width='5' stroke-linejoin='round'")
v.P('M-80 0L-74 -56Q-84 -100 -30 -102H40L70 -132 82 -112 118 -100 116 -84 84 -76 66 -56 66 0H48L40 -48H-36L-58 0Z','#6e3a34')
v.P('M-20 -100L-14 -84 -4 -100 4 -84 14 -100','none',f"style='stroke:{BONE}'"); v.C(86,-104,5,BONE); v.P('M92 -84L98 -92 104 -84 110 -92','none',f"style='stroke:{BONE};stroke-width:3'"); v.end()
v.save('biozero-tokyo')
