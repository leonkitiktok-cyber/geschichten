exec(open('../fahrgast-teil-1/ep.py').read().replace('for i in range(6): X=60+i*16;','for i in range(6 if wind>0 else 0): X=60+i*16;'))      # Bilder und Figuren aus Teil 1 weiterverwenden
ENDC=('Ende','Würdest du Bruno mitfahren lassen?')
DOG='#9a6236'; DOGD='#6b4022'; DOGL='#d9ab78'
def nxt(n): return ls(idx(n)+1)-T0(n)
def stroke(l,c,w,a=1.): l.c.set_source_rgba(*hx(c),a); l.c.set_line_width(w); l.c.set_line_cap(1); l.c.set_line_join(1); l.c.stroke()
# ---------------------------------------------------------------- Bruno: Kopf von vorn, (0,0) = zwischen den Augen, etwa 300 breit
def doghead(l,x,y,s,t,pant=1.,flap=0.,tilt=0.):
    c=l.c; c.save(); c.translate(x,y); c.rotate(tilt); c.scale(s,s); p=pant*(.5+.5*math.sin(t*11))
    c.move_to(-104,60); c.curve_to(-130,190,-140,260,-150,340); c.line_to(150,340); c.curve_to(140,260,130,190,104,60); c.close_path(); l.fill(dk(DOG,.82)); l.ell(0,300,66,90,DOGL)
    c.move_to(-122,176); c.curve_to(-60,226,60,226,122,176); stroke(l,'#d8332f',34); l.circ(0,236,21,'#f0c45a'); l.circ(0,236,13,'#d9a63a')
    c.move_to(-118,-20); c.curve_to(-130,-150,-70,-176,0,-176); c.curve_to(70,-176,130,-150,118,-20); c.curve_to(112,70,84,150,0,154); c.curve_to(-84,150,-112,70,-118,-20); lg(l,-120,120,[(0,dk(DOG,.88)),(.5,DOG),(1,dk(DOG,.85))]); c.fill()
    c.move_to(-16,-172); c.curve_to(-8,-80,-26,-10,-40,20); c.line_to(40,20); c.curve_to(26,-10,8,-80,16,-172); c.close_path(); l.fill(DOGL,.9)
    for q in(-1,1):
        f=flap*(16*math.sin(t*9+q)); c.move_to(q*60,-160); c.curve_to(q*150,-190,q*(196+f),-90,q*(178+f),60); c.curve_to(q*(170+f),100,q*(128+f*.5),90,q*116,40); c.curve_to(q*104,-30,q*96,-90,q*60,-160); c.close_path(); l.fill(DOGD)
    l.ell(0,126+10*p,46,24+14*p,'#5a2320'); c.move_to(-28,116); c.curve_to(-34,170+22*p,-22,196+24*p,0,196+24*p); c.curve_to(22,196+24*p,34,170+22*p,28,116); c.close_path(); l.fill('#ee7f88'); l.line([(0,126),(0,170+20*p)],'#c95f6b',4)
    l.ell(-34,84,50,42,DOGL); l.ell(34,84,50,42,DOGL); l.ell(0,62,46,40,DOGL)
    for q in(-1,1):
        for i in range(3): l.circ(q*(30+i*13),86+(i%2)*12,3,dk(DOGL,.6))
        b=1 if (t%3.7)>.13 else .12; l.ell(q*56,-26,23,24*b,'#2a170e'); 
        if b==1: l.circ(q*56+7,-34,7.5,'#ffffff'); l.circ(q*56-8,-17,3.5,'#ffffff',.7)
        l.ell(q*54,-66,20,9,DOGL)
    c.move_to(-34,40); c.curve_to(-34,22,34,22,34,40); c.curve_to(30,66,10,74,0,76); c.curve_to(-10,74,-30,66,-34,40); l.fill('#1d120d'); l.ell(-9,38,9,5,'#ffffff',.55); l.line([(0,76),(0,98)],'#1d120d',5); c.restore()
def dogsit(l,x,y,s,t):          # sitzender Hund, y = Pfoten
    c=l.c; c.save(); c.translate(x,y); c.scale(s,s); w=22*math.sin(t*10); c.move_to(130,-60); c.curve_to(240,-60,250+w,-150,230+w,-210); stroke(l,DOG,38)
    c.move_to(-120,-420); c.curve_to(-190,-250,-200,-40,-150,0); c.line_to(150,0); c.curve_to(200,-40,190,-250,120,-420); c.close_path(); l.fill(dk(DOG,.9)); l.ell(0,-270,76,130,DOGL)
    for q in(-1,1): l.rect(q*62-34,-230,68,232,DOG,r=34); l.ell(q*62,-10,46,24,DOGL)
    c.restore(); doghead(l,x,y-560*s,s*1.02,t,1.,0.,.07*math.sin(t*1.7))
