import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: teal table in flat bands (dark at the top, bright at the bottom), the five sphere colours
DARK,MIDT,TEAL,BRIGHT,ORA,BLUE,GREEN,WHITE,BLACK,INK,SAND='#1d5e57','#1f8a7c','#2a9d8f','#46b5a6','#e9833a','#1f3f6e','#0f7a64','#f2f0e8','#22252a','#12302d','#e8c98a'
v=S(DARK); random.seed(153318)
# flat bands for the table falling away into the light, no gradient
v.R(0,380,1600,820,MIDT); v.P('M0 700Q800 600 1600 700V1200H0Z',TEAL); v.P('M0 960Q800 880 1600 960V1200H0Z',BRIGHT)
def sphere(x,y,r,c):
    v.C(x,y,r,c,f"stroke='{INK}' stroke-width='4'")
    hl={ORA:'#f7b37c',BLUE:'#3e6aa8',GREEN:'#2f9a82',WHITE:'#ffffff',BLACK:'#4a4e56'}[c]
    v.P(f'M{x-r*.62:.0f} {y-r*.1:.0f}A{r*.62:.0f} {r*.62:.0f} 0 0 1 {x-r*.1:.0f} {y-r*.62:.0f}','none',f"stroke='{hl}' stroke-width='{max(4,r*.12):.0f}' stroke-linecap='round'")
# a stacked pyramid in each side column: four, three, two, one
def pyramid(cx,base,r,cols):
    k=0
    for row,n in enumerate([4,3,2,1]):
        for i in range(n):
            sphere(cx+(i-(n-1)/2)*2*r, base-r-row*r*1.7, r, cols[k%len(cols)]); k+=1
pyramid(150,1150,46,[BLUE,WHITE,GREEN,ORA,ORA,BLUE,BLACK,GREEN,WHITE,ORA])
pyramid(1450,1150,46,[GREEN,ORA,BLACK,BLUE,WHITE,GREEN,ORA,BLUE,BLACK,GREEN])
# a sphere falling from above in each column, as on the box
sphere(200,420,44,BLUE); sphere(1400,360,40,ORA)
# loose spheres across the bottom (under the panels)
for x,y,c in [(420,1120,WHITE),(520,1160,ORA),(1080,1150,BLUE),(1180,1110,GREEN),(800,1170,BLACK)]: sphere(x,y,36,c)
# an hourglass in the right column
def hourglass(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' stroke='{INK}' stroke-width='5' stroke-linejoin='round'")
    v.R(-60,-170,120,20,'#8a5a34',"rx='6'"); v.R(-60,150,120,20,'#8a5a34',"rx='6'")
    v.P('M-46 -150C-46 -60 -6 -30 -6 0C-6 30 -46 60 -46 150H46C46 60 6 30 6 0C6 -30 46 -60 46 -150Z','#d7efeb')
    v.P('M-30 150C-30 110 -10 100 0 96C10 100 30 110 30 150Z',SAND,"stroke='none'"); v.P('M-28 -110H28C20 -70 6 -50 0 -40C-6 -50 -20 -70 -28 -110Z',SAND,"stroke='none'")
    v.end()
hourglass(1460,560,.8)
# a face-up task card in the left column
v.g("transform='translate(130 700) rotate(-8)'")
v.R(-60,-84,120,168,WHITE,f"rx='12' stroke='{INK}' stroke-width='4'"); sphere(-22,-20,20,ORA); sphere(22,-20,20,BLUE)
v.P('M-30 30H30','none',f"stroke='{INK}' stroke-width='5' stroke-linecap='round'"); v.P('M-30 50H10','none',f"stroke='{INK}' stroke-width='5' stroke-linecap='round'")
v.end()
v.save('dimension')
