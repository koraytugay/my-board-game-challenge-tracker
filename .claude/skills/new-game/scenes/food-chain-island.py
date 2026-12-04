import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: leaf-pattern forest green border, pale sea blue with lighter ripples, grey island stone, animal oranges and greens
BORDER,LEAF,SEA,RIPPLE,STONE,DSTONE,ORA,DORA,GREEN,DGREEN,GREY,INK,CREAM='#2f6b5a','#477a6b','#d9eaf3','#eaf4f8','#b1a7a0','#958b84','#e8913a','#b8692a','#6f9f77','#4f7f58','#8a8a8c','#332420','#f6ecdc'
v=S(BORDER); random.seed(309110)
# leaf chevrons over the whole border
for y in range(0,1200,40):
    for x in range((y//40%2)*30,1600,60):
        v.P(f'M{x} {y+16}l14 -12M{x} {y+16}l-14 -12M{x} {y+16}v18','none',f"stroke='{LEAF}' stroke-width='5' stroke-linecap='round'")
# the pale sea panel with ripple rings
v.R(90,90,1420,1110,SEA,"rx='36'")
for r in (220,300,380,460):
    v.a(f"<ellipse cx='800' cy='760' rx='{r*1.5}' ry='{r}' fill='none' stroke='{RIPPLE}' stroke-width='18'/>")
# the grey island, low and centred, under the panels
v.P('M520 640C600 560 980 560 1080 640S1140 980 1020 1080S600 1120 520 1020S440 720 520 640Z',STONE)
v.P('M560 700C640 640 960 640 1030 700','none',f"stroke='{DSTONE}' stroke-width='6' stroke-linecap='round'")
# animals in the corners: simple flat creatures
def croc(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' stroke='{INK}' stroke-width='5' stroke-linejoin='round'")
    v.P('M-90 60C-100 -40 -60 -120 0 -130C60 -120 90 -40 80 60Z',GREEN)
    v.P('M-30 -130C-20 -190 60 -190 90 -160L60 -120Z',GREEN); v.C(20,-160,9,CREAM); v.C(22,-160,4,INK)
    for k in range(4): v.P(f'M{-40+k*24} -40l10 18 10 -18','none',f"stroke='{DGREEN}' stroke-width='4'")
    v.P('M60 40Q160 20 150 -80','none',f"stroke='{INK}' stroke-width='5'")
    v.end()
def cat(x,y,s,fur,stripe):
    v.g(f"transform='translate({x} {y}) scale({s})' stroke='{INK}' stroke-width='5' stroke-linejoin='round'")
    v.P('M-70 70C-80 -10 -50 -60 0 -60C50 -60 80 -10 70 70Z',fur)
    v.C(0,-90,52,fur); v.P('M-46 -116L-40 -160 -12 -136ZM46 -116L40 -160 12 -136Z',fur)
    v.P('M-20 -98q6 -6 12 0M8 -98q6 -6 12 0','none',f"stroke='{INK}' stroke-width='4' stroke-linecap='round'")
    v.C(0,-78,6,INK)
    for k in range(3): v.P(f'M{-50+k*8} {-10+k*24}h30','none',f"stroke='{stripe}' stroke-width='8' stroke-linecap='round'")
    v.end()
croc(190,500,1.0); cat(1410,500,1.0,ORA,DORA); cat(210,1060,.95,GREY,'#6a6a6c'); cat(1400,1060,.95,'#c9a27a','#8a6a44')
v.save('food-chain-island')