# ---------------------------------------------------------------- Alter Mann: Kopf, Massstab wie driverbust
def oldhead(l,x,y,s,t,rot=0.,smile=0.,weak=0.,look=0.,talk=0.):
    c=l.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); sk=mixc('#eabf9e','#e6cdbd',weak)
    l.rect(-50,140,100,120,dk(sk,.82),r=30)
    for q in(-1,1): l.ell(q*135,4,24,42,dk(sk,.9)); c.move_to(q*120,-110); c.curve_to(q*186,-90,q*180,10,q*136,44); c.curve_to(q*140,-10,q*126,-50,q*100,-80); c.close_path(); l.fill('#f4f4f0')
    c.move_to(-132,-50); c.curve_to(-138,110,-84,196,0,200); c.curve_to(84,196,138,110,132,-50); c.curve_to(132,-196,-132,-196,-132,-50); lg(l,-134,134,[(0,dk(sk,.9)),(.5,sk),(1,dk(sk,.84))]); c.fill()
    c.move_to(-112,-112); c.curve_to(-90,-200,90,-200,112,-112); c.curve_to(60,-168,-60,-168,-112,-112); l.fill('#f4f4f0')
    for i in range(2): c.move_to(-60,-104+i*20); c.curve_to(-20,-112+i*20,20,-112+i*20,60,-104+i*20); stroke(l,dk(sk,.8),4,.8)
    lid=.45*weak; b=1 if (t%3.3)>.14 else .1
    for q in(-1,1):
        l.ell(q*54,-8,27,18*b*(1-lid*.6),'#fbf8f0')
        if b==1: l.circ(q*54+look*9,-7,10,'#4d7186'); l.circ(q*54+look*9,-7,5,'#0a0a0a'); l.circ(q*54+look*9+3,-11,3,'#ffffff')
        if weak>0: l.ell(q*54,-20,30,10*weak+3,dk(sk,.92))
        c.new_sub_path(); c.arc(q*54,-6,45,0,7); stroke(l,'#4a4038',7); l.ell(q*54-14,-22,9,15,'#ffffff',.35); l.line([(q*26,-58-4*smile),(q*58,-68),(q*86,-56)],'#ecece6',13); l.line([(q*98,-10),(q*134,-16)],'#4a4038',6)
        c.move_to(q*92,34); c.curve_to(q*98,50,q*96,70,q*86,84); stroke(l,dk(sk,.78),4,.8)
    l.line([(-10,-10),(10,-10)],'#4a4038',7); l.ell(0,44,22,18,dk(sk,.9)); l.ell(-4,40,10,7,dk(sk,1.04))
    o=talk*(.5+.5*math.sin(t*17))
    l.ell(0,112,30+8*smile,5+15*o,'#7a2f2c'); 
    if smile>0: c.move_to(-46,100-4*smile); c.curve_to(-24,112+22*smile,24,112+22*smile,46,100-4*smile); stroke(l,'#7a3a32',7)
    for q in(-1,1): c.move_to(0,72); c.curve_to(q*30,66,q*66,78,q*78,104); c.curve_to(q*50,102,q*22,100,0,92); c.close_path(); l.fill('#f4f4f0')
    c.restore()
GREEN='#5c8f62'
# ---------------------------------------------------------------- 1 Schritte kommen auf ihn zu
def water(l,t,pud,hit):
    c=l.c
    for i,(X,Y,R) in enumerate(pud):
        for a,b,p,q,k,al in((0,0,1,.2,'#5a7d96',.8),(-.55,.07,.62,.15,'#5a7d96',.8),(.5,-.08,.66,.13,'#5a7d96',.8),(.15,-.06,.7,.08,'#9dbdd0',.5),(-.35,.03,.28,.045,'#ffd79a',.7)): l.ell(X+R*a,Y+R*b,R*p,R*q,k,al)
        u=t-hit[i]
        if u<=0: continue
        for q in range(3):
            w=(u-q*.13)/.9
            if 0<w<1: c.save(); c.translate(X,Y); c.scale(1,.26); c.new_sub_path(); c.arc(0,0,R*(.15+.95*w),0,7); c.restore(); stroke(l,'#ffffff',max(2,R*.05),.9*(1-w))
        if u<.6:
            rr=random.Random(i)
            for q in range(22): a=-math.pi*rr.uniform(.12,.88); v=R*rr.uniform(2.2,5.2); l.ell(X+math.cos(a)*v*u*.8,Y+math.sin(a)*v*u*1.25+R*9*u*u,R*.055,R*.075,'#e6f3fa',1-u/.6)
def follow():
    r=nxt('follow'); D=T0('sleeve'); q=sw('steigt'); n=len(PUD); hit=[q+.1+i*(D-.35-q)/(n-1) for i in range(n)]
    def f(t,d):
        x,y,z=path(t,[(0,470,700,2.0),(.1,430,705,2.6,r),(r-.1,520,800,1.25,1.2),(r+1.2,520,800,1.12,2.)]); s=sum(13*math.exp(-(t-h)*9)*math.sin((t-h)*70)*(i+1)/n for i,h in enumerate(hit) if t>h); rock=4*math.sin(t*9)*math.exp(-max(0,t-q)*2) if t>q-.3 else 0
        im=cam(lonely(),x,y,z,740,rock,s)
        def g(l): view(l,x,y,z,740,0,s); l.glow(405,720,60+12*math.sin(t*8),WARN,.5+.3*math.sin(t*8)); water(l,t,PUD,hit); rain(l,t,90,.4,.05)
        return put(im,g)
    return f
# ---------------------------------------------------------------- 2 Ziehen am Aermel
@lru_cache(None)
def pullbg():
    l=big(); forest(l,420,960); roadside(l,420,960); car(l,40,1100,1.02,10,driver=False,brake=.6,rdoor=.95,dome=True,cabin=.6); l.glow(-120,900,380,'#ffca80',.4); return pyr(l)
