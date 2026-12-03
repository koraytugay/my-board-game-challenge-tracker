import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: black, cyan L with a deep-blue side; the piece colours for the other shapes
BG='#000309'
COL={'y':('#f2c230','#a8830f'),'g':('#42b96a','#257a42'),'o':('#f08a2c','#a85712'),'b':('#0f8ab5','#03445f'),'v':('#9b6ee0','#5e3c99'),'r':('#e04a5a','#8f2532')}
v=S(BG); random.seed(260180)
# faint dot grid like a puzzle board
for x in range(20,1600,40):
    for y in range(20,1200,40): v.C(x,y,1.6,'#0b1a26')
U=40
def piece(cells,x,y,s,col,rot=0):
    """flat extruded polyomino: a darker copy offset down-right, then the faces"""
    f,d=COL[col]
    v.g(f"transform='translate({x} {y}) rotate({rot}) scale({s})'")
    for cx,cy in cells: v.R(cx*U+10,cy*U+10,U,U,d)
    for cx,cy in cells: v.R(cx*U,cy*U,U,U,f,f"stroke='{BG}' stroke-width='3'")
    v.end()
def puzzle(x,y,s,white,holes,rot=0):
    """a puzzle card with a recessed area (holes) and its point value"""
    v.g(f"transform='translate({x} {y}) rotate({rot}) scale({s})'")
    v.R(8,8,220,300,'#02060b',"rx='14'")
    v.R(0,0,220,300,'#eef3f6' if white else '#1a1f26',f"rx='14' stroke='{'#9fb3c0' if white else '#3a4552'}' stroke-width='4'")
    for hx,hy in holes: v.R(40+hx*36,60+hy*36,36,36,'#c9d6de' if white else '#0b0f14',f"stroke='{'#9fb3c0' if white else '#3a4552'}' stroke-width='2'")
    v.C(186,34,18,'#f2c230' if white else '#9b6ee0')
    v.end()
L=[(0,0),(0,1),(0,2),(1,2)]; T=[(0,0),(1,0),(2,0),(1,1)]; S4=[(1,0),(2,0),(0,1),(1,1)]; I4=[(0,0),(1,0),(2,0),(3,0)]; O4=[(0,0),(1,0),(0,1),(1,1)]
I2=[(0,0),(1,0)]; I3=[(0,0),(0,1),(0,2)]; V3=[(0,0),(0,1),(1,1)]; ONE=[(0,0)]
# left column
puzzle(30,620,1.0,True,[(0,0),(1,0),(1,1),(2,1),(1,2),(2,2),(0,3)],-6)
piece(L,90,300,1.4,'b',-8); piece(V3,40,520,1.1,'o',10); piece(ONE,200,470,1.2,'y'); piece(I3,190,170,1.0,'g',12)
# right column
puzzle(1350,600,1.0,False,[(0,0),(0,1),(1,1),(2,1),(2,2),(1,3),(2,3),(0,2)],7)
piece(T,1380,300,1.3,'v',8); piece(I2,1490,500,1.2,'g',-12); piece(S4,1420,180,1.0,'r',-6); piece(ONE,1340,470,1.1,'y')
# bottom row: pieces scattered across the table, a few cards
for args in [(I4,300,1080,1.1,'b',4),(O4,520,1100,1.0,'r',-8),(L,700,1040,1.0,'o',-80),(ONE,880,1120,1.0,'y',0),(T,980,1080,1.0,'g',6),(I2,1180,1110,1.1,'v',-10),(V3,420,980,.9,'y',14),(I3,1100,990,.9,'r',-70)]:
    piece(*args)
puzzle(560,960,.7,True,[(0,0),(1,0),(2,0),(2,1),(0,1)],-14); puzzle(860,950,.7,False,[(0,0),(1,0),(1,1),(1,2),(2,2),(0,2)],12)
v.save('project-l')
