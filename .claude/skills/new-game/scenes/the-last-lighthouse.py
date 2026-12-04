import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: storm slate and violet bands, lamp-glow yellow, pale stone, ink; flat bands and translucent beams
STORM,CLOUD,CLOUD2,SEA,SEA2,ROCK,STONE,DSTONE,GLOW,INK,TENT='#4a4452','#5a5462','#6a6372','#3a3542','#2e2a36','#24202a','#d8d0c0','#a89f92','#f2d27a','#2a2630','#3e3346'
v=S(STORM); random.seed(378117)
for y,c in [(120,CLOUD),(300,CLOUD2),(470,CLOUD)]: v.P(f'M0 {y}'+''.join('q100 -50 200 0t200 0' for _ in range(4))+f'V{y+140}H0Z',c,"opacity='.7'")
# the lamp's beams from the lighthouse in the right column, flat translucent wedges
LX,LY=1400,430
v.P(f'M{LX} {LY}L0 180V420Z',GLOW,"opacity='.16'"); v.P(f'M{LX} {LY}L1600 330V520Z',GLOW,"opacity='.22'")
v.C(LX,LY,110,GLOW,"opacity='.25'")
# sea bands
v.R(0,780,1600,420,SEA); v.P('M0 900'+''.join('q50 -20 100 0t100 0' for _ in range(8))+'V1200H0Z',SEA2)
# the rock and the lighthouse
v.P('M1240 820Q1300 740 1420 740T1600 790V860H1240Z',ROCK)
v.P(f'M{LX-60} 780L{LX-40} 480H{LX+40}L{LX+60} 780Z',STONE,f"stroke='{INK}' stroke-width='5'")
for y in (560,660): v.P(f'M{LX-50} {y}H{LX+50}','none',f"stroke='{DSTONE}' stroke-width='6'")
v.R(LX-58,460,116,20,INK); v.R(LX-34,390,68,72,GLOW,f"stroke='{INK}' stroke-width='5'")
v.P(f'M{LX-44} 392L{LX} 340 {LX+44} 392Z',INK); v.R(LX-3,316,6,26,INK)
v.R(LX-120,720,80,60,DSTONE,f"stroke='{INK}' stroke-width='4'"); v.P(f'M{LX-128} 722L{LX-80} 690 {LX-32} 722Z',INK)
# tentacles rising in the left column
def tentacle(x,h,bend,w):
    v.P(f'M{x-w} 1200C{x-w} {1200-h*.4} {x+bend} {1200-h*.6} {x+bend*.4} {1200-h}C{x+bend} {1200-h*.62} {x+w} {1200-h*.4} {x+w} 1200Z',TENT,f"stroke='{INK}' stroke-width='5'")
    for k in range(4): v.C(x+bend*(.1+k*.08),1200-h*(.25+k*.15),9-k,DSTONE)
tentacle(120,620,160,46); tentacle(300,420,-120,36); tentacle(1580,300,-120,34)
# gulls
for x,y in [(220,240),(280,210),(1520,160)]: v.P(f'M{x-16} {y}q8 -10 16 0q8 -10 16 0','none',f"stroke='{STONE}' stroke-width='4' stroke-linecap='round'")
v.save('the-last-lighthouse')