def pullman(l,x,y,s,t,k,jerk):     # Figur von vorn, rechter Arm (im Bild links) wird gezogen
    c=l.c; c.save(); c.translate(x,y); c.scale(s,s); lean=-.16*k-.05*jerk; l.ell(0,2,130,16,'#000000',.35); c.rotate(lean)
    for q in(-1,1): l.line([(q*34,-262),(q*(44+26*k),-20)],'#33455c',54); l.line([(q*(44+26*k)-6,-6),(q*(44+26*k)+(-34),-4)],'#1c1714',30)
    c.move_to(-88,-240); c.curve_to(-96,-380,-90,-470,-40,-478); c.line_to(40,-478); c.curve_to(90,-470,96,-380,88,-240); c.close_path(); lg(l,-90,90,[(0,JACK),(1,dk(JACK,.7))]); c.fill(); l.line([(0,-470),(0,-244)],dk(JACK,.6),5)
    l.line([(74,-440),(104+30*k,-352),(70+70*k,-280)],dk(JACK,.78),40); l.circ(70+70*k,-268,21,SKIN)
    hx_,hy_=lerp(-86,-236-14*jerk,k),lerp(-262,-330,k); l.line([(-72,-440),(lerp(-98,-160,k),lerp(-350,-372,k)),(hx_,hy_)],dk(JACK,.95),42); l.circ(hx_-22,hy_+4,22,SKIN)
    if k>0:                           # gespannter Stoffzipfel, von nichts gehalten
        tx,ty=hx_-26-30*jerk,hy_+96*k+8*math.sin(t*31); l.poly([(hx_+44,hy_+6),(hx_-6,hy_+18),(tx,ty)],JACK); l.line([(hx_+26,hy_+14),(tx+3,ty-3)],dk(JACK,.6),4); l.line([(hx_+8,hy_+14),(tx+1,ty-6)],dk(JACK,.6),3); l.glow(tx-16,ty+6,44,'#ffffff',.35*k)
    c.save(); c.translate(0,-556); c.scale(.42,.42); b=1
    l.rect(-50,140,100,90,'#2b3a46',r=20)
    for q in(-1,1): l.ell(q*137,6,22,38,dk(SKIN,.88))
    c.move_to(-134,-60); c.curve_to(-140,110,-84,196,0,200); c.curve_to(84,196,140,110,134,-60); c.curve_to(134,-190,-134,-190,-134,-60); l.fill(SKIN)
    c.move_to(-146,-14); c.curve_to(-182,-236,182,-236,146,-14); c.curve_to(136,-84,110,-122,60,-112); c.curve_to(0,-100,-50,-128,-92,-104); c.curve_to(-128,-84,-134,-44,-146,-14); l.fill(HAIRC)
    for q in(-1,1): l.ell(q*54,-8,33,27,'#fbf6ec'); l.circ(q*54-16*k,4,13,'#2a1a12'); l.line([(q*22,-64),(q*58,-76),(q*92,-58)],HAIRC,13)
    l.line([(0,0),(-13,48),(12,54)],dk(SKIN,.68),8); l.ell(0,116,28,10+16*k,'#7a2f2c'); c.restore(); c.restore()
def sleeve():
    t0=T0('sleeve'); a=sw('zieht')-t0-.1; r=nxt('sleeve')
    def f(t,d):
        x,y,z=path(t,[(0,640,820,1.25),(a-.2,600,840,1.95,.8),(r-.1,480,800,1.12,1.)]); k=ease((t-a)/.3); j=max(0,math.sin((t-a)*6.5)) if t>a else 0; X=730-20*j*k-190*ease((t-r)/max(.8,d-r)); im=cam(pullbg(),x,y,z)
        def g(l):
            view(l,x,y,z)
            water(l,t,[(560,1150,90),(470,1185,70)],[.15,.5]); pullman(l,X,1185,.92,t,k,j); rain(l,t,90,.4,.15)
        return put(im,g)
    return f
# ---------------------------------------------------------------- 3 wieder im Auto
def back():
    t0=T0('back'); a=sw('hinten')-t0-.1 if 0 else [w[1] for w in T['words'] if w[0]=='hinten' and w[1]>t0][0]-t0-.1
    def f(t,d):
        if t<a:
            x,y,z=path(t,[(0,480,700,1.0),(.1,460,690,1.2,a)]); im=cam(cabinback(),x,y,z)
            put(im,lambda l:(view(l,x,y,z),driverbust(l,345,690+60*(1-out(t/.35)),1.12,t,math.sin(t*3),.45))); im=cv2.convertScaleAbs(im,alpha=1); return light(im,lambda l:l.glow(540,300,700,'#ffca80',.3*(1-ease((t-.5)/.4))))
        u=t-a; x,y,z=path(u,[(0,CL[0],CL[1]-20,2.2),(.1,CL[0]+10,CL[1]+30,3.9,d-a)]); s=8*math.exp(-u*7)*math.sin(u*80); return cock(t,x,y,z,0,{'rr':1},s,0,speed=0.)
    return f
def please():
    t0=T0('please'); q=ls(idx('please')+1)-t0
    def f(t,d):
        u=.4+.45*t/d; cx,cy=along(RT,u); p=.5+.5*math.sin(t*10)
        def m(l): track(l,RT,1,'#ff4a3a'); l.glow(*WOOD,230,'#ff4a3a',.5+.3*p); pin(l,*WOOD,'Zuhause','#c8372e',1,28); me(l,cx,cy,t)
        def ui(l):
            bar(l,'Bitte beeilen Sie sich',(t-q+.05)/.25,mixc('#c8372e','#ff5a48',p),y=345,size=58); l.rect(390,1030,300,84,'#0b1c2c',.92,r=22); l.text('noch %d m'%(max(1,int(9*(1-t/d)))*100),540,1088,44,'#ffffff','Poppins',1,1,'c')
        im=navim(t,path(t,[(0,660,660,1.3),(.1,760,480,1.7,d)]),m,ui,z=1.02+.1*ease((t-q)/1.2),dx=3*math.sin(t*43)); return light(im,lambda l:l.glow(540,300,800,'#ff3a2a',.22*p*ease((t-q)/.3)))
    return f
