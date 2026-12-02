# Soft fan: the box's fan of eras in pale colours, one landmark silhouette per side ray, the brass watch below.
import os, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
INK='#3a2457'; CREAM='#fdf4d2'; GOLD='#e0b44c'; BRASS='#a8802c'
# landmarks are drawn in one colour (plus a highlight) with the origin at the base centre
def at(v,x,y,s,fill,rot=0,extra=''): v.g(f"transform='translate({x} {y}) rotate({rot}) scale({s})' fill='{fill}' {extra}")
# ---- landmark silhouettes, one colour each, origin at the base centre ----
def pyramid(v,c,hi):
    v.P('M-150 0L0 -170 150 0Z',c); v.P('M0 -170L150 0H30Z',hi); v.P('M70 0L135 -80 200 0Z',c)
def ship(v,c,hi):
    v.P('M-130 -52Q-90 16 0 18Q96 16 130 -58C152 -86 126 -108 116 -90C130 -80 118 -62 104 -46Q0 -22 -104 -48C-122 -66 -128 -88 -112 -98C-134 -110 -150 -80 -130 -52Z',c)
    v.R(-5,-222,10,185,c); v.P('M-74 -208Q0 -188 74 -208L64 -96Q0 -78 -64 -96Z',c)
    for x in (-42,0,42): v.R(x-8,-198,16,100,hi)
def balloon(v,c,hi):
    v.P('M0 -200C70 -200 100 -150 90 -100C82 -58 40 -34 20 -14H-20C-40 -34 -82 -58 -90 -100C-100 -150 -70 -200 0 -200Z',c)
    v.P('M0 -200C28 -194 40 -146 36 -102C32 -62 18 -34 10 -14H-10C-18 -34 -32 -62 -36 -102C-40 -146 -28 -194 0 -200Z',hi)
    v.P('M-18 -14L-16 14M18 -14L16 14','none',f"stroke='{c}' stroke-width='4'"); v.R(-22,14,44,30,c,"rx='5'")
def wheel(v,c,hi):
    v.C(0,-170,118,'none',f"stroke='{c}' stroke-width='11'"); v.C(0,-170,92,'none',f"stroke='{c}' stroke-width='4'")
    for i in range(12):
        a=math.radians(i*30); x,y=118*math.cos(a),-170+118*math.sin(a)
        v.P(f'M0 -170L{x:.0f} {y:.0f}','none',f"stroke='{c}' stroke-width='4'"); v.R(f'{x-12:.0f}',f'{y-2:.0f}',24,20,hi,"rx='5'")
    v.C(0,-170,15,c); v.P('M0 -170L-70 0M0 -170L70 0','none',f"stroke='{c}' stroke-width='11'")
def rocket(v,c,hi):
    v.P('M0 -230C46 -190 46 -100 32 -40H-32C-46 -100 -46 -190 0 -230Z',c); v.P('M-32 -90L-66 -20 -30 -44ZM32 -90L66 -20 30 -44Z',c)
    v.C(0,-140,17,hi); v.P('M-20 -36C-18 -6 0 6 0 30C0 6 18 -6 20 -36Z',hi)
def biplane(v,c,hi):
    v.R(-105,-52,190,16,c,"rx='8'"); v.R(-95,14,180,16,c,"rx='8'"); v.P('M-70 -36V14M-18 -36V14M40 -36V14','none',f"stroke='{c}' stroke-width='5'")
    v.P('M-120 -6H70Q96 -4 96 6Q70 18 -110 10L-142 -28H-120Z',hi); v.R(102,-30,7,70,c)
def palm(v,c,hi):
    v.P('M-8 0C8 -70 4 -120 18 -160L30 -156C18 -108 20 -60 12 0Z',c)
    for d in ['C-14 -204 -52 -194 -66 -162 -34 -176 -8 -170 24 -158','C12 -214 -24 -230 -56 -210 -34 -200 -16 -180 24 -158','C44 -214 82 -206 88 -170 64 -180 48 -178 24 -158','C56 -184 84 -158 80 -130 62 -154 46 -160 24 -158']: v.P('M24 -158'+d+'Z',c)
def draw(v,f,x,y,s,c,hi,rot=0):
    at(v,x,y,s,c,rot); f(v,c,hi); v.end()
def watch(v,x,y,r):
    v.C(x,y,r,GOLD,f"stroke='{INK}' stroke-width='4'"); v.C(x,y,r*.9,BRASS); v.C(x,y,r*.82,CREAM,f"stroke='{INK}' stroke-width='3'")
    for i in range(60):
        a=math.radians(i*6); r0=r*(.68 if i%5==0 else .73)
        v.P(f'M{x+r0*math.cos(a):.0f} {y+r0*math.sin(a):.0f}L{x+r*.77*math.cos(a):.0f} {y+r*.77*math.sin(a):.0f}','none',f"stroke='{INK}' stroke-width='{4 if i%5==0 else 1.5}'")
    v.P(f'M{x} {y}L{x-r*.48:.0f} {y-r*.4:.0f}M{x} {y}L{x+r*.6:.0f} {y-r*.28:.0f}','none',f"stroke='{INK}' stroke-width='{r*.035:.0f}' stroke-linecap='round'"); v.C(x,y,r*.05,INK)
def travellers(v,x,y,c,s=1):
    for dx,k in [(-48,.9),(0,1.05),(48,.95)]:
        at(v,x+dx*s,y,k*s,c); v.C(0,-78,13,c); v.P('M-18 -62H18L22 -18 12 -20 15 4H4L0 -22 -4 4H-15L-12 -20 -22 -18Z',c); v.end()


v=S('#fdf6de'); CX,CY=800,1270
def wedge(a,b,f):
    A,B=math.radians(a),math.radians(b)
    v.P(f'M{CX} {CY}L{CX+1900*math.cos(A):.0f} {CY+1900*math.sin(A):.0f}L{CX+1900*math.cos(B):.0f} {CY+1900*math.sin(B):.0f}Z',f)
for a,b,f in [(180,204,'#f8dcb8'),(206,230,'#c5e3da'),(232,255,'#f4cdd0'),(285,308,'#d6e8c6'),(310,334,'#c8dfee'),(336,360,'#dccfe8')]: wedge(a,b,f)
wedge(258,282,'#fbeec0')
draw(v,biplane,125,370,.8,'#c66a7a','#e0929e',-9); draw(v,pyramid,115,810,.8,'#4a9c92','#6fb7ad'); draw(v,palm,205,815,.65,'#4a9c92','#6fb7ad')
draw(v,ship,135,1100,.85,'#d5894a','#f8dcb8')
draw(v,balloon,1475,470,.95,'#6f9f5c','#b4d4a0'); draw(v,wheel,1490,860,.8,'#4a86ac','#8fbad6'); draw(v,rocket,1480,1115,.85,'#7e62a0','#c3b0d8',28)
watch(v,CX,CY,290); travellers(v,CX,980,INK)
v.save('trekking-through-history')
