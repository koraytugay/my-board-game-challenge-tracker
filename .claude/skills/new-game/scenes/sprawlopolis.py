import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: the four zones from above, asphalt roads with dashed lane lines
RES,DRES,PARK,DPARK,COM,DCOM,IND,DIND,ROAD,LANE,INK='#e3a46a','#c98a52','#a9d88a','#7fb860','#8fb8d6','#6a9cc0','#b7b4ad','#99968e','#6e6b64','#f6f4ee','#3c3a36'
v=S(IND); random.seed(251658)
# a grid of city blocks, 400x300, separated by 40px roads
cols=[0,400,800,1200]; rows=[0,300,600,900]
zones=[[RES,PARK,PARK,COM],[COM,PARK,PARK,RES],[IND,RES,COM,IND],[RES,IND,RES,PARK]]
for j,y in enumerate(rows):
    for i,x in enumerate(cols):
        z=zones[j][i]; v.R(x,y,400,300,z)
        if z==RES:
            for k in range(3):
                hx,hy=x+40+k*120,y+70; v.R(hx,hy,80,70,DRES,f"stroke='{INK}' stroke-width='3'"); v.P(f'M{hx} {hy}L{hx+40} {hy+35} {hx+80} {hy}M{hx+40} {hy+35}V{hy+70}','none',f"stroke='{INK}' stroke-width='3'")
                v.C(hx+40,y+210,26,DPARK)
        elif z==COM:
            v.R(x+60,y+60,280,180,DCOM,f"stroke='{INK}' stroke-width='3'"); v.R(x+90,y+90,220,120,COM,f"stroke='{INK}' stroke-width='3'")
            for k in range(3): v.R(x+120+k*60,y+130,30,30,'#dfe9f0',f"stroke='{INK}' stroke-width='2'")
        elif z==IND:
            for k in range(2): v.C(x+110+k*180,y+150,56,DIND,f"stroke='{INK}' stroke-width='3'"); v.C(x+110+k*180,y+150,28,INK)
        else:
            for k in range(6): v.C(x+60+(k%3)*140,y+80+(k//3)*140,36,DPARK)
# the title zone stays calm: the two top-centre blocks are open lawn
v.R(400,0,800,300,PARK)
# roads over the block edges
for x in (400,800,1200): v.R(x-20,0,40,1200,ROAD)
for y in (300,600,900): v.R(0,y-20,1600,40,ROAD)
for x in (400,800,1200): v.P(f'M{x} 0V1200','none',f"stroke='{LANE}' stroke-width='4' stroke-dasharray='22 18'")
for y in (300,600,900): v.P(f'M0 {y}H1600','none',f"stroke='{LANE}' stroke-width='4' stroke-dasharray='22 18'")
# a few cars on the side-column roads
def car(x,y,rot,c):
    v.g(f"transform='translate({x} {y}) rotate({rot})'"); v.R(-22,-12,44,24,c,f"rx='7' stroke='{INK}' stroke-width='3'"); v.R(-6,-9,14,18,'#dfe9f0',"rx='3'"); v.end()
car(120,290,0,'#f2d36a'); car(1480,610,0,'#f6f4ee'); car(1190,1060,90,'#e07a5a'); car(410,1000,90,'#f6f4ee'); car(260,910,0,'#8fb8d6')
v.save('sprawlopolis')