# ---------------------------------------------------------------- 4 Haus im Wald
def housedraw(l,open_=True):
    c=l.c; l.rect(330,420,640,560,'#a79d88'); lg(l,330,970,[(0,'#b5aa92'),(1,'#7d7768')]); c.rectangle(330,420,640,560); c.fill()
    for i in range(11): l.line([(330,470+i*48),(970,470+i*48)],'#6f6a5c',3,.5)
    l.poly([(280,440),(440,190),(860,190),(1020,440)],'#7a3b30'); [l.line([(440-i*40,190+i*62),(860+i*40,190+i*62)],'#5a2a23',5,.7) for i in range(5)]; l.rect(800,120,70,140,'#6a5a50'); l.rect(790,110,90,24,'#4d423b')
    l.rect(560,250,180,140,'#8c8472'); l.poly([(535,262),(650,180),(765,262)],'#6a332a'); l.rect(600,284,100,90,'#ffd27a'); l.rect(646,284,8,90,'#e9e2d0'); l.rect(600,325,100,8,'#e9e2d0')
    l.rect(390,560,190,210,'#efe8d6'); l.rect(402,572,166,186,'#ffcf74'); l.rect(480,572,10,186,'#efe8d6'); l.rect(402,655,166,10,'#efe8d6'); l.poly([(402,572),(446,572),(414,758),(402,758)],'#e2905a'); l.poly([(568,572),(524,572),(556,758),(568,758)],'#e2905a')
    l.rect(674,560,212,420,'#efe8d6'); l.rect(690,576,180,404,'#ffd88c'); l.rect(690,576,180,404,'#ffb95a',.35); l.rect(764,640,70,230,'#b5683a',.5); l.poly([(690,576),(630,552),(630,1004),(690,980)],'#2f5f45'); l.circ(642,790,8,'#e8c050')
    l.rect(640,980,290,26,'#8d8474'); l.rect(610,1004,350,26,'#736b5d'); l.circ(925,640,14,'#fff0c0')
@lru_cache(None)
def housebg():
    l=big(); forest(l,260,1000); l.grad(-100,985,1400,W,'#2b4a3a','#132019'); l.poly([(640,1028),(930,1028),(760,1500),(100,1500)],'#57616a'); housedraw(l); l.glow(780,780,420,'#ffcf80',.55); l.glow(485,660,300,'#ffcf80',.4); l.glow(925,640,170,'#fff0c0',.7); beam(l,[(690,1010),(870,1010),(930,1420),(420,1420)],1010,1400,.4)
    r=random.Random(3); [l.line([(x,y),(x+r.uniform(-9,9),y-r.uniform(14,34))],'#3f6b4c',4,.8) for x,y in[(r.random()*W,1010+r.random()*400) for _ in range(90)] if not 300<x<940]
    for X in(240,1010): [l.circ(X+q*44,985-22*(q==0),52,'#2c5a42') for q in(-1,0,1)]
    return pyr(l)
def house():
    t0=T0('house'); b=sw('Haustür')-t0-.2
    def f(t,d):
        x,y,z=path(t,[(0,560,720,.96),(.1,600,700,1.16,b),(b,740,760,2.0,1.9)]); im=cam(housebg(),x,y,z)
        def g(l): view(l,x,y,z); k=min(1,t/(d-.6)); X=lerp(150,660,k); S=lerp(.8,.62,k); runner(l,X,lerp(1290,1085,k),S,t) if t<d-.35 else None; rain(l,t,110,.4,.12)
        put(im,g); w=max(0,1-t/1.6); return light(im,lambda l:(l.glow(300,1250,800,'#fff0c8',.5*w),l.poly([(0,1500),(0,1000),(W,500),(W,1400)],'#fff0c8',.14*w)))
    return f
# ---------------------------------------------------------------- 5 Flur mit nassen Abdruecken
@lru_cache(None)
def hall(doorx=0):
    l=big(); v=[(330,430),(750,430),(750,960),(330,960)]; c=l.c
    l.poly([(0,0),(W,0),v[1],v[0]],'#8d7f68'); l.poly([(0,0),v[0],v[3],(0,1500)],'#a8895c'); l.poly([(W,0),v[1],v[2],(W,1500)],'#8f7048'); l.poly(v,'#b99a6a'); l.poly([(0,1500),v[3],v[2],(W,1500),(W,H),(0,H)],'#7a5233')
    c.save(); c.move_to(0,1500); [c.line_to(*q) for q in(v[3],v[2],(W,1500),(W,H),(0,H))]; c.close_path(); c.clip()
    for i in range(-9,10): l.line([(540+i*42,960),(540+i*260,1920)],'#573821',4,.8)
    for i in range(7): y=960+960*(i/7)**1.9; l.line([(0,y),(W,y)],'#573821',2.5,.25)
    c.restore()
    for a,b in(((0,1500),v[3]),((W,1500),v[2])): l.line([(a[0],a[1]-30),(b[0],b[1]-10)],'#e9dcc0',16)
    l.line([v[3],v[2]],'#e9dcc0',12)
    for i in range(9): k=i/9; X=330*(1-(1-k)**1.5); l.line([(X,430*X/330),(X,1500-540*X/330)],'#8c7048',3,.5); l.line([(W-X,430*X/330),(W-X,1500-540*X/330)],'#775c39',3,.5)
    l.rect(425,530,230,430,'#f0e6d0'); l.rect(441,546,198,414,'#d8c39a'); l.rect(462,575,156,150,'#c2a878',r=6); l.rect(462,755,156,170,'#c2a878',r=6); l.circ(620,750,10,'#8a6a2a'); l.rect(441,950,198,10,'#ffe9a8'); l.glow(540,958,150,'#ffdf90',.8,.4)
    l.ell(540,250,60,26,'#fff3cf'); l.glow(540,270,560,'#ffe2a0',.6)
    # Garderobe rechts: Jacke, Hut und eine rote Leine
    l.poly([(842,500),(1000,420),(1000,452),(842,524)],'#5b3d25'); l.poly([(900,500),(980,470),(1010,900),(890,860)],GREEN); l.ell(945,470,52,20,'#4a4038')
    c.move_to(862,520); c.curve_to(820,640,850,780,866,800); c.curve_to(890,760,880,620,862,520); stroke(l,'#e0352f',11); l.rect(856,792,18,34,'#d9dee2',r=6)
    l.poly([(110,560),(230,590),(230,790),(110,800)],'#5b3d25'); l.poly([(124,580),(218,603),(218,776),(124,782)],'#cfe3ea'); l.poly([(124,700),(218,690),(218,776),(124,782)],'#6f9a6a')
    return pyr(l)
