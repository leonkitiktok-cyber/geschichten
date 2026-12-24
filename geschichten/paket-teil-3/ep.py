from more import *
ENDC=('ENDE?','Folge für die nächste Geschichte')
FY=person(False,.0); 
def turn():
    b=hallbase(.34,'#4f86a8',.25); q=ls(1)-T0('turn'); P=tint(person(False,.0),.35,(.8,.92,1)); r=lay(); r.glow(540,820,420,'#ff5a36',.45); RD=r.rgb(); pb=darkbg('#3d6d86',.2); PH=phonelay('off')
    full=lay(); pos=lay()
    def f(t,d):
        if t<q-.1: im=pb.copy(); over(im,PH); return zoom(im,1+.12*t/q,.5,.42)
        u=t-q+.1; dx=(1-out(u/.45))*900; im=b.copy(); k=ease((u-1.2)/.7); im=cv2.addWeighted(im,1,RD,k,0); place(im,P,540,820,.36,min(1,k*1.5))
        cv2.rectangle(im,(0,0),(0,0),0,-1); im=np.roll(im,int(dx),1) if dx>1 else im
        if dx>25: im=cv2.blur(im,(int(dx/8)|1,1))
        return zoom(im,1+.28*ease((u-1)/2),.5,.43)
    return f
def facebg(k=1): b=hallbase(.45*k,'#4f86a8',.25*k); g=lay(); g.glow(250,1100,900,'#ff5a36',.4*k); return cv2.add(cv2.GaussianBlur(b,(0,0),9),g.rgb())
def face():
    b=facebg(); q=ls(3)-T0('face'); S_=[tint(person(False,i/12),.82,(.95,.93,.95)) for i in range(13)]
    def f(t,d): im=b.copy(); k=ease((t-q)/1.3); over(im,S_[int(round(12*k))],0,4*math.sin(t*1.7)-40); return zoom(im,1+.12*ease(t/d)+.12*k,.5,.45)
    return f
def step():
    b=facebg(); P=person(False,1.); D=[tint(P,k,(.95,.9,.95)) for k in(.8,.55,.36,.2)]; q=ls(5)-T0('step'); eye=lay()
    for s in(-1,1): eye.glow(540+s*81,880,34,'#fff2e0',1)
    E=eye.arr()
    def f(t,d):
        n=min(3,int(t/(q/3.7))); x=(t-n*q/3.7)/.3 if n<3 else (t-3*q/3.7)/.3; s=.5+.24*(n-1+out(x)) if n else .5; im=cv2.convertScaleAbs(b,alpha=(1,.65,.4,.2)[n]); place(im,D[n],540,820+20*n,s)
        if n==3: place(im,E,540,880,s,.8)
        return zoom(im,1+.06*ease((t-q)/(d-q)),.5,.45)
    return f
def door3():
    b,G=insidebase(.55); q=ls([l[0] for l in LN].index('door3')+1)-T0('door3'); F=lay(); F.poly([(430,1330),(650,1330),(690,1450),(400,1450)],'#f3ecdc'); F.line([(470,1370),(620,1370)],'#16244f',5); F.line([(462,1400),(590,1400)],'#16244f',5); N=F.arr()[1330:1460]
    def f(t,d):
        im=cv2.add(b,G); s=8*math.sin(t*46)*(math.sin(t*6)>0) if t<q-.1 else 0; k=out((t-q-.7)/.9)
        if k>0: h=max(2,int(130*k)); over(im,N[130-h:],0,1332)
        return zoom(im,1.02+.26*ease((t-q)/1.4),.5,.3+.38*ease((t-q)/1.2),s,0)
    return f
def note3():
    t0=T0('note3'); B0,P,R=notescene([('Er lebt nur',sw('lebt')-.25),('im Dunkeln.',sw('Dunkeln')-.35),('MACH LICHT!',sw('Mach')-.1)],t0,['#16244f','#16244f','#b32a20'],112)
    def f(t,d): im=B0.copy(); drawnote(im,P,R,t+.25); return zoom(im,1+.1*ease(t/d),.5,.42)
    return f
