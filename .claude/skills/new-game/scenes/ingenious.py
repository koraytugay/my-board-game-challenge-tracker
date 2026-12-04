import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: black board, dark grey hex cells, six glowing symbol colours
BG,CELL,EDGE='#141416','#1e1e22','#2c2c32'
COLS=['#3ad65a','#f2d23a','#48c8f0','#f0443a','#f08a2a','#d04ad8']
v=S(BG); random.seed(9674)
# a flat-topped hex grid over the whole board
R=56; W=R*math.sqrt(3)
def hexpath(cx,cy,r): return 'M'+' '.join(f'{cx+r*math.cos(math.pi/6+k*math.pi/3):.0f} {cy+r*math.sin(math.pi/6+k*math.pi/3):.0f}' for k in range(6))+'Z'
for row in range(-1,15):
    for col in range(-1,18):
        cx=col*W+(row%2)*W/2; cy=row*R*1.5
        v.P(hexpath(cx,cy,R-4),CELL,f"stroke='{EDGE}' stroke-width='4'")
# glowing symbols placed only in the side columns and the lower band
def symbol(cx,cy,c,kind):
    v.C(cx,cy,44,c,"opacity='.18'")
    if kind==0: v.C(cx,cy,24,c)
    elif kind==1: v.P('M'+' '.join(f'{cx+(26 if i%2==0 else 11)*math.cos(-math.pi/2+i*math.pi/5):.0f} {cy+(26 if i%2==0 else 11)*math.sin(-math.pi/2+i*math.pi/5):.0f}' for i in range(10))+'Z',c)
    elif kind==2: v.C(cx,cy,24,'none',f"stroke='{c}' stroke-width='9'")
    else: v.P(hexpath(cx,cy,24),c)
spots=[]
for row in range(0,14):
    for col in range(0,17):
        cx=col*W+(row%2)*W/2; cy=row*R*1.5
        if (cx<220 or cx>1380) and random.random()<.55: spots.append((cx,cy))
for cx,cy in spots: symbol(cx,cy,random.choice(COLS),random.randrange(4))
v.save('ingenious')
