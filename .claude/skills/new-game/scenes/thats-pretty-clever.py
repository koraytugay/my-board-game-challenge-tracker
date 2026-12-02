import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
v=S('#0b1522'); random.seed(3)
# flat light rays from the middle, like the box
for i in range(30):
    a=math.radians(i*12); b=math.radians(i*12+4.5)
    v.P(f'M800 620L{800+1500*math.cos(a):.0f} {620+1500*math.sin(a):.0f} {800+1500*math.cos(b):.0f} {620+1500*math.sin(b):.0f}Z','#0f2236')
v.C(800,620,420,'#10283f'); v.C(800,620,270,'#143350')
# the score sheet rows along the bottom
cols=['#e8b814','#2a78c8','#3a9a4a','#e07a1c','#8a3fb0']
v.P('M-60 960L1660 960 1660 1200 -60 1200Z','#13283d')
for r,c in enumerate(cols):
    y=978+r*45; v.R(-20,y,1640,39,c,"rx='10' opacity='.9'")
    for i in range(31):
        x=6+i*52
        v.R(x,y+5,38,29,'#f3f8fc',"rx='6'")
        if random.random()<.38: v.P(f'M{x+10} {y+11}l18 17M{x+28} {y+11}l-18 17','none',"stroke='#0b1522' stroke-width='4' stroke-linecap='round'")
        else: v.C(x+19,y+19.5,4,c)
PIPS={1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,-1),(-1,1),(1,1)],5:[(-1,-1),(1,-1),(0,0),(-1,1),(1,1)],6:[(-1,-1),(1,-1),(-1,0),(1,0),(-1,1),(1,1)]}
def die(x,y,s,face,top,side,pip,rot,n,t,r):
    v.g(f"transform='translate({x} {y}) rotate({rot}) scale({s})' stroke='#06101c' stroke-width='3' stroke-linejoin='round'")
    A=math.cos(math.radians(30))*100; B=50
    def f(o,u,w,fill,num):
        v.P(f'M{o[0]} {o[1]}l{u[0]} {u[1]} {w[0]} {w[1]} {-u[0]} {-u[1]}Z',fill)
        v.g(f"transform='matrix({u[0]/100} {u[1]/100} {w[0]/100} {w[1]/100} {o[0]} {o[1]})'")
        for px,py in PIPS[num]: v.C(50+px*27,50+py*27,10.5,pip,"stroke='none'")
        v.end()
    f((0,-100),(A,B),(-A,B),top,t); f((-A,-50),(A,B),(0,100),face,n); f((0,0),(A,-B),(0,100),side,r)
    v.end()
K='#14202c'; W='#ffffff'
die(115,520,1.35,'#eab912','#f9d95a','#b8890a',K,-14,5,3,6)
die(1480,420,1.05,'#e8eef4','#ffffff','#b8c6d4',K,18,6,2,4)
die(175,930,1.05,'#2a78c8','#58a4ee','#1b548f',W,12,3,6,1)
die(1455,810,1.45,'#2f9a52','#5cc47c','#1f6c38',W,-10,4,5,2)
die(300,1115,.85,'#8a3fb0','#b468d8','#5f2a7c',W,-26,2,4,6)
die(1255,1110,.9,'#e0661c','#f6924a','#a8460e',K,22,5,1,3)
die(800,1150,.95,'#eab912','#f9d95a','#b8890a',K,8,4,6,2)
die(545,1180,.65,'#e8eef4','#ffffff','#b8c6d4',K,-8,1,3,5)
die(1050,1175,.62,'#2a78c8','#58a4ee','#1b548f',W,-18,6,4,2)
def star(x,y,r):
    v.P(f'M{x} {y-r}Q{x} {y} {x+r} {y}Q{x} {y} {x} {y+r}Q{x} {y} {x-r} {y}Q{x} {y} {x} {y-r}Z','#dff4ff')
for x,y,r in [(250,330,22),(1350,610,18),(70,760,14),(1560,250,16),(360,820,10),(1240,330,12),(330,520,9),(1300,930,15)]: star(x,y,r)
v.save('thats-pretty-clever')
