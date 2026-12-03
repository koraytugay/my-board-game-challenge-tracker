import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib.py')).read())
# Box palette: pale teal sky with line-art buildings, teal skyline, navy outlines, street colours
SKY,LINEC,SKYL,NAVY,MAG,DMAG,ORA,MARI,GREEN,DGREEN,TEAL,CREAM,WIN='#86d0d9','#9edbe2','#5fb3bf','#233466','#e8338a','#b3226a','#ea5f1e','#f6b80b','#12a463','#0c7f4c','#49b6a3','#fff7e0','#d9f3f6'
v=S(SKY); random.seed(368017)
# blueprint sky: faint line-drawn buildings over the whole wall
LN=f"fill='none' stroke='{LINEC}' stroke-width='4'"
for i in range(60):
    x,y=random.randrange(-60,1600),random.randrange(80,900); w,h=random.choice([(80,120),(60,180),(100,90),(70,140)])
    v.a(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' {LN}/>")
    for wy in range(y+18,y+h-14,28): v.P(f'M{x+12} {wy}h{w-24}','none',f"stroke='{LINEC}' stroke-width='3' stroke-dasharray='12 8'")
# keep the title area calm: repaint the sky behind it
v.a(f"<ellipse cx='800' cy='330' rx='520' ry='170' fill='{SKY}'/>")
# teal skyline silhouette
x=0
while x<1600:
    w=random.randrange(60,140); h=random.randrange(160,380); v.R(x,900-h,w,h+300,SKYL); x+=w+random.randrange(0,20)
v.R(0,900,1600,300,SKYL)
OL=f"stroke='{NAVY}' stroke-width='7' stroke-linejoin='round'"
def windows(x,y,w,h,cols,rows,f=WIN):
    cw,ch=w/cols,h/rows
    for c in range(cols):
        for r in range(rows): v.R(f'{x+c*cw+cw*.2:.0f}',f'{y+r*ch+ch*.2:.0f}',f'{cw*.6:.0f}',f'{ch*.55:.0f}',f,f"stroke='{NAVY}' stroke-width='4'")
def shop(x,w,h,f,awn):
    y=1080-h; v.R(x,y,w,h,f,OL)
    for i in range(int(w//40)):
        v.P(f'M{x+i*40} {y+30}h40v26a20 14 0 0 1 -40 0Z',awn if i%2 else CREAM,OL)
    v.R(x+w*.12,y+100,w*.45,h-130,WIN,OL); v.R(x+w*.66,y+110,w*.2,h-110,DMAG if f!=MAG else ORA,OL)
def hotel(x,w,h):
    y=1080-h; v.R(x,y,w,h,MAG,OL); v.R(x-12,y-24,w+24,28,DMAG,OL); windows(x+14,y+20,w-28,h-60,4,int(h//70))
    for k in range(5): v.P(f'M{x+w/2+(k-2)*30:.0f} {y-58}l6 12 13 1 -10 9 3 13 -12 -7 -12 7 3 -13 -10 -9 13 -1Z',WIN,f"stroke='{NAVY}' stroke-width='4'")
def tower(x,w,h):
    y=1080-h; v.R(x,y,w,h,GREEN,OL); v.R(x+w*.5,y,w*.5,h,DGREEN,"opacity='.35'"); windows(x+16,y+30,w-32,h-60,3,int(h//60),'#bfe9cf')
    v.P(f'M{x+w*.2} {y}L{x+w*.5} {y-70} {x+w*.8} {y}Z',GREEN,OL); v.P(f'M{x+w*.5} {y-70}v-40l30 14 -30 12','#12a463',OL)
def watertower(x,y,s):
    v.g(f"transform='translate({x} {y}) scale({s})' {OL}")
    for dx in (-60,-20,20,60): v.P(f'M{dx} 0L{dx*.6:.0f} -200','none')
    v.P('M-60 -60L60 -130M60 -60L-60 -130','none')
    v.R(-80,-290,160,100,MARI); v.P('M-90 -290L0 -350 90 -290Z',MARI); v.R(-80,-210,160,20,'#d79a06')
    v.P('M0 -270c-12 18 -12 30 0 30s12 -12 0 -30Z',NAVY,"stroke='none'"); v.P('M0 -350v-40l40 14 -40 12',MAG)
    v.end()
def tree(x,s):
    v.g(f"transform='translate({x} 1080) scale({s})' {OL}"); v.R(-8,-70,16,70,'#8a5a3a'); v.C(0,-100,44,GREEN); v.end()
# street, left side to right side (the outer columns carry the big buildings)
tower(1380,200,560)
hotel(20,190,330); watertower(115,726,.8); shop(220,190,190,MARI,ORA)
shop(1180,190,200,ORA,MARI); shop(1440,180,220,MARI,MAG)
tree(430,1); tree(1150,.9)
# low middle shops so phones see something
shop(520,180,150,TEAL,MAG); shop(900,190,160,MAG,MARI); tree(760,.8)
v.R(0,1080,1600,120,'#5c6a8a',f"stroke='{NAVY}' stroke-width='7'")
for x in range(40,1600,120): v.R(x,1134,60,10,CREAM)
v.save('point-city')
