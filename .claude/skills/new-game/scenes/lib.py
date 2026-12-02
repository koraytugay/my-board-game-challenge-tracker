# Shared helpers for the background scenes. Run a scene with: python3 <slug>.py (writes games/<slug>/bg.svg).
import math, os, random
R_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../games/')
class S:
    def __init__(s,bg):
        s.o=["<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1600 1200' preserveAspectRatio='xMidYMax slice'>"]; s.R(0,0,1600,1200,bg)
    def a(s,x): s.o.append(x)
    def R(s,x,y,w,h,f,e=''): s.a(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{f}' {e}/>")
    def P(s,d,f,e=''): s.a(f"<path d='{d}' fill='{f}' {e}/>")
    def C(s,x,y,r,f,e=''): s.a(f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' {e}/>")
    def g(s,e): s.a(f"<g {e}>")
    def end(s): s.a('</g>')
    def save(s,slug): open(R_+slug+'/bg.svg','w').write(''.join(s.o)+'</svg>')
def cogpath(cx,cy,r,n,depth=.16):
    pts=[]
    for i in range(n):
        for f,k in [(0,1-depth),(.12,1),(.48,1),(.6,1-depth)]:
            a=2*math.pi*(i+f)/n; pts.append((cx+r*k*math.cos(a),cy+r*k*math.sin(a)))
    return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+'Z'
