import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
INK,TEAL,GOLD,PAR,LINE='#2a1c24','#1f4a66','#e0a52a','#dfc08a','#7a5230'
v=S(TEAL); random.seed(11)
# dusk sky: flat cloud strips
for x,y,w,h,f in [(-60,300,420,26,'#2c5f7e'),(1080,330,620,24,'#2c5f7e'),(250,440,520,22,'#2c5f7e'),(900,470,480,20,'#2c5f7e'),(-80,500,560,30,'#8577a0'),(1120,520,560,28,'#8577a0'),(380,560,420,22,'#8577a0'),(-60,570,420,24,'#c48a9c'),(1200,580,460,22,'#c48a9c')]:
    v.R(x,y,w,h,f,f"rx='{h/2}'")
v.P('M0 640C200 600 420 630 640 615S1180 590 1600 625V1200H0Z','#efc07c')
# mountains, sunlit orange on the left side
def mountain(x,y,w,h):
    v.P(f'M{x-w} {y}L{x} {y-h} {x+w} {y}Z','#3f587c')
    v.P(f'M{x-w} {y}L{x} {y-h} {x+w*.12:.0f} {y-h*.6:.0f} {x-w*.12:.0f} {y-h*.42:.0f} {x-w*.02:.0f} {y-h*.2:.0f} {x-w*.35:.0f} {y}Z','#d9773c')
for m in [(330,800,230,170),(560,800,190,130),(1050,800,200,150),(90,800,260,290),(1330,800,290,300),(1540,800,230,230)]: mountain(*m)
# lake and far shore
v.P('M0 770C260 735 520 790 820 765S1320 745 1600 770V1200H0Z','#4c5f52')
v.P('M420 800C600 770 1000 775 1240 800S1000 850 820 846 470 840 420 800Z','#6f86b0'); v.P('M560 808H760M860 822H1060M700 832H860','none',"stroke='#a9b4d4' stroke-width='5' stroke-linecap='round'")
# fields
v.P('M0 850C260 800 560 880 860 850S1340 800 1600 840V1200H0Z','#7c7a34')
# the castle on the right
v.g("transform='translate(1480 850)'")
for x,w,h in [(-110,46,90),(-70,50,130),(-25,56,190),(30,48,120),(72,50,150)]:
    v.R(x,-h,w,h+20,'#4a4658'); v.P(f'M{x-6} {-h}L{x+w/2} {-h-w*1.1:.0f} {x+w+6} {-h}Z','#2f2b3e'); v.R(x+w/2-5,-h+26,10,20,'#f0c24a')
v.R(-130,-40,260,64,'#5a5568'); v.end()
# pines
def pine(x,y,s,f): v.P(f'M{x} {y-120*s:.0f}L{x+30*s:.0f} {y-70*s:.0f}H{x+16*s:.0f}L{x+44*s:.0f} {y-28*s:.0f}H{x+26*s:.0f}L{x+56*s:.0f} {y+18*s:.0f}H{x-56*s:.0f}L{x-26*s:.0f} {y-28*s:.0f}H{x-44*s:.0f}L{x-16*s:.0f} {y-70*s:.0f}H{x-30*s:.0f}Z',f)
for i in range(34):
    x=i*49; d=abs(x-800)/800; pine(x,900+random.randrange(-8,12),.4+d*.35,random.choice(['#2f4a3a','#375443','#28402f']))
