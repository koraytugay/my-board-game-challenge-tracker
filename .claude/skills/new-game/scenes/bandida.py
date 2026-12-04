import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: teal sky, pink dusk band, red mesas, plum earth with copper strata, cream moon, the tunnel and ladder
TEAL,TEAL2,PINK,MESA,DMESA,EARTH,STRATA,TUN,CREAM,WOOD='#2fb5a8','#4ec2b4','#e8b4ae','#c8583a','#a8442e','#2a1e24','#67342c','#140e12','#f4eadc','#c89a5a'
v=S(TEAL); random.seed(299571)
v.R(0,300,1600,140,TEAL2); v.R(0,440,1600,160,PINK)
v.C(1400,180,70,CREAM); v.C(1380,160,10,'#e4d6c2'); v.C(1420,200,14,'#e4d6c2')
for x,y in [(140,120),(300,210)]: v.R(x-80,y-14,160,28,CREAM,"rx='14'")
# red mesas across the horizon, taller at the sides
v.P('M0 600V460L90 440 130 470 260 470 300 520 420 600Z',MESA); v.P('M1600 600V430L1500 420 1460 470 1320 480 1260 600Z',MESA)
v.P('M380 600L460 540H620L680 600Z',DMESA); v.P('M920 600L980 550H1120L1200 600Z',DMESA)
# a saguaro silhouette on the left
v.R(200,330,22,140,'#5c2c2e',"rx='11'"); v.R(170,370,16,60,'#5c2c2e',"rx='8'"); v.R(170,414,40,14,'#5c2c2e',"rx='7'")
# plum earth with copper strata
v.R(0,600,1600,600,EARTH)
for y in range(650,1200,80): v.P(f'M0 {y}'+''.join('q40 -14 80 0t80 0' for _ in range(10)),'none',f"stroke='{STRATA}' stroke-width='14'")
# a tunnel under the right column leading up a ladder; another under the left
v.P('M1500 1200V880H1320V1100','none',f"stroke='{TUN}' stroke-width='70' stroke-linejoin='round'")
v.P('M100 1200V820H280V1000','none',f"stroke='{TUN}' stroke-width='70' stroke-linejoin='round'")
for x in (1478,1522): v.R(x-5,610,10,290,WOOD)
for y in range(630,900,40): v.R(1473,y,54,8,WOOD)
v.save('bandida')
