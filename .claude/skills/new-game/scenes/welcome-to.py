import os
G=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../games/welcome-to')
INK,TEAL,RED,MUST,CREAM,BLUE,GREEN,PINK,MINT='#243b5e','#2f8f8d','#c8302e','#e8b04a','#fbf3dc','#7fb8cc','#7da66a','#e9a595','#a8d0bf'
o=["<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1600 1200' preserveAspectRatio='xMidYMax slice'>"]
def R(x,y,w,h,f,extra=''): o.append(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{f}' {extra}/>")
def P(d,f,extra=''): o.append(f"<path d='{d}' fill='{f}' {extra}/>")
def C(x,y,r,f,extra=''): o.append(f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' {extra}/>")
R(0,0,1600,1200,'#f3e8c9')
# faint architect's grid
o.append("<path d='"+''.join(f'M{x} 0V1200' for x in range(40,1600,80))+''.join(f'M0 {y}H1600' for y in range(40,1200,80))+"' stroke='#e9dbb4' stroke-width='1.5' fill='none'/>")
# sun and clouds
C(1275,450,58,'#f2cd7a')
for x,y,s in [(190,330,1),(1210,200,.7),(420,170,.6)]:
    o.append(f"<g transform='translate({x} {y}) scale({s})' fill='#fffaec'><rect x='-90' y='0' width='180' height='44' rx='22'/><circle cx='-30' cy='4' r='34'/><circle cx='28' cy='-4' r='42'/></g>")
# hills
P('M0 660C220 560 420 640 640 610S1080 530 1300 600 1520 600 1600 570V1200H0Z','#c9d6ad')
def house(x,y,s,wall,roof,door,kind):
    o.append(f"<g transform='translate({x} {y}) scale({s})' stroke='{INK}' stroke-width='3' stroke-linejoin='round'>")
    if kind=='gable':
        R(48,-185,24,60,'#b9694f'); R(-100,-100,200,100,wall); P('M-122 -96L0 -178 122 -96Z',roof)
        R(-22,-66,44,66,door); R(-80,-72,40,36,CREAM); R(40,-72,40,36,CREAM); P('M-60 -72V-36M-80 -54H-40M60 -72V-36M40 -54H80','none'); C(0,-122,13,CREAM)
    elif kind=='ranch':
        R(-130,-82,260,82,wall); P('M-150 -80L-96 -128H96L150 -80Z',roof)
        R(-108,-62,76,38,CREAM); P('M-70 -62V-24','none'); R(-8,-62,36,62,door); R(46,-60,70,60,CREAM); P('M46 -45H116M46 -30H116M46 -15H116','none')
    else:  # butterfly roof
        R(-105,-96,210,96,wall); P('M-132 -142L-8 -100 132 -156 132 -138 -8 -82 -132 -124Z',roof)
        R(-84,-72,96,48,BLUE); P('M-52 -72V-24M-20 -72V-24','none'); R(38,-68,40,68,door)
    o.append('</g>')
# far row
for x,y,s,w,r,d,k in [(110,668,.55,PINK,INK,TEAL,'gable'),(300,672,.5,MINT,RED,CREAM,'ranch'),(520,650,.5,'#f0d28c',TEAL,RED,'butterfly'),(760,640,.55,CREAM,RED,TEAL,'gable'),(1010,622,.5,BLUE,INK,MUST,'ranch'),(1250,636,.55,PINK,TEAL,CREAM,'butterfly'),(1480,628,.55,'#f0d28c',RED,TEAL,'gable')]:
    house(x,y,s,w,r,d,k)
# lawns
P('M0 700C300 650 600 710 900 680S1350 660 1600 690V1200H0Z','#b3c98f')
def tree(x,y,s):
    o.append(f"<g transform='translate({x} {y}) scale({s})' stroke='{INK}' stroke-width='3'><rect x='-7' y='-50' width='14' height='50' fill='#a8744c'/><circle cx='0' cy='-82' r='46' fill='{GREEN}'/></g>")
def palm(x,y,s,flip=1):
    o.append(f"<g transform='translate({x} {y}) scale({s*flip} {s})' stroke='{INK}' stroke-width='3' stroke-linejoin='round'>")
    P('M-14 0C2 -90 4 -190 26 -280L44 -276C28 -180 26 -90 18 0Z','#b98558')
    for d in ['C-20 -340 -90 -330 -125 -270 -80 -292 -30 -290 35 -278','C0 -370 -60 -400 -120 -372 -70 -362 -20 -330 35 -278','C20 -360 60 -405 130 -390 90 -370 60 -330 35 -278','C70 -340 140 -330 165 -265 120 -290 80 -290 35 -278','C-5 -300 -50 -270 -62 -205 -35 -245 0 -262 35 -278','C80 -300 110 -265 112 -200 92 -245 65 -262 35 -278']:
        P('M35 -278'+d+'Z',TEAL)
    C(24,-268,11,'#a8744c'); C(46,-266,11,'#a8744c'); o.append('</g>')
for x,y,s in [(200,730,.8),(640,735,.65),(1130,712,.75),(1400,725,.6)]: tree(x,y,s)
# near row
house(150,925,1.15,MINT,RED,MUST,'butterfly'); house(480,915,1.0,'#f0d28c',INK,RED,'gable')
house(800,920,1.05,PINK,TEAL,CREAM,'ranch'); house(1120,915,1.0,BLUE,RED,CREAM,'gable'); house(1450,925,1.15,CREAM,TEAL,RED,'ranch')
palm(40,945,1.5); palm(1560,950,1.55,-1); palm(318,935,.9,-1); palm(1292,935,.95)
# picket fence
for x in range(-10,1610,30): P(f'M{x} 985V940L{x+9} 928 {x+18} 940V985Z','#fffaec',f"stroke='{INK}' stroke-width='2'")
R(0,950,1600,7,'#fffaec'); R(0,970,1600,7,'#fffaec')
# pavement, road
R(0,985,1600,45,'#ded2b4'); R(0,1030,1600,110,'#6d7280'); R(0,1140,1600,60,'#b3c98f')
for x in range(20,1600,130): R(x,1080,70,9,MUST)
# a finned car
def car(x,y,body,flip=1):
    o.append(f"<g transform='translate({x} {y}) scale({flip} 1)' stroke='{INK}' stroke-width='3' stroke-linejoin='round'>")
    P('M-62 -52L-34 -90H38L72 -52Z',body); P('M-48 -54L-28 -80H-2V-54ZM10 -54V-80H32L54 -54Z',BLUE)
    P('M-138 -62L-96 -52H118Q138 -48 138 -20H-124Z',body); C(-76,-18,22,INK); C(82,-18,22,INK); C(-76,-18,8,CREAM); C(82,-18,8,CREAM); o.append('</g>')
car(250,1098,RED); car(1345,1098,TEAL,-1)
o.append('</svg>')
open(G+'/bg.svg','w').write(''.join(o))