def candles(l,lit=0):
    for x,h,w in((380,360,104),(540,470,112),(700,310,104)):
        l.ell(x,1190,w*.8,20,'#000000',.4); l.grad(x-w/2,1180-h,w,h,'#f6e7c8','#bfa67c'); l.ell(x,1180,w/2,16,'#bfa67c'); l.ell(x,1180-h,w/2,14,'#fff6e0'); l.line([(x,1180-h),(x+4,1142-h)],'#2b2017',7)
CX=[(384,820),(544,710),(704,870)]
def flame(im,x,y,t,s=1.,i=0):
    l=L(160,220); c=l.c; w=5*math.sin(t*9+i*2); l.glow(80,130,80,'#ff9d2e',.5)
    for k,col in((1,'#ff9a2e'),(.62,'#ffe08a')): c.move_to(80,190); c.curve_to(80-46*k,150,80-20*k+w,190-90*k,80+w*1.6,190-150*k*(1+.06*math.sin(t*13+i))); c.curve_to(80+22*k+w,190-90*k,80+46*k,150,80,190); l.fill(col)
    a=l.arr(); a=cv2.resize(a,None,fx=s,fy=s) if s!=1 else a; over(im,a,x-80*s,y-186*s)
def cand():
    dk=cv2.convertScaleAbs(table(lay()),alpha=.42); q=ls([l[0] for l in LN].index('cand')+1)-T0('cand'); h=hallbase(.34,'#4f86a8',.25); l=lay(); l.line([(540,0),(540,330)],'#0a0a0a',8); l.c.translate(540,470); l.c.rotate(math.pi); l.c.translate(-540,-470); bulb(l,540,490,.62,False); over(h,l.arr()); c=lay(); candles(c); C_=tint(c.arr(),.7); g=lay(); g.glow(540,900,620,'#ffd28a',.35); G=g.rgb()
    def f(t,d):
        if t<q: return zoom(h,1+.12*t/q,.5,.28)
        im=dk.copy(); im=cv2.addWeighted(im,1,G,out((t-q)/.8),0); over(im,C_,0,(1-out((t-q)/.6))*500); return zoom(im,1+.1*ease((t-q)/(d-q)),.5,.5)
    return f
def matchs():
    dk=cv2.convertScaleAbs(table(lay()),alpha=.3); c=lay(); candles(c); C0,C1=tint(c.arr(),.38),c.arr(); i0=[l[0] for l in LN].index('match'); t0=T0('match'); br=sw('bricht')-t0; q=ls(i0+1)-t0+.45; h=ls(i0+2)-t0+.35; g=lay(); g.glow(540,760,1000,'#ffb95e',.8); G=g.rgb()
    def stick(l,x,y,brk=False):
        l.line([(x,y),(x+170,y+190)],'#d9b27a',15); l.circ(x,y,14,'#b3352a'); l.poly([(x+120,y+120),(x+210,y+110),(x+700,y+560),(x+560,y+700)],'#c9926f'); l.rect(x+95,y+128,95,38,'#b98261',r=19)
    def f(t,d):
        lt=0 if t<q else (.35 if t<h else min(1,.35+(t-h)*.9)); im=mix(dk,cv2.convertScaleAbs(dk,alpha=2.6),lt); im=cv2.addWeighted(im,1,G,lt*(.9+.1*math.sin(t*15)),0); over(im,C0); 
        if lt: over(im,C1,0,0,lt)
        tr=5*math.sin(t*37); x,y=(760,560) if t<h else (760-out((t-h)/.4)*210,560+out((t-h)/.4)*110); l=lay()
        if br<t<q-.1: 
            z=t-br; l.line([(x+80,y+90),(x+170,y+190)],'#d9b27a',15); l.poly([(x+120,y+120),(x+210,y+110),(x+700,y+560),(x+560,y+700)],'#c9926f'); l.rect(x+95,y+128,95,38,'#b98261',r=19); l.line([(x-60*z,y+900*z*z),(x+70-60*z,y+80+900*z*z)],'#d9b27a',15); l.circ(x-60*z,y+900*z*z,14,'#b3352a')
        else: stick(l,x,y)
        a=l.arr(); a=tint(a,.45+.55*lt) if lt<1 else a; over(im,a,tr,tr*.5)
        if t>q: flame(im,x+tr,y,t,.8)
        for i,(cx,cy) in enumerate(CX):
            if t>h+.4+i*.22: flame(im,cx,cy,t,1.,i)
        return zoom(im,1+.08*ease(t/d),.5,.45)
    return f
