import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
INK,TEAL,GOLD,PAR,LINE='#2a1c24','#1f4a66','#e0a52a','#dfc08a','#7a5230'
v=S(TEAL); random.seed(11)
# dusk sky: flat cloud strips
for x,y,w,h,f in [(-60,300,420,26,'#2c5f7e'),(1080,330,620,24,'#2c5f7e'),(290,400,480,22,'#2c5f7e'),(880,420,400,20,'#2c5f7e'),(-80,440,310,30,'#8577a0'),(1240,460,440,28,'#8577a0'),(380,500,420,22,'#8577a0'),(-60,510,420,24,'#c48a9c'),(1200,520,460,22,'#c48a9c')]:
    v.R(x,y,w,h,f,f"rx='{h/2}'")
v.g("transform='translate(0 -60)'")  # the whole landscape
v.P('M0 640C200 600 420 630 640 615S1180 590 1600 625V1200H0Z','#efc07c')
# mountains, sunlit orange on the left side
def mountain(x,y,w,h):
    v.P(f'M{x-w} {y}L{x} {y-h} {x+w} {y}Z','#3f587c')
    v.P(f'M{x-w} {y}L{x} {y-h} {x+w*.12:.0f} {y-h*.6:.0f} {x-w*.12:.0f} {y-h*.42:.0f} {x-w*.02:.0f} {y-h*.2:.0f} {x-w*.35:.0f} {y}Z','#d9773c')
for m in [(330,800,230,170),(560,800,190,130),(1050,800,200,150),(90,800,260,290),(1330,800,290,270),(1540,800,230,230)]: mountain(*m)
# lake and far shore
v.P('M0 770C260 735 520 790 820 765S1320 745 1600 770V1200H0Z','#4c5f52')
v.P('M420 800C600 770 1000 775 1240 800S1000 850 820 846 470 840 420 800Z','#6f86b0'); v.P('M560 808H760M860 822H1060M700 832H860','none',"stroke='#a9b4d4' stroke-width='5' stroke-linecap='round'")
# fields
v.P('M0 850C260 800 560 880 860 850S1340 800 1600 840V1200H0Z','#7c7a34')
# the castle on the right
v.g("transform='translate(1480 905)'")
for x,w,h in [(-110,46,90),(-70,50,130),(-25,56,190),(30,48,120),(72,50,150)]:
    v.R(x,-h,w,h+20,'#4a4658'); v.P(f'M{x-6} {-h}L{x+w/2} {-h-w*1.1:.0f} {x+w+6} {-h}Z','#2f2b3e'); v.R(x+w/2-5,-h+26,10,20,'#f0c24a')
v.R(-130,-40,260,64,'#5a5568'); v.end()
# pines
def pine(x,y,s,f): v.P(f'M{x} {y-120*s:.0f}L{x+30*s:.0f} {y-70*s:.0f}H{x+16*s:.0f}L{x+44*s:.0f} {y-28*s:.0f}H{x+26*s:.0f}L{x+56*s:.0f} {y+18*s:.0f}H{x-56*s:.0f}L{x-26*s:.0f} {y-28*s:.0f}H{x-44*s:.0f}L{x-16*s:.0f} {y-70*s:.0f}H{x-30*s:.0f}Z',f)
for i in range(34):
    x=i*49
    if x>1300: break  # the castle stands here
    d=abs(x-800)/800; pine(x,900+random.randrange(-8,12),.4+d*.35,random.choice(['#2f4a3a','#375443','#28402f']))