def paw(l,x,y,s,k,al=1.):         # nasser Pfotenabdruck, perspektivisch flach
    if k<=0: return
    c=l.c; c.save(); c.translate(x,y); c.scale(s,s*.5); q=out(k); col='#2c1a10'
    for X,Y,a,b in((0,26,44,36),(-50,-26,17,24),(-18,-52,18,26),(18,-52,18,26),(50,-26,17,24)): l.ell(X,Y,a*q,b*q,col,.62*al); l.ell(X-a*.25,Y-b*.3,a*.4*q,b*.25*q,'#ffe9b8',.55*al)
    c.restore()
STEP=[(540+(-1)**i*(150-i*11)*.9+10,1400-430*(1-(1-i/9)**1.9),1.75*(1-i/9)**1.2+.3) for i in range(9)]
def prints():
    t0=T0('prints'); a=sw('erscheinen')-t0-.3; e=sw('Küchentür')-t0; n=len(STEP)
    def f(t,d):
        x,y,z=path(t,[(0,540,900,1.02),(.2,540,980,1.12,a+1),(a+1.,540,860,1.75,e-a-1+.3),(e+.2,540,780,2.5,1.0)]); sh=3*math.sin(t*50)*(t>e); im=cam(hall(),x,y,z,740,0)
        def g(l):
            view(l,x,y,z)
            for i,(X,Y,S) in enumerate(STEP): q=a+i*(e-a)/(n-1); k=(t-q)/.16; paw(l,X,Y,S,k); w=(t-q)/.5; (l.ell(X,Y,70*S*(1+w),30*S*(1+w),'#ffffff',.25*(1-w)) if 0<w<1 else None)
            if t>e:                         # Kratzen: Tuer zittert, Spaene, Licht flackert
                for i in range(4): l.line([(500+i*20+sh,800),(494+i*20+sh,800+90*ease((t-e)/.5))],'#8a6a40',4,.9)
                l.glow(540,956,170,'#fff0b8',.5+.4*math.sin(t*37),.4)
        put(im,g); return im
    return f
# ---------------------------------------------------------------- 6 Kueche
@lru_cache(None)
def kitch():
    l=big(); c=l.c; lg(l,0,1000,[(0,'#dcc79a'),(1,'#c9ad78')],True); c.rectangle(0,0,W,1000); c.fill(); l.grad(0,990,W,930,'#a06a44','#5c3a24')
    for i in range(1,9): y=990+900*(i/9)**1.6; l.line([(0,y),(W,y)],'#6d4429',4,.6)
    for i in range(-8,9): l.line([(540+i*120,990),(540+i*260,1920)],'#6d4429',4,.6)
    l.rect(60,240,300,250,'#f3ecdc',r=6); l.rect(76,256,268,218,'#233a52'); l.rect(206,256,8,218,'#f3ecdc'); l.rect(76,360,268,8,'#f3ecdc'); l.poly([(60,230),(170,230),(110,500),(60,500)],'#c8574a'); l.poly([(360,230),(250,230),(310,500),(360,500)],'#c8574a')
    l.rect(470,200,560,230,'#6f9a8a',r=8); [l.rect(484+i*182,214,168,202,'#84ae9e',r=6) for i in range(3)]; [l.circ(638+i*182 if i<1 else 500+i*182,390,8,'#e8c050') for i in range(3)]
    for i in range(7): [l.rect(470+i*80,470+j*80,76,76,'#efe7d2' if (i+j)%2 else '#dfd2b2',r=4) for j in range(2)]
    l.rect(430,640,650,360,'#6f9a8a'); [l.rect(446+i*160,668,146,310,'#84ae9e',r=6) for i in range(4)]; [l.circ(576+i*160,740,8,'#e8c050') for i in range(4)]; l.rect(415,616,680,34,'#8a5a38',r=6)
    l.rect(850,520,110,98,'#c8574a',r=18); l.rect(880,496,50,26,'#a8443a',r=8); l.line([(960,560),(1000,540)],'#c8574a',16); l.ell(690,606,62,14,'#f3ecdc')
    # Tisch links, umgekippter Stuhl
    l.line([(90,800),(70,1180)],'#6b4327',30); l.line([(310,800),(330,1120)],'#6b4327',26); l.poly([(-20,770),(350,770),(400,820),(-20,820)],'#8a5a38'); l.rect(200,690,60,80,'#e9e2d0',r=10); l.ell(110,764,70,13,'#f3ecdc')
    c.save(); c.translate(900,1270); c.rotate(1.45); l.rect(-80,-10,170,26,'#7a4d2c',r=6); [l.line([(X,10),(X,150)],'#6b4327',18) for X in(-66,76)]; [l.line([(X,-10),(X,-190)],'#6b4327',18) for X in(-66,-66)]; l.line([(-66,-180),(-66,-20)],'#7a4d2c',26); c.restore()
    l.circ(540,70,60,'#fff3cf'); l.glow(540,90,800,'#fff0c0',.55); return pyr(l)
