import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: pale stone wall, misty teal mountains, yellow-green fields, terracotta, pagoda red and green, scaffold browns
WALL,MORT,SKY,MIST,MTN,DMTN,FIELD,DFIELD,SAND,DSAND,TERRA,RED,PGREEN,WOOD,DWOOD,WHITE,FOREST='#d3cdbd','#c2bba9','#eef1dc','#d7e0ba','#9fc4b8','#6f9f97','#dcd77a','#a9b04f','#e6d3a3','#c9b07a','#c4532a','#b8322a','#3f7a5a','#8a6a44','#5a4430','#fbfaf4','#4b5f31'
v=S(WALL); random.seed(365258)
# stone wall courses over the whole picture
for row,y in enumerate(range(0,1200,46)):
    v.P(f'M0 {y}H1600','none',f"stroke='{MORT}' stroke-width='3'")
    for x in range((row%2)*55,1600,110): v.P(f'M{x} {y}v46','none',f"stroke='{MORT}' stroke-width='3'")
# the painted window: sky, mountains and fields inside a stone frame, low in the picture
v.a("<clipPath id='w'><rect x='0' y='560' width='1600' height='640'/></clipPath><g clip-path='url(#w)'>")
v.R(0,560,1600,640,SKY)
v.P('M0 800L160 640 300 760 460 620 640 780 820 650 1000 790 1180 630 1360 760 1600 640V1200H0Z',MIST)
v.P('M0 860L220 700 380 820 560 690 760 850 980 720 1200 860 1400 710 1600 820V1200H0Z',MTN)
v.P('M220 700L300 760 260 900ZM1400 710L1480 760 1450 900Z',DMTN)
# pyramids and a ziggurat in the middle distance
def pyramid(x,y,w): v.P(f'M{x-w} {y}L{x} {y-w*.8:.0f} {x+w} {y}Z',SAND); v.P(f'M{x} {y-w*.8:.0f}L{x+w} {y}H{x+w*.15:.0f}Z',DSAND)
pyramid(1160,900,110); pyramid(1300,900,70)
for k in range(5): v.R(360+k*14,900-(k+1)*22,200-k*28,22,SAND if k%2 else DSAND)
v.P('M0 900C300 870 600 910 900 890S1400 870 1600 890V1200H0Z',FIELD)
for i in range(60):
    x,y=random.randrange(0,1600),random.randrange(920,1180); v.P(f'M{x} {y}q20 -6 44 0','none',f"stroke='{DFIELD}' stroke-width='4' stroke-linecap='round'")
# a temple with columns in the middle
v.R(690,850,220,16,WHITE); v.P('M680 850L800 810 920 850Z',WHITE)
for k in range(7): v.R(702+k*30,866,12,60,WHITE)
v.R(680,926,240,14,WHITE)
v.end()
# stone frame around the window
v.R(0,548,1600,24,'#bdb5a2'); v.R(0,572,1600,6,'#a39b88')
# trees and the Great Wall at the bottom left
def tree(x,y,s): v.C(x,y-40*s,46*s,FOREST); v.C(x-26*s,y-20*s,30*s,'#5f7a3c'); v.C(x+28*s,y-16*s,28*s,'#3d5128')
for x,y,s in [(60,1060,1.4),(180,1090,1.1),(300,1100,1.0),(1500,1080,1.2),(1580,1050,1.4)]: tree(x,y,s)
v.P('M0 1160L120 1110 260 1130 420 1080 600 1110V1200H0Z','#cdb98a')
for x in range(0,600,30): v.R(x,1095-int(x*.03)+(10 if x>260 else 0),18,18,'#cdb98a')
v.R(230,1050,70,90,'#bca67a'); v.P('M222 1050L265 1015 308 1050Z',TERRA)
# the pagoda in the left column
def pagoda(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})'")
    for k in range(5):
        w=170-k*26; yy=-k*90
        v.R(-w*.42,yy-70,w*.84,70,RED); v.R(-w*.42,yy-70,w*.18,70,'#8f2620')
    for k in range(5):
        w=170-k*26; yy=-k*90
        v.P(f'M{-w} {yy-62}Q0 {yy-98} {w} {yy-62}L{w*.55:.0f} {yy-92}H{-w*.55:.0f}Z',PGREEN)
    v.R(-4,-560,8,140,WOOD); v.C(0,-560,8,TERRA)
    v.end()
pagoda(150,1030,1.0)
# the scaffold tower in the right column
def scaffold(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' stroke='{DWOOD}' stroke-width='8' stroke-linecap='round'")
    v.R(-110,-520,220,520,'#c9b691',"stroke='none'")
    for k in range(6): v.R(-110,-520+k*90,220,14,'#a99572',"stroke='none'")
    for dx in (-130,-40,40,130): v.P(f'M{dx} 0V-600','none')
    for yy in range(-560,0,90): v.P(f'M-140 {yy}H140','none'); v.P(f'M-130 {yy}L-40 {yy+90}M40 {yy}L130 {yy+90}','none',"stroke-width='5'")
    v.P('M0 -600V-700M0 -700L60 -640','none'); v.C(60,-620,12,'#d9a441',"stroke='none'")
    v.end()
    for k,(px,py) in enumerate([(-80,-470),(60,-380),(-20,-200),(90,-110)]):
        v.C(x+px*s,y+py*s-34,12,'#c89a72'); v.R(x+px*s-12,y+py*s-22,24,36,[TERRA,'#e0b84a',PGREEN,'#7a6aa8'][k],"rx='6'")
scaffold(1460,1120,1.0)
v.save('world-wonders')
