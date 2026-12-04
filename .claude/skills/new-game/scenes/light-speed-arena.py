import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: deep space purple into magenta haze (flat bands), sky-blue searchlights, laser green/yellow/red, ship yellows
SPACE,PURP,MAG,HAZE,BEAM,INK,LGREEN,LYEL,LRED,SHIP,STEEL,WHITE='#2a1250','#3d1d72','#a01e74','#d40279','#7fc6f5','#1d1036','#46d36a','#ffd23a','#ff3b3b','#f2b134','#c8d2e6','#ffffff'
v=S(SPACE); random.seed(400498)
# flat colour bands from the top down, no gradient
v.P('M0 620Q800 540 1600 620V1200H0Z',PURP); v.P('M0 880Q800 800 1600 880V1200H0Z',MAG); v.P('M0 1060Q800 1000 1600 1060V1200H0Z',HAZE)
# searchlight beams from the bottom corners, flat translucent wedges
for x0,x1,x2 in [(80,-200,260),(1520,1340,1800),(300,520,760),(1300,840,1080)]:
    v.P(f'M{x0} 1200L{x1} 0H{x2}Z',BEAM,"opacity='.16'")
# stars
for i in range(90):
    x,y=random.randrange(0,1600),random.randrange(0,760); v.C(x,y,random.choice([2,2,3,4]),WHITE,f"opacity='{random.choice(['.5','.8','1'])}'")
# the arena tower in the right column
def tower(x,y):
    v.R(x-40,y-620,80,620,STEEL,f"stroke='{INK}' stroke-width='5'")
    for k,w in enumerate([260,220,180]):
        yy=y-560+k*150; v.R(x-w/2,yy,w,70,'#5a4a8a',f"rx='30' stroke='{INK}' stroke-width='5'");
        for j in range(5): v.R(x-w/2+20+j*(w-40)/5,yy+22,(w-40)/5-10,26,LYEL if (j+k)%2 else '#9fdcff',f"rx='4'")
    v.C(x,y-660,44,'#5a4a8a',f"stroke='{INK}' stroke-width='5'"); v.C(x,y-660,20,BEAM)
tower(1460,1200)
# ships trading lasers on the left and right
def ship(x,y,s,rot,c):
    v.g(f"transform='translate({x} {y}) rotate({rot}) scale({s})' stroke='{INK}' stroke-width='5' stroke-linejoin='round'")
    v.P('M-90 0L-40 -40H60L100 0 60 40H-40Z',c); v.R(-20,-26,50,52,'#9fdcff',"rx='14'")
    v.R(-110,-50,60,22,STEEL,"rx='8'"); v.R(-110,28,60,22,STEEL,"rx='8'")
    v.end()
def laser(x1,y1,x2,y2,c,w): v.P(f'M{x1} {y1}L{x2} {y2}','none',f"stroke='{c}' stroke-width='{w}' stroke-linecap='round'"); v.P(f'M{x1} {y1}L{x2} {y2}','none',f"stroke='{WHITE}' stroke-width='{max(2,w//3)}' stroke-linecap='round'")
laser(260,560,0,340,LGREEN,10); laser(150,900,420,1180,LRED,16); laser(1310,700,1600,560,LYEL,12)
ship(220,560,.9,-35,SHIP); ship(130,900,.9,40,'#e0287a'); ship(1300,720,.8,170,'#4fb8f0')
# a burst where a laser hits
def burst(x,y,r,c):
    v.P('M'+' '.join(f'{x+(r if i%2==0 else r*.5)*math.cos(math.pi*i/8):.0f} {y+(r if i%2==0 else r*.5)*math.sin(math.pi*i/8):.0f}' for i in range(16))+'Z',c,f"stroke='{INK}' stroke-width='4'")
burst(40,360,60,LGREEN)
v.save('light-speed-arena')