v.P('M0 925C300 890 560 960 860 935S1340 890 1600 925V1200H0Z','#b5a232')
v.P('M0 975C280 940 540 1010 820 985S1300 945 1600 975V1200H0Z','#93892c')
# the parchment map along the bottom
TOP='M-20 1060L60 1030 180 1044 320 1018 470 1034 640 1012 800 1030 960 1010 1130 1032 1280 1016 1430 1040 1540 1026 1620 1052'
v.P(TOP+'V1220H-20Z',PAR,f"stroke='{LINE}' stroke-width='8' stroke-linejoin='round'")
v.a(f"<clipPath id='m'><path d='{TOP}V1220H-20Z'/></clipPath><g clip-path='url(#m)'>")
for x in range(0,1620,60): v.P(f'M{x} 1000V1200','none',"stroke='#b8935c' stroke-width='2'")
for y in (1080,1140): v.P(f'M0 {y}H1600','none',"stroke='#b8935c' stroke-width='2'")
for x,y,f in [(480,1080,'#3c7a3f'),(540,1080,'#3c7a3f'),(540,1140,'#3c7a3f'),(660,1140,'#8f2c22'),(720,1140,'#8f2c22'),(720,1080,'#8f2c22'),(840,1080,'#2f72a4'),(900,1080,'#2f72a4'),(900,1140,'#2f72a4'),(1020,1140,'#c0903a'),(1080,1140,'#c0903a'),(1080,1080,'#c0903a'),(1200,1080,'#6a3a86')]:
    v.R(x+3,y+3,54,54,f,"rx='5'")
    cx,cy=x+30,y+30; w="stroke='#f4e6c4' stroke-width='4' stroke-linecap='round' stroke-linejoin='round'"
    if f=='#3c7a3f': v.C(cx,cy-6,11,'none',w); v.P(f'M{cx} {cy+5}v14','none',w)
    elif f=='#8f2c22': v.P(f'M{cx} {cy-17}l17 16h-8v16h-18v-16h-8Z','none',w)
    elif f=='#2f72a4':
        for d in (-12,2,16): v.P(f'M{cx-18} {cy+d}q9 -9 18 0t18 0','none',w)
    elif f=='#c0903a': v.P(f'M{x+10} {y+34}l24 -24M{x+14} {y+50}l36 -36M{x+30} {y+52}l22 -22','none',w)
    else: v.P(f'M{cx-17} {cy-16}l9 8h16l9 -8q2 20 -8 28l-9 8 -9 -8q-10 -8 -8 -28Z','none',w)
v.end()
# goblin pointing at the map, left edge
v.g(f"transform='translate(105 1010) scale(1.05)' stroke='{INK}' stroke-width='5' stroke-linejoin='round'")
v.P('M-110 200C-110 90 -60 60 0 62S96 100 100 200Z','#7a5230')
v.P('M50 90C100 90 130 110 178 82L190 100C150 140 90 140 56 130Z','#9a2f52')
v.P('M180 78l34 -14M186 92l36 -2M184 102l28 12','none',"stroke='#9a2f52' stroke-width='11' stroke-linecap='round'")
for d in ('M-44 -40C-80 -70 -100 -120 -96 -176C-60 -150 -28 -110 -14 -66Z','M44 -40C80 -70 100 -120 96 -176C60 -150 28 -110 14 -66Z'): v.P(d,'#8a2a4c')
for d in ('M-44 -60C-66 -84 -80 -116 -84 -146C-60 -124 -40 -96 -30 -72Z','M44 -60C66 -84 80 -116 84 -146C60 -124 40 -96 30 -72Z'): v.P(d,'#d0645e',"stroke='none'")
v.P('M-66 -20C-70 -84 70 -84 66 -20C66 30 34 70 0 70S-66 30 -66 -20Z','#a83556')
v.P('M-34 -62l8 -26 14 22ZM34 -62l-8 -26 -14 22Z','#efe0c0')
for sx in (-1,1): v.a(f"<ellipse cx='{26*sx}' cy='-18' rx='15' ry='11' fill='#f4cf4a'/>"); v.C(28*sx,-16,5,INK,"stroke='none'"); v.P(f'M{8*sx} -32L{44*sx} -42','none',"stroke-linecap='round'")
v.P('M0 -14L-14 14H14Z','#8a2a4c')
v.P('M-38 26Q0 62 38 26Q0 36 -38 26Z',INK); v.P('M-24 31l5 12 7 -9ZM24 31l-5 12 -7 -9Z','#efe0c0',"stroke='none'")
v.P('M-66 66Q0 96 66 66','none',f"stroke='{GOLD}' stroke-width='9' stroke-linecap='round'"); v.end()
# ink pot and red quill, right edge
v.g(f"transform='translate(1500 1080)' stroke='{INK}' stroke-width='5' stroke-linejoin='round'")
v.P('M-10 -40C-40 -150 -20 -260 70 -320C60 -230 60 -130 4 -40Z','#b0382e'); v.P('M-6 -36C10 -150 30 -230 70 -320','none',"stroke='#f0b48a' stroke-width='4'")
v.P('M-30 -170l26 10M-32 -120l22 4M58 -200l-34 22M46 -140l-30 18','none',"stroke='#6a1f1c' stroke-width='4'")
v.P('M-84 80L-64 0H64L84 80Z','#6c7488'); v.P('M0 0H64L84 80H20Z','#535a70'); v.a("<ellipse cx='0' cy='-6' rx='48' ry='20' fill='#98a0b4'/><ellipse cx='0' cy='-8' rx='28' ry='10' fill='#1c1a2c'/>"); v.end()
v.save('cartographers')