def empty():
    d0=hallbase(.12); a=lay(); corridor(a); g=lay(); g.glow(540,1250,1300,'#ffb95e',.75); lit=cv2.add(cv2.convertScaleAbs(a.rgb(),alpha=.9),g.rgb()); P=tint(person(False,1.),.16)
    def f(t,d):
        k=ease((t-.15)/.9); im=mix(d0,lit,k*(.95+.05*math.sin(t*14)))
        if k<1: place(im,P,540,860,.8+.1*k,1-k)
        return zoom(im,1.12-.1*ease(t/d),.5,.5)
    return f
def opend():
    a=lay(); a.grad(0,0,W,H,'#d9c48a','#5d4c30'); a.glow(540,300,900,'#fff4cf',.8); a.poly([(0,H),(330,1100),(750,1100),(W,H)],'#6d5b3e'); out_=a.rgb(); M_=person(True); fr=lay(); fr.rect(0,0,150,H,'#14262b'); fr.rect(930,0,150,H,'#14262b'); fr.rect(0,0,W,170,'#14262b'); fr.rect(150,170,26,H,'#0c181b'); fr.rect(904,170,26,H,'#0c181b'); fr.rect(150,170,780,26,'#0c181b'); FR=fr.arr(); dr=lay(); dr.rect(176,196,728,H-196,'#3a2c26'); boltdraw(dr,690,700,.8,1); DR=dr.arr(); q=ls([l[0] for l in LN].index('open')+1)-T0('open')
    def f(t,d):
        im=out_.copy(); over(im,M_,0,8*math.sin(t*2.4)-20); k=ease((t-.7)/.9)
        if k<1:
            w=max(2,int(728*(1-k))); p=cv2.resize(DR[:,176:904],(w,H)); over(im,p,176,0)
        over(im,FR); return zoom(im,1+.05*t/d+.16*ease((t-q)/1.5),.5,.45)
    return f
def gone():
    a=lay(); room(a,'#3f7378','#5d9a9c','#7a675d','#3b302c'); door(a,300,330,480,910); a.text('7',540,455,50,'#d8b06a','Poppins',1,1,'c'); a.poly([(210,1300),(870,1300),(960,1410),(120,1410)],'#8a5f57'); a.poly([(232,1310),(848,1310),(924,1398),(156,1398)],'#a4766b'); g=lay(); g.poly([(0,200),(520,0),(1080,0),(1080,500),(300,1500),(0,1500)],'#fff0c0',.13); B0=cv2.add(a.rgb(),g.rgb()); b=lay(); box(b,540,1380,230,150); X_=b.arr(); q=sw('heute')-T0('gone')
    def f(t,d):
        im=B0.copy(); k=(t-q)/.22; s=0
        if k>0: over(im,X_,0,-1000*(1-min(1,k)**1.7) if k<1 else 0)
        return zoom(im,1+.05*t/d+.3*ease((t-q-.2)/.9),.5,.68)
    return f
def note4():
    t0=T0('note4'); B0,P,R=notescene([('Kerzen',sw('Kerzen',)-.1 if 0 else ls(len(LN)-1)-.1),('brennen',ls(len(LN)-1)+.4),('nicht ewig.',ls(len(LN)-1)+1.0)],t0,None,150); q=LN[-1][3]-t0-1.45; g=lay(); g.glow(890,1150,1000,'#ffb95e',.5); G=g.rgb(); c=lay(); c.grad(845,1130,90,330,'#f6e7c8','#bfa67c'); c.ell(890,1130,45,13,'#fff6e0'); c.line([(890,1130),(894,1094)],'#2b2017',7); C_=c.arr(); dk=cv2.convertScaleAbs(B0,alpha=.75)
    def f(t,d):
        if t>q+.12: return np.zeros((H,W,3),np.uint8)
        im=cv2.addWeighted(dk,1,G,.8+.2*math.sin(t*15),0); drawnote(im,P,R,t); over(im,C_); flame(im,890,1098,t,1.*(1 if t<q-.5 else .55+.3*math.sin(t*40))); return zoom(im,1+.12*ease(t/d),.5,.45)
    return f
SC=dict(turn=turn,face=face,step=step,door3=door3,note3=note3,cand=cand,match=matchs,empty=empty,open=opend,gone=gone,note4=note4)
