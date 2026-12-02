import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
v=S('#4f7fae'); random.seed(8)
for x,y,s in [(180,330,1),(1400,250,.85),(520,230,.55)]:
    v.g(f"transform='translate({x} {y}) scale({s})'"); v.R(-110,0,230,36,'#8fb4d4',"rx='18'"); v.C(-34,4,34,'#8fb4d4'); v.C(30,-4,44,'#8fb4d4'); v.end()
def mountain(x,y,w,base,f,shade,snow):
    v.P(f'M{x-w} {base}L{x-w*.45:.0f} {y+(base-y)*.42:.0f} {x-w*.3:.0f} {y+(base-y)*.48:.0f} {x} {y}L{x+w*.34:.0f} {y+(base-y)*.4:.0f} {x+w*.5:.0f} {y+(base-y)*.36:.0f} {x+w} {base}Z',f)
    v.P(f'M{x} {y}L{x+w*.34:.0f} {y+(base-y)*.4:.0f} {x+w*.5:.0f} {y+(base-y)*.36:.0f} {x+w} {base}H{x+w*.2:.0f}L{x+w*.02:.0f} {y+(base-y)*.5:.0f}Z',shade)
    v.P(f'M{x} {y}L{x+w*.24:.0f} {y+(base-y)*.28:.0f} {x+w*.13:.0f} {y+(base-y)*.26:.0f} {x+w*.09:.0f} {y+(base-y)*.38:.0f} {x-w*.03:.0f} {y+(base-y)*.26:.0f} {x-w*.13:.0f} {y+(base-y)*.37:.0f} {x-w*.15:.0f} {y+(base-y)*.24:.0f} {x-w*.25:.0f} {y+(base-y)*.28:.0f}Z',snow)
mountain(430,520,330,840,'#7f9bbd','#6c86aa','#dfeaf4'); mountain(1130,500,340,840,'#7f9bbd','#6c86aa','#dfeaf4')
mountain(150,330,420,880,'#5d7397','#4a5d80','#f4f8fb'); mountain(1430,300,440,880,'#5d7397','#4a5d80','#f4f8fb'); mountain(800,600,380,860,'#6a84a8','#576f94','#eef4fa')
def pine(x,y,s,f):
    v.P(f'M{x} {y-120*s:.0f}L{x+24*s:.0f} {y-72*s:.0f}H{x+12*s:.0f}L{x+36*s:.0f} {y-34*s:.0f}H{x+20*s:.0f}L{x+46*s:.0f} {y+6*s:.0f}H{x-46*s:.0f}L{x-20*s:.0f} {y-34*s:.0f}H{x-36*s:.0f}L{x-12*s:.0f} {y-72*s:.0f}H{x-24*s:.0f}Z',f)
v.P('M0 760C260 700 520 830 800 810S1340 700 1600 750V1200H0Z','#40685c')
for x in range(-20,1640,34):
    d=abs(x-800)/800; pine(x+random.randrange(-8,8),790-d*45+random.randrange(-12,18),.34+d*.2,'#315449')
v.P('M0 850C300 800 520 880 800 870S1320 810 1600 850V1200H0Z','#2e8199')
for x,y,w in [(330,890,150),(640,930,220),(980,900,170),(1230,945,130),(800,990,120),(480,975,100)]: v.R(x,y,w,6,'#8fd0dc',"rx='3'")
v.P('M700 872L800 905 900 872Z','#5d8ea8'); v.P('M770 874L800 886 830 874Z','#cfe6ee')
for x,s in [(25,2.1),(110,1.6),(190,1.15),(1420,1.2),(1500,1.75),(1585,2.2)]: pine(x,940+s*10,s,'#1f4038')
# meadow with the red autumn brush
v.P('M0 975C220 930 430 1050 760 1035S1320 950 1600 975V1200H0Z','#a88a45')
v.P('M0 1065C280 1015 500 1130 820 1110S1330 1040 1600 1080V1200H0Z','#7d6a35')
for _ in range(150):
    x=random.randrange(0,1600); y=random.randrange(1055,1205)
    v.C(x,y,random.randrange(7,19),random.choice(['#a8382c','#c4513a','#8f2c2a','#d9762f']))
for _ in range(170):
    x=random.randrange(0,1600); y=random.randrange(1000,1190)
    v.P(f'M{x} {y}l{random.randrange(-8,2)} -22M{x} {y}l1 -28M{x} {y}l{random.randrange(2,10)} -20','none',"stroke='#d9b862' stroke-width='3' stroke-linecap='round'")
# the elk
v.g("transform='translate(72 900) scale(.95)'")
B,D,T='#7a5230','#3f2a1c','#d9bd92'
for x,c in [(-92,D),(-52,B),(34,D),(66,B)]: v.P(f'M{x} 40L{x+6} 110 {x} 168H{x+17}L{x+22} 108 {x+30} 40Z',c)
v.P('M-122 -2C-110 -52 -30 -46 20 -40C54 -42 62 -88 82 -122L128 -102C118 -52 116 10 82 52C30 78 -60 70 -100 52C-122 40 -128 20 -122 -2Z',B)
v.P('M-122 -2C-116 -34 -90 -44 -76 -42C-96 -10 -92 30 -100 52C-122 40 -128 20 -122 -2Z',T)
v.P('M52 -52C64 -70 72 -100 82 -122L128 -102C122 -78 116 -40 104 -6C86 -20 66 -34 52 -52Z',D)
v.P('M76 -128C84 -162 122 -166 140 -146L182 -118C188 -104 172 -96 158 -100L120 -102C96 -100 78 -108 76 -128Z',B)
v.P('M158 -100C176 -96 188 -106 182 -118L168 -128Z',D); v.C(126,-134,5,'#1a100a')
v.P('M84 -146L54 -170 90 -164Z',B)
for d in ['M98 -156C70 -200 30 -205 8 -250C-6 -280 -4 -300 6 -318','M72 -194l-6 -52M38 -214l-30 -8M14 -240l-38 -26M2 -284l-26 -22','M120 -158C112 -214 82 -232 80 -272C78 -296 90 -312 104 -322','M108 -204l26 -34M86 -240l24 -22M81 -276l-22 -26']:
    v.P(d,'none',"stroke='#c9a46c' stroke-width='11' stroke-linecap='round' fill-opacity='0'")
v.end()
# a bear by the water and a salmon leaping
v.g("transform='translate(1490 1030) scale(1.05)' fill='#4a3022'")
for x in (-80,-40,40,76): v.R(x,0,30,62,'#4a3022',"rx='12'")
v.a("<ellipse cx='10' cy='-4' rx='108' ry='60'/>"); v.C(-96,-18,44,'#4a3022'); v.C(-120,-56,15,'#4a3022'); v.C(-78,-60,15,'#4a3022')
v.a("<ellipse cx='-124' cy='-4' rx='28' ry='20' fill='#a87c55'/>"); v.C(-146,-8,8,'#1a100a'); v.C(-108,-30,5,'#1a100a'); v.end()
v.g("transform='translate(1190 880) rotate(-28)'")
v.P('M-58 0Q-4 -34 46 -6L72 -24 66 2 74 24 46 8Q-4 32 -58 0Z','#e0705a'); v.P('M-40 8Q0 26 40 6Q0 14 -40 8Z','#f6c0a8'); v.C(-38,-5,4,'#3a1a14'); v.end()
v.R(1150,926,80,5,'#cfeef2',"rx='2'")
# a hawk
v.P('M1290 330Q1320 300 1350 330Q1380 300 1416 322Q1384 322 1354 346Q1320 322 1290 330Z','#3f2a1c')
v.save('cascadia')
