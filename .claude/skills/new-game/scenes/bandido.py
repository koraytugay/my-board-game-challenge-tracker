import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: sunset amber bands, brown mesas, dark earth with wavy strata, cactus green, the tunnels in near-black
SKY1,SKY2,SKY3,MESA,EARTH,STRATA,TUN,CACT,DCACT,CREAM='#f2d49a','#f2c46a','#e8a23a','#8a4a2a','#3a2a22','#6a3a24','#1a1210','#5a9a48','#3f7a34','#f7ecd4'
v=S(SKY1); random.seed(191925)
v.R(0,180,1600,200,SKY2); v.R(0,380,1600,200,SKY3)
for x,y in [(160,140),(1420,120),(1250,260)]: v.R(x-70,y-16,140,32,CREAM,"rx='16'")
# mesas in the side columns
v.P('M0 600V420L120 400 160 440 300 430 360 600Z',MESA); v.P('M1600 600V400L1480 380 1440 430 1300 420 1240 600Z',MESA)
# ground
v.R(0,600,1600,600,EARTH)
for y in range(640,1200,70):
    v.P(f'M0 {y}'+''.join(f'q50 -18 100 0t100 0' for _ in range(8)),'none',f"stroke='{STRATA}' stroke-width='12'")
# tunnels dug under the side columns
v.P('M60 1200V900H260V700','none',f"stroke='{TUN}' stroke-width='70' stroke-linejoin='round'")
v.P('M1540 1200V820H1340V1040H1200','none',f"stroke='{TUN}' stroke-width='70' stroke-linejoin='round'")
# cacti on the horizon
def cactus(x,y,h):
    v.R(x-16,y-h,32,h,CACT,f"rx='16' stroke='{DCACT}' stroke-width='4'"); v.R(x-56,y-h*.75,24,h*.35,CACT,f"rx='12' stroke='{DCACT}' stroke-width='4'"); v.R(x-56,y-h*.45,56,22,CACT,f"rx='11'")
    v.R(x+32,y-h*.85,24,h*.35,CACT,f"rx='12' stroke='{DCACT}' stroke-width='4'"); v.R(x,y-h*.55,56,22,CACT,f"rx='11'")
cactus(150,600,190); cactus(1460,600,160)
v.save('bandido')
