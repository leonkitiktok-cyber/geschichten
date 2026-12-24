from more import *
ENDC=('Teil 3?','Wer steht hinter mir?')
def hall2():
    b=hallbase(.34,'#4f86a8',.28); g=lay(); g.glow(540,900,620,'#ff5a36',.7); G=g.rgb(); bg,fg=lay(),lay(); obox(bg,fg,540,1240,440,270,1); BK,FR=bg.arr(),fg.arr(); ph=phonelay('ring'); q=ls(1)-T0('hall2')
    lg=lay(); lg.glow(540,820,420,'#9fd6ff',.55); LG=lg.rgb()
    def f(t,d):
        im=cv2.addWeighted(b,1,G,.8+.2*math.sin(t*9),0); over(im,BK); k=out((t-q)/.6)
        if k>0:
            place(im,ph,540+(7*math.sin(t*85) if math.sin(t*5.2)>-.2 else 0),1200-k*330,.36)
            im=cv2.addWeighted(im,1,LG,k*(.5+.3*math.sin(t*10)),0)
        over(im,FR); return zoom(im,1+.16*ease(t/d),.5,.55)
    return f
def phone():
    b=darkbg(); P=phonelay('ring'); q=ls(3)-T0('phone')
    def f(t,d):
        im=b.copy(); sh=9*math.sin(t*85) if math.sin(t*5.2)>-.2 else 0; over(im,P,sh,(1-out(t/.4))*300); return zoom(im,1+.05*t/d+.32*ease((t-q+.2)/.8),.5,.39)
    return f
def wave(im,t,amp,y=890):
    l=L(W,260)
    for i in range(25):
        h=6+amp*85*abs(math.sin(t*7+i*1.7)*math.sin(t*4.3+i*.6))*(1-abs(i-12)/14); l.rect(328+i*17.2,130-h,9,2*h,'#7fd0ff',r=4)
    over(im,l.arr(),0,y-130)
def call():
    b=darkbg(); P=phonelay('call'); q=ls(7)-T0('call'); red=darkbg('#a03a28',.5)
    ta=[(l[2]-T0('call'),l[3]-T0('call')) for l in LN if l[0]=='call']
    def f(t,d):
        im=mix(b,red,ease((t-q)/.8)); over(im,P); wave(im,t,1. if t>1.6 else .05); n=int(t)
        l=L(W,80); l.text(f'00:{n:02d}',540,55,40,'#a9c0ca','Poppins',0,1,'c'); over(im,l.arr(),0,960)
        return zoom(im,1+.12*ease(t/d),.5,.42)
    return f
def knock():
    b,G=insidebase(.55); hits=[.35+.42*i for i in range(16)]
    feet=lay(); feet.rect(400,1316,90,24,'#0a0705'); feet.rect(580,1316,90,24,'#0a0705'); F=feet.arr()
    def f(t,d):
        s=0
        for h in hits:
            if 0<t-h<.3: s+=17*math.exp(-(t-h)*13)*math.cos((t-h)*70)
        im=cv2.add(b,G); over(im,F); return zoom(im,1.06+.14*ease(t/d),.5,.35,s,s*.5)
    return f
def lamp2():
    a=lay(); corridor(a); base=a.rgb(); dark=cv2.convertScaleAbs(base,alpha=.26); g=lay(); g.glow(540,470,1050,'#ffc670',.75); lit=cv2.add(base,g.rgb())
    l=lay(); l.line([(540,0),(540,330)],'#0a0a0a',8); l.c.translate(540,470); l.c.rotate(math.pi); l.c.translate(-540,-470); bulb(l,540,490,.62,True); on=l.arr()
    l=lay(); l.line([(540,0),(540,330)],'#0a0a0a',8); l.c.translate(540,470); l.c.rotate(math.pi); l.c.translate(-540,-470); bulb(l,540,490,.62,False); off=l.arr()
    over(lit,on); over(dark,off)
    s=lay(); s.circ(640,760,58,'#070a0c'); s.poly([(560,1300),(545,900),(585,832),(695,832),(735,900),(722,1300)],'#070a0c'); s.line([(590,870),(556,740),(546,590)],'#070a0c',40); s.line([(712,870),(748,1020)],'#070a0c',38); s.rect(572,1250,60,260,'#070a0c'); s.rect(652,1250,60,260,'#070a0c'); SL=s.arr()
    q=ls([l[1].startswith('Er hat die Lampe') for l in LN].index(True))-T0('lamp2'); z=q+1.35
    def f(t,d):
        im=lit.copy() if t<z else dark.copy()
        k=ease((t-q+.5)/.9)
        if k>0 and t<z+3: over(im,SL,(1-k)*420,0,min(1,k*2) if t<z else .8)
        return zoom(im,1+.12*ease(t/d),.5,.38)
    return f
