# Home page background: quiet, unnamed game shelves down the sides. Run: python3 home.py (writes css/home.svg).
import os, math, random
HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'lib.py')).read())
INK='#2a2140'; ST=f"stroke='{INK}' stroke-width='3.5' stroke-linejoin='round' stroke-linecap='round'"
PIPS={1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,-1),(-1,1),(1,1)],5:[(-1,-1),(1,-1),(0,0),(-1,1),(1,1)],6:[(-1,-1),(1,-1),(-1,0),(1,0),(-1,1),(1,1)]}
def die(v,x,y,s,f,pip,rot,n):
    v.g(f"transform='translate({x} {y}) rotate({rot}) scale({s})' {ST}")
    v.R(-34,-28,72,72,'#00000033',"rx='15' stroke='none'"); v.R(-38,-38,72,72,f,"rx='15'")
    for a,b in PIPS[n]: v.C(-2+a*18,-2+b*18,6.5,pip,"stroke='none'")
    v.end()
def meeple(v,x,y,s,f,rot=0):
    d='M0 -46C14 -46 20 -34 17 -24C32 -18 48 -10 46 2C42 12 28 8 20 8C28 22 40 34 36 44H10L0 28 -10 44H-36C-40 34 -28 22 -20 8C-28 8 -42 12 -46 2C-48 -10 -32 -18 -17 -24C-20 -34 -14 -46 0 -46Z'
    v.g(f"transform='translate({x} {y}) rotate({rot}) scale({s})' {ST}"); v.P(d,'#00000033',"transform='translate(6 7)' stroke='none'"); v.P(d,f); v.end()

# ---------- 3: quiet game shelves ----------
v=S('#f1e9db'); random.seed(31)
SOFT=['#7d93a8','#a8bba0','#c9a98a','#b58f96','#d6c08e','#8fa9a4','#9d94ae']
LINE="stroke='#6e6258' stroke-width='3' stroke-linejoin='round'"
def shelf(x0,x1,y): v.R(x0,y,x1-x0,22,'#bd9d78',LINE+" rx='3'")
def spines(x,base,n):
    for i in range(n):
        w=random.randrange(30,42); h=random.randrange(140,190); f=random.choice(SOFT)
        v.R(x,base-h,w,h,f,"rx='4' "+LINE); v.R(x+4,base-h+16,w-8,8,'#f1e9db'); v.R(x+4,base-28,w-8,8,'#f1e9db'); x+=w+4
def stack(x,base,n):
    for k in range(n):
        w=150-k*16; base-=34; v.R(x+(150-w)/2,base,w,32,random.choice(SOFT),"rx='5' "+LINE); v.R(x+75-18,base+12,36,8,'#f1e9db',"rx='4'")
def plant(x,base):
    v.g(f"transform='translate({x} {base})' {LINE}")
    for d in ['M0 -60C-70 -80 -80 -150 -60 -170C-30 -140 -10 -110 0 -60Z','M0 -60C70 -80 84 -140 66 -166C34 -140 12 -108 0 -60Z','M0 -60C-30 -110 -20 -180 4 -196C28 -170 26 -110 0 -60Z']: v.P(d,'#8fab90')
    v.P('M-40 -62H40L29 0H-29Z','#c98d6d'); v.R(-46,-72,92,16,'#d49c7c',"rx='5'"); v.end()
for y in (500,800,1100): shelf(-20,225,y); shelf(1375,1620,y)
spines(18,500,4); plant(1490,500)
stack(40,800,3); spines(1415,800,4)
plant(105,1100); stack(1410,1100,2)
die(v,1485,1000,.75,'#f8f3ea','#6e6258',0,5); meeple(v,115,664,.7,'#b58f96')
open(os.path.join(HERE,'../../../../css/home.svg'),'w').write(''.join(v.o)+'</svg>')