def lying(l,x,y,s,t,wave=0.,weak=1.):        # Alter Mann am Boden, an den Schrank gelehnt
    c=l.c; c.save(); c.translate(x,y); c.scale(s,s); l.ell(140,16,430,30,'#000000',.35); br=3*math.sin(t*2.4)
    l.line([(120,-60),(330,-96),(500,-22)],'#5d4f42',84); l.line([(110,-44),(360,-34),(560,-16)],'#6a5a4a',84); l.ell(590,-34,36,54,'#7a4a3a'); l.ell(536,-44,32,48,'#6a3f32')
    c.move_to(-180,-10); c.curve_to(-215,-170,-190,-310,-80,-340+br); c.curve_to(30,-350+br,120,-200,170,-110); c.curve_to(190,-40,170,6,130,10); c.close_path(); lg(l,-200,180,[(0,dk(GREEN,.8)),(.5,GREEN),(1,dk(GREEN,.78))]); c.fill(); l.line([(-20,-320+br),(40,-180),(110,-30)],dk(GREEN,.55),6); [l.circ(-2+i*36,-270+i*72,8,'#f0e0b8') for i in range(4)]
    l.poly([(-100,-336+br),(-20,-290+br),(-24,-352+br)],'#f3ede0')
    l.line([(-130,-260),(-214,-130),(-190,-18)],dk(GREEN,.85),62); l.circ(-176,-10,28,'#e6cdbd')
    wx,wy=lerp(150,210,wave),lerp(-70,-330+14*math.sin(t*5),wave); l.line([(-20,-240),(90,lerp(-120,-200,wave)),(wx,wy)],dk(GREEN,1.08),58); l.circ(wx+10,wy-14,29,'#e6cdbd'); [l.line([(wx+10+q*13,wy-24),(wx+12+q*19,wy-58)],'#e6cdbd',14) for q in(-1,0,1)]
    oldhead(l,-84,-470+br,.92,t,-.2+.05*math.sin(t*1.3),0,weak,.7,.5*wave); c.restore()
def kscene(t,x,y,z,wave,weak,sh=0): im=cam(kitch(),x,y,z,740,sh); return put(im,lambda l:(view(l,x,y,z,740,sh),lying(l,400,1160,.92,t,wave,weak)))
def kitchen():
    def f(t,d):
        x,y,z=path(t,[(0,560,780,.98),(.5,470,830,1.3,d-.5)]); im=kscene(t,x,y,z,ease((t-1.4)/.5),.8,10*math.exp(-t*5)*math.sin(t*60)); k=ease(t/.42)
        if k<1: 
            w=540*(1-k)+1e-3
            put(im,lambda l:[(l.poly([(0 if q<0 else W,0),(540+q*(540-w),60*k),(540+q*(540-w),H-60*k),(0 if q<0 else W,H)],'#d8c39a'),) for q in(1,)]) if 0 else put(im,lambda l:(l.poly([(0,0),(W*(1-k),90*k),(W*(1-k),H-90*k),(0,H)],'#d8c39a'),l.poly([(60*(1-k),300),(W*(1-k)*.9,320),(W*(1-k)*.9,900),(60*(1-k),900)],'#c2a878'),l.circ(W*(1-k)*.94,980,26*(1-k)+4,'#8a6a2a')))
        return im
    return f
def flash():
    def f(t,d):
        x,y,z=path(t,[(0,550,900,1.12),(.1,530,920,1.36,d)]); im=cam(yard(),x,y,z)
        def g(l): view(l,x,y,z); k=ease((t-.9)/.5); body(l,290,1290,.98,GREEN,'#f2f2ee',True,k,True); body(l,790,1290,1.04,JACK,HAIRC,False,ease((t-1.3)/.5),False,-1)
        put(im,g); im=light(im,lambda l:l.glow(540,800,1500,'#ffe0a0',.22)); return light(im,lambda l:l.rect(0,0,W,H,'#ffffff',max(0,1-t/.35)))
    return f
def weak():
    def f(t,d):
        x,y,z=path(t,[(0,400,850,1.9),(.1,350,800,2.35,d)]); im=kscene(t,x,y,z,0,1.)
        def g(l):                       # kniender Helfer: Hand mit Jacke auf seiner Schulter
            view(l,x,y,z); k=out((t-.5)/.7); X,Y=lerp(760,500,k),lerp(900,930,k); l.line([(X+330,Y+90),(X+160,Y+50),(X+20,Y)],JACK,66); l.line([(X+52,Y+10),(X+26,Y+2)],dk(JACK,.7),70); l.circ(X,Y-2,30,SKIN); [l.line([(X-8,Y-18+i*13),(X-40,Y-14+i*13)],dk(SKIN,1-.03*i),14) for i in range(4)]
        return put(im,g)
    return f
