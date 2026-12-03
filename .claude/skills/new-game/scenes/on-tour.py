import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: off-white cover, the disc's bands, mint van, black lettering
BG,MINT,DMINT,LIME,PALE,MARI,ORA,RED,DRED,INK,CREAM,ROAD='#fdfefb','#8bd28e','#5fae6e','#9bca77','#dae581','#ffb407','#e68909','#eb3613','#b8280c','#14110f','#fff8e6','#5b5550'
v=S(BG); random.seed(251412)
# the big striped disc, low in the frame, bands clipped to the circle
v.a("<clipPath id='d'><circle cx='800' cy='1150' r='640'/></clipPath><g clip-path='url(#d)'>")
bands=['#c9ecd2',MINT,'#bfe08f',PALE,'#ffd36b',MARI,ORA,'#f06a2e',RED,DRED]
for k,c in enumerate(bands): v.P(f'M0 {510+k*70}C300 {480+k*70} 500 {540+k*70} 800 {510+k*70}S1300 {480+k*70} 1600 {510+k*70}V1200H0Z',c)
# faint skylines inside the disc, like the box
for x in range(180,1420,26):
    h=random.choice([30,50,70,90,40,110]); v.R(x,690-h,20,h,'#a9dcb1')
v.end()
v.a("<circle cx='800' cy='1150' r='640' fill='none' stroke='#14110f' stroke-width='6' stroke-dasharray='2 18' stroke-linecap='round'/>")
# road
v.P('M0 1090C400 1060 1200 1060 1600 1090V1200H0Z',ROAD)
for x in range(20,1600,110): v.R(x,1128,60,10,CREAM,"rx='5'")
# the tour route: numbered stops joined by a dashed line, along both sides
def stop(x,y,n,circled=False):
    v.C(x,y,30,BG,f"stroke='{INK}' stroke-width='4'")
    if circled: v.C(x,y,38,'none',f"stroke='{RED}' stroke-width='4'")
    v.a(f"<text x='{x}' y='{y+10}' font-family='sans-serif' font-weight='700' font-size='28' text-anchor='middle' fill='{INK}'>{n}</text>")
R=[(70,380,12),(160,500,23),(90,640,31),(180,780,45),(1440,820,56),(1520,680,64),(1430,540,77),(1530,400,88)]
DASH=f"stroke='{INK}' stroke-width='5' stroke-dasharray='14 12' stroke-linecap='round'"
v.P('M'+'L'.join(f'{x} {y}' for x,y,_ in R[:4]),'none',DASH); v.P('M'+'L'.join(f'{x} {y}' for x,y,_ in R[4:]),'none',DASH)
for k,(x,y,n) in enumerate(R): stop(x,y,n,k in (1,5))
def star(x,y,r,f): v.P('M'+'L'.join(f'{x+(r if i%2==0 else r*.45)*math.sin(math.pi*i/5):.1f} {y-(r if i%2==0 else r*.45)*math.cos(math.pi*i/5):.1f}' for i in range(10))+'Z',f,f"stroke='{INK}' stroke-width='3'")
star(260,900,30,MARI); star(1340,940,30,MARI)
# the mint camper van, big in the left column
def van(x,y,s,flip=1):
    v.g(f"transform='translate({x} {y}) scale({s*flip} {s})' stroke='{INK}' stroke-width='5' stroke-linejoin='round'")
    v.P('M-170 -20V-120Q-170 -190 -100 -190H120Q170 -190 180 -120L190 -20Z',CREAM)
    v.P('M-172 -95H188L190 -20H-170Z',MINT)
    v.P('M-140 -175H-40V-120H-150Q-150 -160 -140 -175Z','#cfeef2'); v.R(-20,-175,80,55,'#cfeef2'); v.P('M80 -175H130Q160 -170 168 -120H80Z','#cfeef2')
    v.P('M-10 -95q30 30 60 0','none'); v.C(20,-62,16,CREAM)
    v.R(-180,-28,380,16,'#e9e3d3',"rx='6'")
    for wx in (-110,120): v.C(wx,-12,34,INK); v.C(wx,-12,15,'#d9d3c3')
    v.C(176,-60,12,MARI)
    v.end()
van(170,1120,.95)
# luggage and a guitar on the roof rack
v.R(70,904,60,30,RED,f"rx='6' stroke='{INK}' stroke-width='4'"); v.R(140,898,50,36,MARI,f"rx='6' stroke='{INK}' stroke-width='4'")
# an amp and a guitar on the right
def amp(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' stroke='{INK}' stroke-width='5'")
    v.R(-100,-200,200,200,INK,"rx='12'"); v.R(-86,-186,172,40,'#3a342f',"rx='6'")
    for k in range(4): v.C(-60+k*40,-166,6,MARI,"stroke='none'")
    v.C(0,-70,62,'#3a342f'); v.C(0,-70,40,'#2a2420'); v.C(0,-70,12,'#5a524a')
    v.end()
def guitar(x,y,s,rot):
    v.g(f"transform='translate({x} {y}) rotate({rot}) scale({s})' stroke='{INK}' stroke-width='5' stroke-linejoin='round'")
    v.R(-12,-330,24,230,'#8a5a34'); v.R(-22,-370,44,46,INK,"rx='8'")
    v.P('M0 -110C-60 -120 -90 -70 -70 -30C-100 20 -80 80 0 80C80 80 100 20 70 -30C90 -70 60 -120 0 -110Z',RED)
    v.C(0,-30,18,INK); v.R(-26,20,52,10,INK)
    v.end()
amp(1450,1110,1.05); guitar(1310,1100,.9,-14)
# music notes floating at the sides
def note(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})'"); v.a(f"<ellipse cx='0' cy='0' rx='16' ry='12' fill='{INK}' transform='rotate(-20)'/>"); v.R(12,-64,6,64,INK); v.P('M18 -64q24 10 22 34q-6 -18 -22 -18Z',INK); v.end()
for x,y,s in [(330,560,1),(300,700,.8),(1290,640,.9),(1310,480,1.1)]: note(x,y,s)
v.save('on-tour')
