import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Dark restyle: midnight indigo sky in flat bands, a haloed moon, fog, black pines, a ruined tower, one lit lantern
NIGHT,NIGHT2,NIGHT3,MOON,HALO,FOG,PINE,PINE2,STONE,GOLD,GLOW,EMBER,INK='#14161f','#1a1c2c','#222538','#e8e2c8','#2e3250','#5a6a7a','#0a0b10','#10121a','#2a2c3a','#e3b24e','#f2d27a','#a8383a','#0e0f18'
v=S(NIGHT); random.seed(470190)
v.R(0,360,1600,300,NIGHT2); v.R(0,660,1600,540,NIGHT3)
for i in range(120):
    x,y=random.randrange(1600),random.randrange(560); v.C(x,y,random.choice([1.5,2,2,3]),MOON,f"opacity='{random.choice(['.3','.5','.8'])}'")
# the moon in the right column, with flat halo rings
for r,o in [(170,'.25'),(130,'.4')]: v.C(1400,230,r,HALO,f"opacity='{o}'")
v.C(1400,230,86,MOON); v.C(1376,206,14,'#d6cfb2'); v.C(1424,256,10,'#d6cfb2'); v.C(1420,200,7,'#d6cfb2')
# a ruined watchtower on a far ridge in the left column
v.P('M0 700Q200 620 420 680T900 720T1600 700V1200H0Z',NIGHT2)
v.P('M150 650V430L160 410 175 430 190 400 205 425 220 410 230 430V650Z',STONE); v.R(182,500,16,28,GLOW,"opacity='.9'")
# fog bands, flat and translucent
for y,o in [(620,'.18'),(760,'.14'),(900,'.12')]: v.P(f'M0 {y}Q400 {y-40} 800 {y}T1600 {y}V{y+70}Q1200 {y+40} 800 {y+70}T0 {y+70}Z',FOG,f"opacity='{o}'")
# black pine forests in both side columns
def pine(x,y,h,c):
    w=h*.38; v.P(f'M{x} {y-h}L{x+w*.5} {y-h*.6}H{x+w*.25}L{x+w*.75} {y-h*.3}H{x+w*.4}L{x+w} {y}H{x-w}L{x-w*.4} {y-h*.3}H{x-w*.75}L{x-w*.25} {y-h*.6}H{x-w*.5}Z',c)
for x,h in [(60,520),(170,420),(260,360)]: pine(x,1200,h,PINE2)
for x,h in [(1340,380),(1440,460),(1550,540)]: pine(x,1200,h,PINE2)
for x,h in [(20,440),(120,330),(1500,420),(1590,320)]: pine(x,1200,h,PINE)
# a lantern on a post in the right column, the only warm light
v.R(1296,860,10,340,INK); v.R(1270,860,60,8,INK)
v.C(1300,920,60,GLOW,"opacity='.14'"); v.C(1300,920,34,GLOW,"opacity='.22'")
v.P('M1284 896H1316L1320 944H1280Z',GOLD,f"stroke='{INK}' stroke-width='4'"); v.P('M1280 896L1300 878 1320 896Z',INK)
# watching eyes in the left woods
for x,y in [(110,980),(210,1050)]: v.C(x-9,y,4,EMBER); v.C(x+9,y,4,EMBER)
# fireflies
for x,y in [(240,820),(300,900),(1380,760),(1460,840),(1240,1040)]: v.C(x,y,4,GLOW,"opacity='.9'")
v.save('questline')