# ---------------------------------------------------------------- 7 Krankenwagen
def ambul(l,x,y,s,t,a):
    c=l.c; c.save(); c.translate(x,y); c.scale(s,s); b=int(t*7)%2; l.ell(0,2,470,20,'#000000',.4)
    c.move_to(-440,-60); c.line_to(-440,-470); c.curve_to(-438,-490,-430,-494,-410,-494); c.line_to(170,-494); c.line_to(190,-440); c.line_to(300,-300); c.curve_to(400,-280,440,-240,446,-180); c.line_to(446,-60); c.close_path(); lg(l,-494,-60,[(0,'#ffffff'),(.7,'#e6eaec'),(1,'#b9c2c8')],True); c.fill()
    l.rect(-440,-250,886,62,'#e0352f'); l.rect(-440,-180,886,18,'#f6c93a'); l.poly([(120,-440),(176,-440),(272,-306),(120,-306)],'#22384a'); l.rect(-380,-420,170,104,'#9fc3d4',r=10); l.text('112',-60,-320,110,'#e0352f','Poppins',1,1,'c'); l.line([(100,-460),(100,-70)],'#aab4ba',5); l.circ(168,-352,27,SKIN); l.rect(146,-384,44,20,'#e0352f',r=8)
    for X,on in((-350,b),(90,1-b)): l.rect(X-50,-530,100,40,'#2f7fff' if on else '#1a3f80',r=14); (l.glow(X,-516,430,'#3f8fff',.95) if on else None)
    l.poly([(404,-236),(440,-214),(446,-170),(408,-176)],'#fff4cc'); l.glow(430,-200,160,'#fff0b8',.8)
    for X in(-290,290): l.circ(X,-64,86,'#0b0f13'); wheel_(l,X,a)
    c.restore()
def ambu():
    def f(t,d):
        x,y,z=path(t,[(0,560,780,1.0),(.1,540,820,1.12,d)]); im=cam(housebg(),x,y,z); k=out(t/1.5); X=lerp(-560,420,k); b=int(t*7)%2
        def g(l): view(l,x,y,z); ambul(l,X,1260+2*math.sin(t*30)*(1-k),.84,t,X/60); rain(l,t,90,.4,.12)
        put(im,g); return light(im,lambda l:l.glow(200 if b else 900,500,1000,'#2f6fff',.45))
    return f
# ---------------------------------------------------------------- 8 Frage, Foto, Bruno
def paperwall(l):
    l.grad(0,0,W,H,'#c9ad78','#a58753'); [l.line([(i*90+20,0),(i*90+20,H)],'#b59962',26,.55) for i in range(13)]
def photoart(l,dog=True):              # Inhalt des Fotos, Ausschnitt 760 x 560 um (0,0)
    c=l.c; c.save(); c.rectangle(-400,-310,800,620); c.clip(); l.grad(-400,-310,800,420,'#8fcdf0','#e4f4f7'); l.circ(300,-230,44,'#fff6cf'); [fir(l,-380+i*90,70,300+60*(i%3),'#5f9f7c',i) for i in range(10)]; l.grad(-400,60,800,260,'#8cc06a','#5d9a52'); l.rect(-400,210,800,110,'#d2bd96')
    car(l,160,262,1.12,0,driver=False,lights=0,day=True)
    c.save(); c.translate(160,262); c.scale(1.12,1.12); wx,wy=-188,-284; l.poly([(-276,-332),(-100,-332),(-100,-232),(-274,-232)],'#1f3444'); r=random.Random(2); [l.glow(-262+r.random()*150,-322+r.random()*80,44,'#ffffff',.7) for _ in range(9)]; c.restore()
    c.save(); c.rectangle(-400,-310,800,314); c.clip(); (doghead(l,-52,-96,.60,1.5) if dog else None); c.restore()
    c.restore()
@lru_cache(None)
def wallphoto():
    l=big(); c=l.c; paperwall(l); l.rect(80,390,920,740,'#000000',.25,r=10); l.rect(70,370,920,740,'#6b4327',r=10); l.rect(88,388,884,704,'#8f5f38',r=6); l.rect(110,410,840,660,'#f7f1e2'); c.save(); c.translate(530,740); photoart(l); c.restore(); l.poly([(130,430),(330,430),(200,1050),(130,1050)],'#ffffff',.13); return pyr(l)
PH=(530,740)
def ask():
    bg=lay(); paperwall(bg); bg.c.save(); bg.c.translate(850,480); bg.c.scale(.30,.30); bg.rect(-460,-370,920,740,'#6b4327',r=10); bg.rect(-420,-330,840,660,'#f7f1e2'); photoart(bg,False); bg.c.restore(); bg.rect(60,300,300,330,'#f3ecdc'); bg.rect(78,318,264,294,'#1d3148'); bg.rect(204,318,10,294,'#f3ecdc'); B=bg.rgb()
    def f(t,d):
        im=B.copy(); b=int(t*5)%2
        def g(l):
            l.c.save(); l.c.rectangle(78,318,264,294); l.c.clip(); l.glow(140 if b else 280,470,260,'#3f8fff',.8); l.c.restore(); c=l.c; br=5*math.sin(t*2.2)
            l.rect(70,780,840,420,'#ffffff',r=110); l.rect(90,800,800,380,'#e8eef2',r=100); c.move_to(70,1920); c.line_to(90,1200); c.curve_to(110,1040,300,1010+br,480,1010+br); c.curve_to(680,1010+br,870,1040,890,1200); c.line_to(920,1920); c.close_path(); l.fill(GREEN); c.move_to(30,1920); c.line_to(50,1240+br); c.curve_to(300,1150+br,700,1150+br,930,1240+br); c.line_to(960,1920); c.close_path(); l.fill('#d9774a'); [l.line([(50,1300+i*120+br),(930,1300+i*120+br)],'#f0a070',22,.8) for i in range(5)]
            oldhead(l,480,800+br*.5,1.28,t,.04*math.sin(t*1.5),.5,.15,.8*ease((t-.4)/.5),1. if t<d-.3 else 0)
        put(im,g); im=light(im,lambda l:l.glow(0 if b else 400,300,800,'#2f6fff',.22)); return zoom(im,1+.16*ease(t/d)+.25*ease((t-d+.55)/.6),.62,.34)
    return f