def fuse():
    a=lay(); a.grad(0,0,W,H,'#2a3135','#0c0f11'); a.glow(540,700,900,'#ffcf87',.3); a.rect(230,380,640,780,'#000000',.4,r=22); a.rect(215,360,650,780,'#6d777a',r=22); a.rect(240,385,600,730,'#879194',r=14); a.rect(300,430,480,70,'#e8c33c'); a.text('HAUPTSCHALTER',540,482,46,'#1c1a18','Poppins',1,1,'c'); a.rect(440,560,200,480,'#2a2f31',r=20)
    a.text('AN',360,650,54,'#1f3d25','Poppins',1,1,'c'); a.text('AUS',360,990,54,'#7a2018','Poppins',1,1,'c'); B0=a.rgb(); D=cv2.convertScaleAbs(B0,alpha=.28); q=.75
    def f(t,d):
        k=ease((t-q)/.16); y=640+k*310; im=(B0 if k<1 else D).copy(); l=lay(); l.rect(480,min(y,800),120,abs(800-y)+30,'#8d2219' if k<1 else '#3c100c',r=16); l.rect(455,y-42,170,84,'#d33a2c' if k<1 else '#5a1a14',r=30)
        over(im,l.arr()); l=lay(); h='#07090a'; hy=y+4; l.rect(430,hy-46,235,40,h,r=20); l.rect(430,hy-2,235,40,h,r=20); l.rect(440,hy+38,215,36,h,r=18); l.poly([(630,hy-50),(760,hy-40),(1080,hy+190),(1080,hy+420),(700,hy+96),(630,hy+76)],h)
        over(im,l.arr(),ease((t-1.6)/.7)*700 if t>1.6 else 0); return zoom(im,1+.1*ease(t/d),.5,.42,0,12*math.exp(-(t-q-.16)*12)*math.sin(t*90) if t>q+.16 else 0)
    return f
def boltc():
    a=lay(); a.grad(0,0,W,H,'#4d3b33','#241915')
    for i in range(12): a.line([(i*98+20,0),(i*98+34,H)],'#2c1f1a',4,.5)
    a.glow(300,500,900,'#ffcf87',.2); B0=cv2.convertScaleAbs(a.rgb(),alpha=.85); q=ls([l[0] for l in LN].index('boltc')+1)-T0('boltc'); r=lay(); r.glow(540,760,1000,'#c02a18',.6); RD=r.rgb(); F=[]
    for i in range(13): l=lay(); boltdraw(l,560,760,1.55,i/12); F.append(l.arr())
    def f(t,d):
        im=B0.copy(); over(im,F[int(round(12*ease((t-q)/.18)))]); k=ease((t-q)/.5); im=cv2.addWeighted(cv2.convertScaleAbs(im,alpha=1-.35*k),1,RD,.55*k,0); return zoom(im,1+.05*t/d+.13*k,.5,.4)
    return f
def mirror():
    b=darkbg('#3d6d86',.2); P=phonelay('off'); q=ls(len(LN)-1)-T0('mirror'); fig=tint(person(False,1.),.42,(.75,.9,1)); eye=lay()
    for s in(-1,1): eye.glow(540+s*81,880,40,'#ffffff',.9)
    E=eye.arr(); mask=np.zeros((H,W),np.uint8); cv2.rectangle(mask,(300,332),(780,1228),255,-1)
    PC=phonelay('call')
    def f(t,d):
        im=b.copy(); c=q-1.6
        if t<c or (t<c+.3 and math.sin(t*70)>0): over(im,PC); wave(im,t,.08 if t<ls(len(LN)-2)-T0('mirror') else .8)
        else:
            over(im,P); k=ease((t-q)/1.3); g=im.copy(); place(g,fig,540,860,.62+.16*k,k); place(g,E,540,860,.62+.16*k,k); im[mask>0]=cv2.max(im,g)[mask>0]
        return zoom(im,1+.05*t/d+.3*ease((t-q+.3)/1.8),.5,.42)
    return f
SC=dict(hall2=hall2,phone=phone,call=call,knock=knock,lamp2=lamp2,fuse=fuse,boltc=boltc,mirror=mirror)