v.P('M0 925C300 890 560 960 860 935S1340 890 1600 925V1200H0Z','#b5a232')
v.P('M0 975C280 940 540 1010 820 985S1300 945 1600 975V1200H0Z','#93892c')
v.end()
# one terrain tile in a 60x60 grid square
def tile(v,x,y,f):
    v.R(x+3,y+3,54,54,f,"rx='5'")
    cx,cy=x+30,y+30; w="stroke='#f4e6c4' stroke-width='4' stroke-linecap='round' stroke-linejoin='round'"
    if f=='#3c7a3f': v.C(cx,cy-6,11,'none',w); v.P(f'M{cx} {cy+5}v14','none',w)
    elif f=='#8f2c22': v.P(f'M{cx} {cy-17}l17 16h-8v16h-18v-16h-8Z','none',w)
    elif f=='#2f72a4':
        for d in (-12,2,16): v.P(f'M{cx-18} {cy+d}q9 -9 18 0t18 0','none',w)
    elif f=='#c0903a': v.P(f'M{x+10} {y+34}l24 -24M{x+14} {y+50}l36 -36M{x+30} {y+52}l22 -22','none',w)
    else: v.P(f'M{cx-17} {cy-16}l9 8h16l9 -8q2 20 -8 28l-9 8 -9 -8q-10 -8 -8 -28Z','none',w)
# the parchment map along the bottom
TOP='M-20 950 L60 920 L180 934 L320 908 L470 924 L640 902 L800 920 L960 900 L1130 922 L1280 906 L1430 930 L1540 916 L1620 942'
v.P(TOP+'V1220H-20Z',PAR,f"stroke='{LINE}' stroke-width='8' stroke-linejoin='round'")
# the grid ends at the inner edge of the thick border (half its 8 px stroke)
v.a(f"<clipPath id='m'><path d='{TOP}V1220H-20Z' transform='translate(0 5)'/></clipPath><g clip-path='url(#m)'>")
for x in range(0,1620,60): v.P(f'M{x} 880V1200','none',"stroke='#b8935c' stroke-width='2'")
for y in (960,1020,1080,1140): v.P(f'M0 {y}H1600','none',"stroke='#b8935c' stroke-width='2'")
for x,y,f in [(480,1080,'#3c7a3f'),(540,1080,'#3c7a3f'),(540,1140,'#3c7a3f'),(660,1140,'#8f2c22'),(720,1140,'#8f2c22'),(720,1080,'#8f2c22'),(840,1080,'#2f72a4'),(900,1080,'#2f72a4'),(900,1140,'#2f72a4'),(1020,1140,'#c0903a'),(1080,1140,'#c0903a'),(1080,1080,'#c0903a'),(1200,1080,'#6a3a86')]:
    tile(v,x,y-60,f)
v.end()
# ink pot and red quill, right edge
v.g(f"transform='translate(1500 1080)' stroke='{INK}' stroke-width='5' stroke-linejoin='round'")
v.P('M-10 -40C-40 -150 -20 -260 70 -320C60 -230 60 -130 4 -40Z','#b0382e'); v.P('M-6 -36C10 -150 30 -230 70 -320','none',"stroke='#f0b48a' stroke-width='4'")
v.P('M-30 -170l26 10M-32 -120l22 4M58 -200l-34 22M46 -140l-30 18','none',"stroke='#6a1f1c' stroke-width='4'")
v.P('M-84 80L-64 0H64L84 80Z','#6c7488'); v.P('M0 0H64L84 80H20Z','#535a70'); v.a("<ellipse cx='0' cy='-6' rx='48' ry='20' fill='#98a0b4'/><ellipse cx='0' cy='-8' rx='28' ry='10' fill='#1c1a2c'/>"); v.end()
v.save('cartographers')
# the tile clusters on the challenge panels: one 10x3 square view per panel, p1-p5
# (two rows where the panel's blurb is one line)
KEY=dict(F='#3c7a3f',V='#8f2c22',A='#c0903a',W='#2f72a4',M='#6a3a86')
PANELS=[('..FFF...VV','.FFFF..VVV','...F....V.'),('AAA....MM.','.AAA..MMMM'),('.WWWW..FF.','WWWW.FFFF.'),('VVV.....AA','VVVV...AAA','.V......A.'),('WWW..FFFF.','.WWW..FFFF')]
c=S('none'); c.o=["<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 600 900'>"]
for n,rows in enumerate(PANELS):
    c.a(f"<view id='p{n+1}' viewBox='0 {n*180} 600 180'/>")
    for r,row in enumerate(rows):
        for q,ch in enumerate(row):
            if ch!='.': tile(c,q*60,n*180+r*60,KEY[ch])
open(R_+'cartographers/clusters.svg','w').write(''.join(c.o)+'</svg>')