def photo():
    r=nxt('photo'); h=sw('Hund')-T0('photo')
    def f(t,d):
        x,y,z=path(t,[(0,790,800,2.5),(.1,805,790,2.15,r-.2),(r-.2,480,690,1.9,1.5),(h,478,670,2.35,1.6)]); im=cam(wallphoto(),x,y,z); u=(t*.35)%1; return light(im,lambda l:l.poly([(u*2400-700,0),(u*2400-560,0),(u*2400-860,H),(u*2400-1000,H)],'#ffffff',.10))
    return f
def bruno():                # Dieselbe beschlagene Scheibe wie in Teil 1, jetzt sieht man, wer davor sitzt
    a=sw('Bruno,')-T0('bruno'); e=sw('gestorben.')-T0('bruno'); D=lay(); 
    def f(t,d):
        x,y,z=path(t,[(0,540,640,1.19),(.2,545,640,1.45,d)]); br=.45+.35*math.sin(t*4); im=rearscene(t,x,y,z,0,br,0,0,0,0,300.); k=.9*ease((t-.1)/1.3)*(1-.75*ease((t-e)/.9)); g=lay(); view(g,x,y,z); g.c.rectangle(0,0,W,892); g.c.clip(); doghead(g,545,600,1.0,t,1.,0.,.10*math.sin(t*1.6)); A=g.arr(); over(im,A,0,0,k)
        im=light(im,lambda l:(view(l,x,y,z),l.glow(545,640,520,'#ffcf80',.45*k)))
        def s(l):
            view(l,x,y,z); q=random.Random(6)
            for i in range(26): w=(t*(.18+.2*q.random())+q.random())%1; l.circ(260+q.random()*580+20*math.sin(t+i),950-650*w,2.5+4*q.random(),'#ffe6b0',.8*k*math.sin(math.pi*w))
        return put(im,s)
    return f
# ---------------------------------------------------------------- 9 Heimfahrt
def sadbust(l,x,y,s,t,look,smile):
    driverbust(l,x,y,s,t,look,0.); c=l.c; c.save(); c.translate(x,y); c.scale(s,s); l.ell(0,113,46,17,mixc(SKIN,'#6b4a38',.28)); k=18*smile-7*(1-smile); c.move_to(-40,112-k*.6); c.curve_to(-18,112+k,18,112+k,40,112-k*.6); stroke(l,'#7a3a32',7)
    if smile>.5: [l.ell(q*92,62,20,11,'#e88a6a',.35*smile) for q in(-1,1)]
    c.restore()
def empty():
    t0=T0('empty'); b=sw('zum')-t0 if 0 else [w[1] for w in T['words'] if w[0]=='zum' and w[1]>t0][0]-t0-.1
    def f(t,d):
        if t<b:
            x,y,z=path(t,[(0,540,760,1.05),(.1,CL[0]+40,1030,2.0,b)]); return cock(t,x,y,z,62,{},speed=18.)
        u=t-b; x,y,z=path(u,[(0,480,720,1.28),(.1,520,760,1.02,d-b)]); im=cam(cabinback(),x,y,z); im=sweep(im,t,2.4,.3); put(im,lambda l:(view(l,x,y,z),sadbust(l,345,690,1.12,t,.9*math.sin(u*1.1),0.))); return im
    return f
def last():
    t0=T0('last'); q=sw('piept')-t0-.05; r=nxt('last'); g0=sw('neben')-t0-.1
    def f(t,d):
        if t<r+.15+.45:
            x,y,z=path(t,[(0,540,900,1.3),(q-.1,CL[0]+20,CL[1]-5,3.4,.8),(r,CL[0]+22,CL[1],4.6,1.)]); return cock(t,x,y,z,62,{'fr':1} if t>q else {},3*math.exp(-max(0,t-q)*5)*math.sin(t*70),0,speed=18.)
        u=t-r-.6; x,y,z=path(u,[(0,560,760,1.12),(.1,605,800,1.24,d-r-.6)]); im=cam(cabinback(),x,y,z); im=sweep(im,t,2.4,.25); k=ease((t-g0)/1.1)
        g=lay(); view(g,x,y,z); dogsit(g,815,1290,.84,t); im=light(im,lambda l:(view(l,x,y,z),l.glow(830,900,560,'#ffc870',.5*k))); over(im,g.arr(),0,0,.72*k)
        sm=ease((t-g0-.35)/.5); put(im,lambda l:(view(l,x,y,z),sadbust(l,345,690,1.12,t,ease((t-g0+.2)/.3)*1.1,sm)))
        return im
    return f
SC=dict(follow=follow,sleeve=sleeve,back=back,please=please,house=house,prints=prints,kitchen=kitchen,flash=flash,weak=weak,ambu=ambu,ask=ask,photo=photo,bruno=bruno,empty=empty,last=last)
