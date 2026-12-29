from more import *
from functools import lru_cache
ENDC=('Teil 2?','Wer steht da vor mir?')
SS=2
# ---------------------------------------------------------------- Grundwerkzeug
def lerp(a,b,k): return a+(b-a)*k
def path(t,keys):       # keys: (Zeit, x, y, Zoom, Dauer)
    x,y,z=keys[0][1:4]
    for q,a,b,c,du in keys[1:]: k=ease((t-q)/du); x,y,z=lerp(x,a,k),lerp(y,b,k),z*(c/z)**k
    return x,y,z
def big(): l=L(W*SS,H*SS); l.c.scale(SS,SS); return l
def pyr(l,alpha=False):
    im=l.arr() if alpha else l.rgb()
    return [(1,cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA)),(SS,im)]
def cam(P,cx,cy,z,ty=740,dx=0,dy=0):      # Bildpunkt (cx,cy) landet bei (540,ty), Vergroesserung z
    s,im=next((q for q in P if q[0]>=z*.95),P[-1]); k=z/s; A=im.shape[2]==4
    return cv2.warpAffine(im,np.float32([[k,0,540-k*cx*s+dx],[0,k,ty-k*cy*s+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT if A else cv2.BORDER_REPLICATE)
def view(l,x,y,z,ty=740,dx=0,dy=0): c=l.c; c.translate(540+dx,ty+dy); c.scale(z,z); c.translate(-x,-y)
def put(im,fn,al=1.): l=lay(); fn(l); over(im,l.arr(),0,0,al); return im
def light(im,fn): l=lay(); fn(l); return cv2.add(im,l.rgb())
def idx(n): return [l[0] for l in LN].index(n)
def sl(n): return [w[1] for w in T['words'] if w[0].startswith(n)][-1]
dk=lambda h,k:'#%02x%02x%02x'%tuple(int(min(255,255*v*k)) for v in hx(h))
def mixc(a,b,k): return '#%02x%02x%02x'%tuple(int(255*lerp(p,q,k)) for p,q in zip(hx(a),hx(b)))
def lg(l,x0,x1,st,vert=False):
    g=C.LinearGradient(0,x0,0,x1) if vert else C.LinearGradient(x0,0,x1,0)
    for q,k in st: g.add_color_stop_rgb(q,*hx(k))
    l.c.set_source(g)
RED='#b0353a'; JACK='#e0a732'; SKIN='#e6b48c'; HAIRC='#3a261d'; WARN='#ff3b30'
# ---------------------------------------------------------------- Nachtwald
def fir(l,x,y,h,c,seed=0):
    r=random.Random(seed); l.rect(x-h*.02,y-h*.12,h*.04,h*.13,dk(c,.6))
    for i in range(4):
        w=h*(.24-.045*i); y0=y-h*(.09+.2*i); l.poly([(x-w,y0),(x-w*.5,y0-h*.03),(x-w*.15,y0+h*.01),(x+w*.3,y0-h*.02),(x+w,y0+h*r.uniform(-.01,.01)),(x,y0-h*.36)],c if i%2 else dk(c,.88))
def rain(l,t,n=90,a=.35,sl_=.16,v=2600,y0=0,y1=H):
    r=random.Random(5)
    for i in range(n):
        x,o,k=r.random()*1300-60,r.random(),r.uniform(.6,1.2); y=y0+((o*(y1-y0)+t*v*k)%(y1-y0)); L_=60*k; l.line([(x,y),(x-L_*sl_,y+L_)],'#c5dcee',2.2*k,a)
def drive(l,t,hy=600,v=26.,vx=540):       # Strasse aus Fahrersicht
    l.grad(0,0,W,hy+4,'#0f2036','#3f6078'); l.circ(800,250,46,'#e9eed8',.55); l.glow(800,250,260,'#cfe0ea',.3)
    r=random.Random(2)
    for i in range(34): X=i*36-30; fir(l,X,hy+10,r.uniform(90,190),'#27465a',i)
    l.grad(0,hy,W,H-hy,'#20383c','#101d20'); f=760.
    Y=lambda z:hy+1.25*f/z; X=lambda x,z:vx+x*f/z
    l.poly([(X(-3.4,1.2),Y(1.2)),(X(-3.4,90),Y(90)),(X(3.4,90),Y(90)),(X(3.4,1.2),Y(1.2))],'#37444f')
    l.glow(540,hy+170,520,'#ffe7b0',.5,.5)
    for s in(-1,1): l.poly([(X(s*3.1,1.2),Y(1.2)),(X(s*3.1,90),Y(90)),(X(s*3.0,90),Y(90)),(X(s*2.95,1.2),Y(1.2))],'#dfe6e4',.8)
    for i in range(12):
        z=((i*7.-v*t)%84)+1.5; l.poly([(X(-.09,z),Y(z)),(X(-.09,z+3),Y(z+3)),(X(.09,z+3),Y(z+3)),(X(.09,z),Y(z))],'#f3f0dc',.9)
    tr=[]
    for i in range(44): tr.append((((i*2.-v*t)%88)+3.2,i))
    for z,i in sorted(tr,reverse=True):
        q=random.Random(i); s=-1 if i%2 else 1; x=s*(5.4+q.random()*3.5); k=min(1,z/60); near=max(0,1-z/26); fir(l,X(x,z),Y(z),(6+3*q.random())*f/z,mixc(mixc('#1d4a45','#7a8f5a',near*.45),'#38586c',k**.6),i)
        if i%6==0: px=X(s*3.9,z); h=1.*f/z; l.rect(px-h*.06,Y(z)-h,h*.12,h,'#e8ecec'); l.rect(px-h*.05,Y(z)-h*.8,h*.1,h*.18,'#ff7a3a')
# ---------------------------------------------------------------- Gurtanzeige: Auto von oben, Mittelpunkt (0,0), Breite 440, Hoehe 860
SEAT={'fl':(-88,-80),'fr':(88,-80),'rl':(-108,170),'rm':(0,170),'rr':(108,170)}
def seatmap(l,on,t):
    c=l.c; c.move_to(-150,-420); c.curve_to(-60,-450,60,-450,150,-420); c.curve_to(215,-390,215,-300,212,-200); c.line_to(214,330); c.curve_to(212,410,170,425,120,428); c.line_to(-120,428); c.curve_to(-170,425,-212,410,-214,330); c.line_to(-212,-200); c.curve_to(-215,-300,-215,-390,-150,-420); c.close_path()
    lg(l,-215,215,[(0,'#28486a'),(.5,'#3b638c'),(1,'#28486a')]); c.fill_preserve(); c.set_source_rgb(*hx('#a9d4f5')); c.set_line_width(7); c.stroke()
    l.poly([(-168,-218),(-140,-262),(140,-262),(168,-218),(150,-176),(-150,-176)],'#12263a'); l.poly([(-150,330),(150,330),(166,376),(-166,376)],'#12263a')
    for s in(-1,1): l.ell(s*228,-196,24,13,'#a9d4f5'); l.line([(s*92,-420),(s*110,-280)],'#a9d4f5',3,.5); l.ell(s*150,-408,30,14,'#fff3c0'); l.rect(s*170-26,404,52,14,'#ff6a5a',r=6)
    p=.5+.5*math.sin(t*9)
    for n,(x,y) in SEAT.items():
        k=on.get(n,0); w=124 if n[0]=='f' else 100
        col='#3fcf7a' if n=='fl' else mixc('#6f8fae',WARN,k)
        if k>0: l.glow(x,y+10,210,WARN,.75*k*(.55+.45*p))
        l.rect(x-w/2,y-10,w,104,col,r=22); l.rect(x-w/2+8,y+50,w-16,56,dk(col,.82),r=18); l.rect(x-30,y-52,60,42,col,r=14)
        if n=='fl' or k>.5:
            l.circ(x,y+18,17,'#ffffff'); c.move_to(x-32,y+88); c.curve_to(x-32,y+36,x+32,y+36,x+32,y+88); c.close_path(); l.fill('#ffffff'); l.line([(x-24,y+44),(x+26,y+84)],col,9)
# ---------------------------------------------------------------- Cockpit
CL=(400,1062)      # Mitte Anzeige
NV=(872,980)       # Mitte Navi
def cluster_static(l):
    x,y=CL; l.rect(x-268,y-122,536,236,'#0a121b',r=60); 
    for s in(-1,1):
        X=x+s*172; l.circ(X,y,92,'#152739'); l.circ(X,y,84,'#0c1621')
        for i in range(11): a=2.45+i*.437; l.line([(X+70*math.cos(a),y+70*math.sin(a)),(X+80*math.cos(a),y+80*math.sin(a))],'#cfe6f7',3)
    l.rect(x-74,y-108,148,212,'#0f2135',r=16)
def needles(l,v,t):
    x,y=CL
    for s,k in((-1,v/200),(1,.3+.2*v/120)):
        X=x+s*172; a=2.45+4.37*k; l.line([(X,y),(X+68*math.cos(a),y+68*math.sin(a))],'#ff7a4a',6); l.circ(X,y,13,'#dfe8ee')
    l.text(str(int(v)),x-172,y+62,28,'#ffffff','Poppins',1,1,'c')
def smallmap(l,on,t): l.c.save(); l.c.translate(CL[0],CL[1]+15); l.c.scale(.195,.195); seatmap(l,on,t); l.c.restore()
@lru_cache(None)
def cockpit():
    l=big(); c=l.c; l.rect(0,0,W,H,'#223244'); lg(l,0,H,[(0,'#2c3d50'),(.4,'#2c4055'),(1,'#15202c')],True); c.rectangle(0,0,W,H); c.fill()
    c.save(); c.set_operator(C.OPERATOR_CLEAR); c.move_to(110,210); c.curve_to(300,176,780,176,970,210); c.curve_to(1010,216,1016,240,1022,270); c.line_to(1080,640); c.line_to(1080,790); c.line_to(0,790); c.line_to(0,640); c.line_to(58,270); c.curve_to(64,240,70,216,110,210); c.close_path(); c.fill(); c.restore()
    for s in(0,1): X=lambda x:W-x if s else x; l.poly([(X(0),0),(X(150),0),(X(98),214),(X(56),270),(X(0),660)],'#33485d'); l.line([(X(56),270),(X(0),640)],'#4d6880',5)
    l.ell(300,90,190,46,'#1f2d3b'); l.ell(800,90,190,46,'#1f2d3b')
    # Armaturenbrett
    c.move_to(0,770); c.curve_to(250,735,830,735,1080,770); c.line_to(1080,1920); c.line_to(0,1920); c.close_path(); lg(l,740,1500,[(0,'#3d566d'),(.15,'#2c4257'),(1,'#131d28')],True); c.fill()
    l.line([(0,772),(260,748),(540,744),(820,748),(1080,772)],'#6f90ab',4,.7)
    c.move_to(90,1010); c.curve_to(100,850,700,850,710,1010); c.line_to(700,1200); c.line_to(100,1200); c.close_path(); l.fill('#1a2836'); c.move_to(90,1010); c.curve_to(100,850,700,850,710,1010); c.set_source_rgb(*hx('#6385a2')); c.set_line_width(6); c.stroke()
    cluster_static(l)
    l.rect(NV[0]-172,NV[1]-132,344,264,'#0d151d',r=26); l.rect(NV[0]-158,NV[1]-118,316,236,'#0e2034',r=14)
    for q in(-1,1):
        X=NV[0]+q*90; l.rect(X-76,1150,152,84,'#101a24',r=16)
        for i in range(4): l.rect(X-66,1162+i*17,132,6,'#42596e',r=3)
    for i in range(3): l.circ(NV[0]-104+i*104,1312,40,'#101a24'); l.circ(NV[0]-104+i*104,1312,30,'#4b647b'); l.line([(NV[0]-104+i*104,1312),(NV[0]-104+i*104+12*(i-1),1288)],'#ffffff',5)
    l.rect(720,1390,310,300,'#1d2c3b',r=30); l.rect(850,1430,50,170,'#0d151d',r=20); l.circ(875,1440,44,'#4b647b')
    return pyr(l,True)
def hand(l,x,y,r,s=1,flip=1):
    c=l.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(flip*s,s)
    l.poly([(-62,40),(62,40),(130,560),(-90,560)],JACK); l.poly([(20,40),(62,40),(130,560),(60,560)],dk(JACK,.78)); l.rect(-68,22,136,46,dk(JACK,.7),r=16)
    l.rect(-56,-52,112,96,SKIN,r=36)
    for i in range(4): l.rect(-60+i*30,-88,29,86,dk(SKIN,1.05),r=14); l.line([(-31+i*30,-66),(-31+i*30,-14)],dk(SKIN,.72),3,.6)
    l.rect(34,-40,70,30,dk(SKIN,.95),r=15); c.restore()
@lru_cache(None)
def wheel():
    l=big(); c=l.c; X,Y=400,1330
    for r,w,k in((372,66,'#0c131a'),(374,50,'#2a3a4a'),(380,12,'#5b7690')): c.new_sub_path(); c.arc(X,Y,r,0,7); c.set_source_rgb(*hx(k)); c.set_line_width(w); c.stroke()
    l.poly([(60,1300),(300,1270),(300,1380),(64,1370)],'#1c2935'); l.poly([(740,1300),(500,1270),(500,1380),(736,1370)],'#1c2935'); l.poly([(350,1420),(450,1420),(436,1690),(364,1690)],'#1c2935')
    l.ell(X,1335,150,112,'#101922'); l.ell(X,1330,140,102,'#2a3a4a'); l.circ(X,1330,38,'#4b647b'); l.circ(X,1330,28,'#2a3a4a')
    hand(l,66,1130,.12,1.05); hand(l,734,1130,-.12,1.05,-1); return pyr(l,True)
def mirrorsmall(l,t):
    l.line([(700,170),(700,230)],'#15202a',16); l.rect(520,214,360,122,'#15202a',r=44); l.c.save(); l.c.rectangle(536,228,328,94); l.c.clip(); l.grad(536,228,328,94,'#4a6d88','#2a4055'); l.rect(600,246,200,40,'#7fa0b8',r=10)
    for i in range(3): l.rect(566+i*94,266,60,40,'#1c2c3a',r=14)
    l.rect(536,292,328,40,'#263b4e'); l.c.restore()
def bone(l,x,y,t,s=1.):
    a=.16*math.sin(t*2.6); c=l.c; c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); l.line([(0,0),(0,92)],'#e8dcc0',4)
    for q in(-1,1): l.circ(q*34,112,15,'#f0c45a'); l.circ(q*34,132,15,'#f0c45a')
    l.rect(-32,110,64,24,'#f0c45a'); l.circ(0,98,6,'#8a6a2a'); c.restore()
def wiper(l,t):
    a=1.0-1.35*(.5-.5*math.cos(t*3.6)); 
    for X in(300,840): l.line([(X,800),(X-430*math.cos(a+.25),800-430*math.sin(a+.25))],'#0c141c',11)
def cock(t,x,y,z,v=78,on={},dx=0,dy=0,nav=None,speed=26.):
    l=lay(); view(l,x,y,z,740,dx,dy); l.c.save(); l.c.rectangle(0,120,W,700); l.c.clip(); drive(l,t,610,speed); rain(l,t,60,.45,.1,1500,150,800); wiper(l,t); l.c.restore(); im=l.rgb(); over(im,cam(cockpit(),x,y,z,740,dx,dy))
    def g(l):
        view(l,x,y,z,740,dx,dy); needles(l,v,t); smallmap(l,on,t); mirrorsmall(l,t); bone(l,700,336,t)
        if nav: nav(l)
        else: l.line([(NV[0]-60,NV[1]+80),(NV[0]-20,NV[1]+10),(NV[0]+50,NV[1]-90)],'#4fa3ff',12); l.poly([(NV[0]-20,NV[1]-14),(NV[0]-38,NV[1]+30),(NV[0]-20,NV[1]+18),(NV[0]-2,NV[1]+30)],'#ffffff')
        if any(on.values()): l.glow(CL[0]-0,CL[1]+40,330,WARN,.22*(.5+.5*math.sin(t*9)))
    put(im,g); over(im,cam(wheel(),x,y,z,740,dx,dy)); return im
def sweep(im,t,per=1.9,k=.3):       # vorbeiziehendes Licht
    u=(t%per)/per; return light(im,lambda l:(l.poly([(u*2200-900,0),(u*2200-600,0),(u*2200-900,H),(u*2200-1300,H)],'#ffd9a0',.10*k/.3),l.glow(u*2200-800,700,700,'#ffd9a0',k*.5)))
def dash():
    q=sw('piept')-.05
    def f(t,d):
        x,y,z=path(t,[(0,540,760,1.02),(q-.1,400,1062,3.0,1.0),(q+1.8,400,1066,3.7,2.6)]); b=1 if t>q else 0
        return cock(t,x,y,z,78,{'rl':b},2*math.sin(t*23),2*math.sin(t*31))
    return f
# ---------------------------------------------------------------- Blick in den Rueckspiegel
@lru_cache(None)
def bench():        # Rueckbank im Spiegel, Heckscheibe durchsichtig
    l=big(); c=l.c; l.rect(0,0,W,H,'#31475b'); lg(l,480,1000,[(0,'#3c556c'),(1,'#22323f')],True); c.rectangle(0,0,W,H); c.fill()
    c.save(); c.set_operator(C.OPERATOR_CLEAR); c.move_to(270,560); c.curve_to(400,540,680,540,810,560); c.line_to(860,730); c.line_to(220,730); c.close_path(); c.fill(); c.restore()
    for s in(-1,1): X=540+s*400; l.poly([(X-90,560),(X+90,560),(X+100,760),(X-100,760)],'#1a2a38'); l.line([(540+s*355,560),(540+s*330,900)],'#6d879c',14); l.rect(540+s*330-20,880,40,46,'#c9d3da',r=8); l.rect(540+s*330-12,888,24,12,'#d8433a',r=4)
    for X in(300,540,780): l.rect(X-68,664,136,92,'#5f7d96',r=30); l.rect(X-60,670,120,40,'#7796ae',r=20)
    l.rect(120,736,840,250,'#4e6b84',r=50); 
    for X in(400,680): l.line([(X,750),(X,980)],'#31485c',7)
    for X in(260,540,820): l.rect(X-96,770,192,190,'#5f7d96',r=36); l.line([(X-60,830),(X+60,830)],'#46627a',4); l.line([(X-60,890),(X+60,890)],'#46627a',4)
    l.rect(90,950,900,120,'#6b8ba5',r=46); l.line([(120,1000),(960,1000)],'#46627a',4); return pyr(l,True)
def mirror():
    t0=T0('mirror'); q=sw('Rückbank')-t0-.2
    fr=big(); fr.rect(0,0,W,H,'#26384a'); lg(fr,0,H,[(0,'#3a5067'),(1,'#1a2734')],True); fr.c.rectangle(0,0,W,H); fr.c.fill(); fr.line([(540,0),(540,480)],'#121b24',60); fr.rect(30,470,1020,560,'#0d151d',r=130); fr.rect(44,480,992,540,'#33485c',r=122); fr.c.set_operator(C.OPERATOR_CLEAR); fr.c.new_path(); fr.rect(66,502,948,496,'#000000',r=104); F=pyr(fr,True)
    def f(t,d):
        x,y,z=path(t,[(0,540,760,.98),(.1,540,760,1.16,q),(q,540,800,1.5,1.6)]); l=lay(); view(l,x,y,z); drive(l,-t,600,20.); rain(l,t,40,.4,.0,1200,520,760); im=l.rgb()
        for s in(-1,1): pass
        over(im,cam(bench(),x,y,z)); im=sweep(im,t,1.5,.34)
        def g(l):
            view(l,x,y,z); s=.10*math.sin(t*2.2); l.ell(820,985,70,16,'#2f4659',.0+.7*ease((t-q)/1.5)); l.ell(820,978,60,9,'#86a6bf',.4*ease((t-q)/1.5))
        put(im,g); over(im,cam(F,x,y,z)); put(im,lambda l:(view(l,x,y,z),bone(l,540,1010,t,1.5))); return im
    return f
# ---------------------------------------------------------------- Auto von der Seite, (0,0) = Mitte unten, faehrt nach rechts, 900 lang
def carpath(c):
    c.move_to(-440,-58); c.curve_to(-462,-100,-456,-170,-446,-214); c.line_to(-408,-338); c.curve_to(-400,-362,-380,-368,-350,-370); c.line_to(30,-370); c.curve_to(80,-368,110,-340,205,-226); c.curve_to(300,-216,400,-200,436,-168); c.curve_to(460,-140,458,-90,452,-58); c.close_path()
def wheel_(l,x,a):
    l.circ(x,-68,74,'#0e1318'); l.circ(x,-68,48,'#aebcc6'); l.circ(x,-68,40,'#55636e')
    for i in range(5): q=a+i*math.tau/5; l.line([(x,-68),(x+42*math.cos(q),-68+42*math.sin(q))],'#d9e3ea',11)
    l.circ(x,-68,11,'#8a99a5')
def car(l,x,y,s,a=0,driver=True,lights=1.,brake=0.,rdoor=0.,fdoor=0.,fogk=0.,cabin=0.,day=False,dome=False):
    c=l.c; c.save(); c.translate(x,y); c.scale(s,s); body=RED if not day else '#c23f43'
    l.ell(0,2,470,20,'#000000',.4)
    if lights>0:
        g=C.LinearGradient(440,0,1300,0); g.add_color_stop_rgba(0,1,.93,.7,.6*lights); g.add_color_stop_rgba(1,1,.93,.7,0); c.move_to(438,-160); c.line_to(1300,-330); c.line_to(1300,30); c.line_to(438,-120); c.close_path(); c.set_source(g); c.fill()
    carpath(c); lg(l,-370,-58,[(0,dk(body,1.35)),(.45,body),(.55,dk(body,.85)),(1,dk(body,.5))],True); c.fill()
    c.save(); c.translate(0,0)
    glass='#23394c' if not day else '#9cc8dd'; warm=mixc(glass,'#ffcf87',cabin)
    W1=[(-392,-228),(-372,-326),(-306,-340),(-300,-228)]; W2=[(-280,-228),(-286,-340),(-96,-340),(-96,-228)]; W3=[(-72,-228),(-72,-340),(28,-340),(66,-326),(152,-228)]
    for w in(W1,W2,W3): l.poly(w,warm)
    c.restore()
    for w in(W2,W3):                    # Kopfstuetzen
        X=(w[0][0]+30) if w is W2 else -44; l.rect(X,-300,44,72,'#15222e' if not day else '#4a5f6e',.85,r=14)
    if driver: l.circ(22,-282,27,SKIN); c.new_sub_path(); c.arc(20,-290,29,math.pi*.8,math.pi*1.95); c.close_path(); l.fill(HAIRC); l.poly([(-20,-228),(-8,-252),(44,-252),(58,-228)],JACK); l.line([(44,-240),(92,-246)],JACK,13); l.circ(96,-247,9,SKIN)
    if fogk>0: c.save(); c.move_to(*W2[0]); [c.line_to(*p) for p in W2[1:]]; c.close_path(); c.clip(); l.glow(-190,-275,90,'#ffffff',.9*fogk); c.restore()
    for w in(W1,W2,W3): l.poly([(w[1][0]+14,w[1][1]+4),(w[1][0]+44,w[1][1]+4),(w[0][0]+34,-230),(w[0][0]+12,-230)],'#ffffff',.13)
    for w in(W1,W2,W3): c.move_to(*w[0]); [c.line_to(*p) for p in w[1:]]; c.close_path(); c.set_source_rgb(*hx('#121a21')); c.set_line_width(7); c.set_line_join(1); c.stroke()
    l.line([(-370,-378),(20,-378)],'#c3ced6',8)
    for X0 in(-290,-84,160): l.line([(X0,-222),(X0,-150 if X0==-290 else -80)],dk(body,.4),4)
    l.line([(-440,-176),(440,-164)],dk(body,1.5),4,.5); l.line([(-440,-84),(450,-84)],'#1a2026',14,.8)
    for X in(-130,112): l.rect(X-22,-206,46,13,dk(body,.45),r=6); l.rect(X-22,-209,46,9,'#d9e3ea',r=4)
    l.rect(130,-246,30,28,dk(body,.8),r=8); l.rect(-454,-206,20,62,'#ff4a3a',r=6); l.poly([(402,-184),(438,-164),(446,-128),(408,-136)],'#fff4cc'); l.rect(434,-96,26,26,'#2a3238',r=5)
    if lights>0: l.glow(430,-150,120,'#fff0b8',.8*lights)
    l.glow(-448,-175,90+130*brake,'#ff2a1a',.55*lights+.4*brake)
    for X in(-285,285): c.new_sub_path(); c.arc(X,-68,88,math.pi,0); c.close_path(); l.fill('#0b0f13')
    wheel_(l,-285,a); wheel_(l,285,a)
    if rdoor>0 or fdoor>0:
        for k,(x0,x1,ws) in((rdoor if rdoor>.02 else 0,(-86,-284,W2)),(fdoor,(160,-80,W3))):
            if k<=0: continue
            l.poly([(x0,-344),(x1,-344),(x1,-66 if x1>-200 else -165),(x1+(70 if x1<-200 else 0),-66),(x0,-66)],'#ffca80' if dome else '#1a2632')
            l.rect(min(x0,x1)+20,-200,abs(x1-x0)-40,110,'#7a5a3e' if dome else '#33485c',r=20); l.rect(min(x0,x1)+24,-318,56,130,'#8a6848' if dome else '#33485c',r=20)
            a_=k*1.25; w=(x1-x0)*math.cos(a_); e=60*math.sin(a_); P=lambda u,Y:(x0+w*u,Y+(e*u if Y>-200 else -e*.5*u))
            l.poly([P(0,-344),P(1,-344)]+([P(1,-160),P(.62,-66)] if x1<-200 else [P(1,-66)])+[P(0,-66)],dk(body,.8)); l.poly([P(.1,-332),P(.9,-332),P(.9,-228),P(.1,-228)],'#35506a',.95); l.rect(P(.72,-206)[0]-16,P(.72,-206)[1],32,10,'#d9e3ea',r=4)
    c.restore()
def forest(l,o,gy=1010,day=False):      # seitlich vorbeiziehender Wald, o = gefahrene Pixel
    if day: l.grad(-700,0,2500,gy,'#8fcdf0','#e4f4f7')
    else: l.grad(-700,-300,2500,gy+300,'#142a45','#47687e'); l.circ(790,330,58,'#f0f2dc',.8); l.glow(790,330,330,'#d5e4ea',.35)
    for q,(k,h,col,dc,n) in enumerate(((.12,430,'#2f5368','#9cc7b4',13),(.3,600,'#234a50','#6fae86',10),(.62,820,'#18393c','#4b9268',8))):
        n=14; tw=n*165
        for i in range(n): r=random.Random(i*7+q); x=((i*165+r.random()*70-o*k)%tw)-700; fir(l,x,gy+6,h*r.uniform(.75,1.05),dc if day else col,i)
def roadside(l,o,gy=1010):
    l.grad(-700,gy-14,2500,50,'#1f3b33','#1a3230'); l.grad(-700,gy+34,2500,H,'#46586a','#1b2732')
    for i in range(8): x=((i*330-o)%2640)-800; l.poly([(x,gy+215),(x+170,gy+215),(x+158,gy+236),(x-14,gy+236)],'#e9ecd8',.75)
    for i in range(6): x=((i*430-o*.96)%2580)-800; l.rect(x,gy-76,16,100,'#e6ebeb'); l.rect(x+2,gy-60,12,20,'#ff7a3a')
def beam(l,p,y0,y1,a):
    g=C.LinearGradient(0,y0,0,y1); g.add_color_stop_rgba(0,1,.8,.5,a); g.add_color_stop_rgba(1,1,.8,.5,0); c=l.c; c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.set_source(g); c.fill()
def body(l,x,y,s,coat,hair,old=False,arm=0.,keyh=False,flip=1,scared=False):   # stehende Figur, y=Fuss, 620 hoch
    c=l.c; c.save(); c.translate(x,y); c.scale(s*flip,s); l.ell(0,2,120,16,'#000000',.3)
    for q in(-1,1): l.rect(q*36-26,-270,52,262,'#3d4f66' if not old else '#6a5a4a',r=14); l.rect(q*40-34,-26,70,28,'#2a2420',r=12)
    c.move_to(-88,-240); c.curve_to(-96,-380,-90,-470,-40,-478); c.line_to(40,-478); c.curve_to(90,-470,96,-380,88,-240); c.close_path(); lg(l,-90,90,[(0,coat),(1,dk(coat,.75))]); c.fill(); l.line([(0,-470),(0,-244)],dk(coat,.6),5)
    if old: [l.circ(10,-430+i*52,6,'#f0e0b8') for i in range(4)]
    l.line([(-74,-440),(-98,-350),(-86,-270)],dk(coat,.88),40); l.circ(-86,-250,21,SKIN)
    ex,ey=lerp(96,150,arm),lerp(-350,-390,arm); hx_,hy_=lerp(86,215,arm),lerp(-262,-440,arm); l.line([(72,-440),(ex,ey),(hx_,hy_)],dk(coat,.95),40); l.circ(hx_+6*arm,hy_-6,22,SKIN)
    if keyh: l.circ(hx_+10,hy_+24,13,'#e8c050'); l.circ(hx_+10,hy_+24,6,'#5a4a20'); l.rect(hx_+6,hy_+34,9,36,'#e8c050'); l.rect(hx_+13,hy_+56,12,8,'#e8c050')
    l.rect(-20,-505,40,40,dk(SKIN,.8)); l.poly([(-34,-478),(0,-452),(34,-478),(22,-496),(-22,-496)],'#2b3a46' if not old else '#f3ede0')
    l.ell(-56,-555,10,15,dk(SKIN,.9)); l.ell(56,-555,10,15,dk(SKIN,.9)); c.move_to(-55,-580); c.curve_to(-58,-510,-30,-486,0,-486); c.curve_to(30,-486,58,-510,55,-580); c.curve_to(52,-640,-52,-640,-55,-580); l.fill(SKIN)
    if old: 
        for q in(-1,1): c.move_to(q*58,-540); c.curve_to(q*74,-600,q*56,-630,q*30,-634); c.curve_to(q*48,-606,q*46,-580,q*52,-548); c.close_path(); l.fill('#f2f2ee')
        l.ell(0,-630,42,12,'#f2f2ee'); 
        for q in(-1,1): c.new_sub_path(); c.arc(q*23,-558,16,0,7); c.set_source_rgb(*hx('#4a4038')); c.set_line_width(4); c.stroke()
        l.line([(-7,-558),(7,-558)],'#4a4038',4); l.ell(0,-530,24,8,'#f2f2ee')
    else: c.move_to(-60,-566); c.curve_to(-72,-662,72,-662,60,-566); c.curve_to(48,-604,20,-612,-6,-606); c.curve_to(-34,-612,-52,-596,-60,-566); l.fill(hair)
    for q in(-1,1): l.circ(q*22,-558,6,'#1c1512'); l.line([(q*12,-580),(q*32,-582)],'#e8e8e2' if old else hair,5)
    l.line([(-14,-512),(0,-505),(14,-512)],'#8a4438',5); c.restore()
def sidecar_night(t,x,y,z,o,fogk,cabin=0.):
    l=lay(); view(l,x,y,z); forest(l,o); roadside(l,o); car(l,540,1140+3*math.sin(t*19),.98,o/70,fogk=fogk,cabin=cabin); rain(l,t,70,.35,.45); 
    for i in range(12): u=(t*3+i/12)%1; X=(255 if i%2 else 819)-60; l.circ(X-190*u,1138-70*u*(1-u)*3-i*2,6*(1-u)+2,'#cfe2ee',.55*(1-u))
    return l.rgb()
@lru_cache(None)
def yard():
    l=big(); forest(l,300,930,True); l.circ(180,360,70,'#fff6cf'); l.glow(180,360,420,'#fff0b0',.6)
    l.rect(600,520,560,430,'#efe0c2'); l.poly([(550,540),(700,360),(1200,360),(1200,540)],'#a8523f'); l.rect(690,640,150,170,'#ffffff'); l.rect(702,652,126,146,'#7fb6cf'); l.rect(761,652,8,146,'#ffffff'); l.rect(702,720,126,8,'#ffffff'); l.rect(920,650,130,300,'#3f7a5a',r=6); l.circ(1034,810,8,'#e8c050')
    l.grad(0,930,W,1000,'#8cc06a','#4f8a48'); l.poly([(0,1010),(W,1010),(W,1300),(0,1330)],'#d2bd96')
    for i in range(40): r=random.Random(i); l.ell(r.random()*W,1030+r.random()*250,10+12*r.random(),4,'#b39d76',.7)
    car(l,560,1180,.86,0,driver=False,lights=0,day=True)
    l.rect(400,752,330,100,'#ffffff',r=8); l.rect(408,760,314,84,'#f0c43a',r=6); l.text('ZU VERKAUFEN',565,815,38,'#22282e','Poppins',1,1,'c')
    return pyr(l)
def ext():
    t0=T0('ext'); q=sw('also')-t0-.25
    def f(t,d):
        if t<q:
            x,y,z=path(t,[(0,540,820,1.05),(.1,560,860,1.22,q)]); im=cam(yard(),x,y,z)
            def g(l): view(l,x,y,z); k=ease((t-.5)/.6); body(l,290,1290,.98,'#5c8f62','#f2f2ee',True,k,t<1.9); body(l,790,1290,1.04,JACK,HAIRC,False,ease((t-1.1)/.6),t>=1.9,-1)
            return put(im,g)
        u=t-q; x,y,z=path(u,[(0,560,840,1.0),(.1,470,860,1.32,d-q)]); return sidecar_night(t,x,y,z,1500*u,.0)
    return f
# ---------------------------------------------------------------- Gurtanzeige gross
@lru_cache(None)
def dispbg():
    l=big(); l.grad(0,0,W,H,'#0c1a2a','#0a1420'); l.glow(540,740,900,'#3f7fb5',.45)
    for i in range(1,40): l.line([(0,i*50),(W,i*50)],'#6fb0e0',1.5,.10)
    l.rect(70,250,940,120,'#5a1a1e',r=36); l.text('Bitte anschnallen',540,331,66,'#ffd7d2','Poppins',1,1,'c'); return pyr(l)
def seats():
    t0=T0('seats'); a=sw('springt')-t0; b=sw('rechten,')-t0-.1; r=ls(idx('seats')+1)-t0
    def f(t,d):
        x,y,z=path(t,[(0,540,760,.98),(b-.2,590,850,1.5,1.3),(r+.6,640,930,2.0,2.2)]); im=cam(dispbg(),x,y,z)
        if t<a: on={'rl':1}
        elif t<b: k=(t-a)/(b-a); on={'rl':1-ease(k*2.4),'rm':max(0,1-abs(k-.5)*2.6),'rr':0}
        else: on={'rr':1}
        s=12*math.exp(-(t-b)*7)*math.sin(t*85) if t>b else 0
        def g(l):
            view(l,x,y,z,740,s); l.c.translate(540,790); l.c.scale(.92,.92); seatmap(l,on,t)
            if t>b:
                u=(t-b)/.7
                if u<1: l.c.new_sub_path(); l.c.arc(108,200,60+190*out(u),0,7); l.c.set_source_rgba(1,.35,.3,1-u); l.c.set_line_width(12*(1-u)+1); l.c.stroke()
        return put(im,g)
    return f
# ---------------------------------------------------------------- Hinterer rechter Platz mit Seitenscheibe
GX,GY,GW,GH=190,330,760,560
def gpath(c): c.move_to(GX+20,GY+GH); c.line_to(GX,GY+90); c.curve_to(GX+10,GY,GX+90,GY-6,GX+140,GY-10); c.line_to(GX+GW-150,GY-10); c.curve_to(GX+GW-60,GY-6,GX+GW-20,GY+40,GX+GW-10,GY+120); c.line_to(GX+GW,GY+GH); c.close_path()
@lru_cache(None)
def rear():
    l=big(); c=l.c; lg(l,0,H,[(0,'#4a647d'),(.5,'#3a526a'),(1,'#1a2632')],True); c.rectangle(0,0,W,H); c.fill()
    l.rect(-20,60,1120,70,'#5a7690',r=30); l.rect(420,150,240,34,'#22313f',r=16); 
    c.save(); c.set_line_width(56); gpath(c); c.set_source_rgb(*hx('#1b2833')); c.set_line_join(1); c.stroke(); c.set_operator(C.OPERATOR_CLEAR); gpath(c); c.fill(); c.restore()
    l.rect(0,900,W,1020,'#33495e'); l.line([(0,906),(W,906)],'#6f90ab',7); l.rect(120,985,620,150,'#22323f',r=40); l.rect(140,1000,580,120,'#2b3f52',r=34)
    l.rect(170,1022,150,76,'#121b24',r=18); l.rect(520,1040,170,40,'#c9d3da',r=20)
    # Rueckbank rechts angeschnitten
    c.move_to(1080,430); c.curve_to(900,440,880,560,884,720); c.curve_to(884,980,850,1060,700,1180); c.line_to(560,1230); c.line_to(560,1920); c.line_to(1080,1920); c.close_path(); lg(l,560,1080,[(0,'#6b8ba5'),(1,'#456079')]); c.fill()
    c.move_to(884,720); c.curve_to(884,980,850,1060,700,1180); c.set_source_rgb(*hx('#8dabc2')); c.set_line_width(7); c.stroke(); l.rect(930,300,170,170,'#6b8ba5',r=46); l.line([(960,560),(960,1000)],'#3d566d',6); l.line([(700,1260),(1080,1230)],'#3d566d',6)
    l.line([(1040,300),(900,900)],'#17222c',26); return pyr(l,True)
def outside(l,t,v=900.):
    l.c.save(); l.c.rectangle(60,200,960,760); l.c.clip(); l.c.translate(0,-90); forest(l,-t*v); l.c.restore()
def breath(k,x=520,y=620,s=1.):   # beschlagene Stelle als Ebene
    l=lay(); r=random.Random(4)
    for i in range(16): a=i*2.4; R=(30+150*r.random())*k*s; l.glow(x+R*math.cos(a),y+R*.8*math.sin(a),(130+60*r.random())*(.35+.65*k)*s,'#e9f3f8',.42)
    return l.arr()
DROPS=[(random.Random(i).random()*GW+GX,random.Random(i+99).random(),random.Random(i+7).uniform(3,9)) for i in range(80)]
def glass(im,x,y,z,t,down,fogk,dot=0.,dx=0,dy=0):     # Scheibe mit Regentropfen, um down Pixel abgesenkt
    l=lay(); view(l,x,y,z,740,dx,dy); c=l.c; gpath(c); c.clip(); c.translate(0,down); gpath(c); l.fill('#a5cbe0',.16); l.poly([(300,300),(430,300),(280,900),(150,900)],'#ffffff',.10); l.poly([(480,300),(520,300),(370,900),(330,900)],'#ffffff',.08)
    for X,o,r in DROPS: Y=GY+((o*GH+t*(6+r*9))%GH); l.line([(X,Y-r*3.4),(X,Y)],'#d5e8f4',r*.6,.25); l.circ(X,Y,r,'#d9ebf5',.55); l.circ(X-r*.3,Y-r*.3,r*.35,'#ffffff',.9)
    if fogk>0:
        r=random.Random(4); c.push_group()
        for i in range(18): a=i*2.4; R=(20+150*r.random())*(.3+.7*fogk); l.glow(560+R*1.1*math.cos(a),600+R*.85*math.sin(a),(150+70*r.random())*(.4+.6*fogk),'#eef6fa',.5)
        if dot>0: c.set_operator(C.OPERATOR_DEST_OUT); l.ell(560,596,30,22,'#000000',.75*dot); c.set_operator(C.OPERATOR_OVER)
        c.pop_group_to_source(); c.paint_with_alpha(min(.86,fogk*1.15))
    c.move_to(GX-40,GY-10); c.line_to(GX+GW+40,GY-10); c.set_source_rgba(.85,.95,1,.8); c.set_line_width(7); c.stroke() if down>4 else c.new_path()
    over(im,l.arr())
def rearscene(t,x,y,z,down=0,fogk=0.,dot=0.,press=0.,dx=0,dy=0,v=900.,wet=0.):
    l=lay(); view(l,x,y,z,740,dx,dy); outside(l,t,v); l.c.save(); l.c.rectangle(60,200,960,760); l.c.clip(); rain(l,t,50,.4,.5,1800,200,960); l.c.restore(); im=l.rgb()
    glass(im,x,y,z,t,down,fogk,dot,dx,dy); over(im,cam(rear(),x,y,z,740,dx,dy))
    def g(l):
        view(l,x,y,z,740,dx,dy); o=8*press; l.rect(192,1034+o,106,50-o,'#4b647b',r=12); l.rect(192,1034+o,106,14,'#7c98b0',r=7); l.poly([(228,1068),(262,1068),(245,1080)],'#ffffff'); l.glow(245,1060,90,'#ffb060',.35+.5*press)
        if wet>0:
            r=random.Random(9)
            for i in range(46): u=(t*(1.2+r.random())+r.random())%1; X,Y=GX+100+r.random()*600,GY+40+r.random()*420; l.line([(X+430*u,Y+360*u),(X+430*u+26,Y+360*u+22)],'#dcecf6',4,.7*wet*(1-u))
    put(im,g); return sweep(im,t,1.7,.26)
def fog():
    t0=T0('fog'); r=ls(idx('fog')+1)-t0; a=sw('beschlägt')-t0-.15; per=1.55
    def f(t,d):
        x,y,z=path(t,[(0,540,760,1.03),(a,555,640,1.5,2.4),(r,560,610,1.95,3.0)]); u=(t-a)/per; k=0
        if u>0: n=int(u); w=u-n; k=min(1,.55+.18*n)*(ease(w/.35) if n==0 else lerp(.42,1,ease(w/.35)))*(1-.55*ease((w-.4)/.6))
        return rearscene(t,x,y,z,0,k,ease((t-r)/1.))
    return f
def window():
    t0=T0('window'); a=sw('fährt')-t0; 
    def f(t,d):
        x,y,z=path(t,[(0,330,1000,2.1),(a+.15,540,740,1.08,.9),(a+1.4,540,700,1.2,1.6)]); k=ease((t-a-.1)/1.9); return rearscene(t,x,y,z,k*610,.7*(1-k*.5),1,ease((t-a+.35)/.15),2*math.sin(t*27)*k,2*math.sin(t*33)*k,900+500*k,k)
    return f
# ---------------------------------------------------------------- Fahrer von vorne
@lru_cache(None)
def cabinback():
    l=big(); c=l.c; lg(l,0,H,[(0,'#3b5269'),(1,'#141e28')],True); c.rectangle(0,0,W,H); c.fill()
    l.rect(250,380,580,240,'#6f93ad',r=50); l.rect(262,392,556,216,'#1d3246',r=44)
    for X in(120,960): l.rect(X-130,340,260,330,'#1d3246',r=40)
    for X in(200,540,880): l.rect(X-85,600,170,150,'#4c6880',r=40)
    l.rect(-20,720,1120,600,'#3f596f',r=60); 
    for X in(370,710): l.line([(X,740),(X,1200)],'#2a3d4e',8)
    l.rect(660,560,300,900,'#253646',r=70); l.rect(700,430,220,180,'#253646',r=50)     # Beifahrersitz
    l.rect(110,620,470,1300,'#1c2935',r=90); l.rect(200,400,300,260,'#1c2935',r=70); return pyr(l)
def driverbust(l,x,y,s,t,look=0.,fear=0.,wind=0.):
    c=l.c; c.save(); c.translate(x,y); c.scale(s,s)
    c.move_to(-335,1200); c.line_to(-330,760); c.curve_to(-330,360,-250,290,-90,250); c.line_to(90,250); c.curve_to(250,290,330,360,330,760); c.line_to(335,1200); c.close_path(); lg(l,-330,330,[(0,dk(JACK,.7)),(.5,JACK),(1,dk(JACK,.8))]); c.fill()
    l.line([(-200,320),(330,1080)],'#1a242e',44); l.line([(0,300),(0,1200)],dk(JACK,.6),6)
    c.move_to(-104,262); c.curve_to(-90,150,90,150,104,262); c.curve_to(60,310,-60,310,-104,262); l.fill('#2b3a46'); l.rect(-62,150,124,90,'#33465a',r=20)
    for q in(-1,1): l.ell(q*137,6,22,38,dk(SKIN,.88))
    c.move_to(-134,-60); c.curve_to(-140,110,-84,196,0,200); c.curve_to(84,196,140,110,134,-60); c.curve_to(134,-190,-134,-190,-134,-60); lg(l,-134,134,[(0,dk(SKIN,.9)),(.5,SKIN),(1,dk(SKIN,.82))]); c.fill()
    c.move_to(-126,50); c.curve_to(-110,150,-60,198,0,200); c.curve_to(60,198,110,150,126,50); c.curve_to(90,96,60,78,0,78); c.curve_to(-60,78,-90,96,-126,50); l.fill('#6b4a38',.28)
    c.move_to(-146,-14); c.curve_to(-182,-236,182,-236,146,-14); c.curve_to(136,-84,110,-122,60,-112); c.curve_to(0,-100,-50,-128,-92,-104); c.curve_to(-128,-84,-134,-44,-146,-14); l.fill(HAIRC)
    for i in range(6): X=60+i*16; w=wind*(16+5*i)*math.sin(t*13+i); l.line([(X,-168+i*9),(X+20+w*.6,-190+i*8-abs(w)*.4),(X+38+w,-184+i*12)],HAIRC,12-i*.6)
    b=1 if (t%2.9)>.12 else .1; o=1+.3*fear
    for q in(-1,1):
        l.ell(q*54,-10,31,22*b*o,'#fbf6ec'); 
        if b==1: l.circ(q*54+look*16,-9,12.5,'#4a2f20'); l.circ(q*54+look*16,-9,6.5,'#0a0a0a'); l.circ(q*54+look*16+4,-14,3.6,'#ffffff')
        l.line([(q*24,-52-12*fear),(q*58,-60-10*fear),(q*92,-46+4*fear)],HAIRC,12)
        if fear>0: l.circ(q*100,-84+((t*30+q*20)%60),6,'#cfe8f5',.8*fear)
    l.line([(0,0),(-13,48),(12,54)],dk(SKIN,.68),7); c.save(); c.translate(0,112); l.ell(0,0,34-6*fear,5+15*fear,'#7a2f2c'); 
    if fear>.4: l.rect(-20,-14*fear-1,40,8,'#f6f1e6',r=3)
    c.restore(); c.restore()
def neck():
    t0=T0('neck'); a=sw('plötzlich') if 0 else [w[1] for w in T['words'] if w[0]=='plötzlich'][-1]-t0-.15; b=sw('warme')-t0-.1
    def f(t,d):
        if t<a: v=78+62*ease(t/a); return cock(t,CL[0]-172,CL[1]-30,2.6+.25*t,v,{'rr':1},5*math.sin(t*41),4*math.sin(t*53),speed=36.)
        u=t-a; x,y,z=path(u,[(0,470,690,1.02),(b-a,440,700,1.42,2.0)]); s=3*math.sin(t*37); im=cam(cabinback(),x,y,z,740,s)
        k=ease((t-b)/.5); im=sweep(im,t,.9,.4)
        def m1(l):
            view(l,x,y,z,740,s); 
            for i in range(9): w=(t*.75+i/9)%1; l.glow(lerp(860,560,w)+30*math.sin(i*2+t),lerp(560,800,w)+18*math.cos(i*3),60+130*w,'#f1f7fa',.62*k*math.sin(w*3.1))
        put(im,m1)
        def g(l):
            view(l,x,y,z,740,s); fe=ease((t-b)/.4); driverbust(l,345,690,1.12,t,1.*ease((t-b-.35)/.3),fe,k)
            l.c.new_sub_path()
            for i in range(5): w=(t*.9+i/5)%1; l.glow(lerp(640,470,w),lerp(830,905,w),40+70*w,'#ffffff',.38*k*math.sin(w*3.1))
        put(im,g); return light(im,lambda l:(l.glow(300,1500,700,'#ff4a3a',.28*(.5+.5*math.sin(t*9)))))
    return f
# ---------------------------------------------------------------- Navi
MX,MY=540,730; MWT,MHT=900,830
def navframe():
    l=big(); c=l.c; lg(l,0,H,[(0,'#3b5269'),(1,'#141e28')],True); c.rectangle(0,0,W,H); c.fill(); l.line([(0,220),(W,220)],'#6f90ab',5,.6)
    l.rect(52,268,976,924,'#0a1118',r=64); l.rect(62,276,956,906,'#1d2a36',r=58); c.set_operator(C.OPERATOR_CLEAR); c.new_path(); l.rect(90,315,900,830,'#000000',r=36); c.set_operator(C.OPERATOR_OVER)
    for i in range(3): l.rect(210+i*240,1500,180,110,'#101a24',r=26); l.rect(222+i*240,1510,156,80,'#33485c',r=20)
    return pyr(l,True)
NF=lru_cache(None)(navframe)
HOMEP=(250,1010); WOOD=(800,470); CAR0=(540,900)
RT=[CAR0,(540,820),(640,770),(700,690),(660,610),(740,540),WOOD]; RH=[CAR0,(540,960),(430,1000),(330,960),HOMEP]
@lru_cache(None)
def navmap():
    l=big(); l.rect(0,0,W,H,'#17324d'); r=random.Random(3)
    l.poly([(420,200),(1180,200),(1180,830),(840,800),(600,700),(500,520)],'#15453f'); l.poly([(520,200),(1180,200),(1180,720),(860,690),(660,600)],'#123a38')
    for i in range(95):
        x,y=520+r.random()*560,230+r.random()*520
        if (x-420)*.45>(y-420)*.9-90: l.poly([(x-15,y+16),(x+15,y+16),(x,y-24)],'#2b6b56' if i%2 else '#22594a'); 
    for i in range(26): x,y=90+r.random()*340,850+r.random()*300; l.rect(x,y,34+20*r.random(),28+16*r.random(),'#2c5377',r=5)
    for p,w in(([(60,1100),(250,1040),(430,1000),(540,960),(540,820),(400,640),(300,500),(260,200)],26),([(540,960),(760,1000),(1060,960)],22),([(330,960),(320,760),(100,700)],16),([(540,820),(640,770),(1060,840)],14)): l.line(p,'#0f2438',w+8); l.line(p,'#54789a',w)
    l.line([(640,770),(700,690),(660,610),(740,540),WOOD],'#35604f',9); l.ell(190,560,90,46,'#2d6fa5'); l.text('See',190,574,34,'#a9d4f5','Poppins',0,1,'c'); return pyr(l)
def along(ps,u):
    L_=[math.dist(a,b) for a,b in zip(ps,ps[1:])]; s=u*sum(L_)
    for (a,b),q in zip(zip(ps,ps[1:]),L_):
        if s<=q: return lerp(a[0],b[0],s/q),lerp(a[1],b[1],s/q)
        s-=q
    return ps[-1]
def track(l,ps,u,col,w=15,a=1.):
    if u<=0: return
    p=[along(ps,u*i/40) for i in range(41)]; l.line(p,'#0b1c2c',w+9,.8*a); l.line(p,col,w,a)
def pin(l,x,y,tx,col,k,size=32,up=True):
    if k<=0: return
    s=out(k); c=l.c; c.save(); c.translate(x,y); c.scale(s,s); c.move_to(0,0); c.curve_to(-14,-30,-38,-44,-38,-72); c.arc(0,-72,38,math.pi,0); c.curve_to(38,-44,14,-30,0,0); l.fill(col); l.poly([(-20,-70),(0,-92),(20,-70)],'#ffffff'); l.rect(-13,-72,26,20,'#ffffff')
    if tx: c.select_font_face('Poppins',0,1); c.set_font_size(size); w=c.text_extents(tx)[4]+36; l.rect(-w/2,12,w,size*1.7,'#0b1c2c',.92,r=14); l.text(tx,0,12+size*1.2,size,'#ffffff','Poppins',1,1,'c')
    c.restore()
def me(l,x,y,t): p=(t*1.2)%1; l.circ(x,y,20+40*p,'#ffffff',.3*(1-p)); l.circ(x,y,27,'#2f8fe0'); l.poly([(x,y-19),(x-14,y+14),(x,y+6),(x+14,y+14)],'#ffffff')
def navim(t,mapv,fn,ui,x=540,y=740,z=1.,dx=0,dy=0,dark=0.):  # mapv: Kamera in der Karte
    mx,my,mz=mapv; P=navmap(); im=cam(P,mx,my,mz,MY); put(im,lambda l:(view(l,mx,my,mz,MY),fn(l)))
    if dark>0: im=cv2.convertScaleAbs(im,alpha=1-dark)
    put(im,ui); 
    F=NF()[0][1]; over(im,F); im=light(im,lambda l:l.poly([(90,315),(420,315),(90,900)],'#ffffff',.05))
    return zoom(im,z,x/W,y/H,dx,dy)
def bar(l,tx,k,col='#1f6fb5',y=345,size=54,h=120):
    if k<=0: return
    l.rect(120,y-40*(1-out(k)),840,h,col,min(1,k*2),r=30); l.c.select_font_face('Poppins',0,1); l.c.set_font_size(size); s=size*min(1,780/l.c.text_extents(tx)[4]); l.text(tx,540,y+h/2+s*.36-40*(1-out(k)),s,'#ffffff','Poppins',1,min(1,k*2),'c')
def navi():
    t0=T0('navi'); a=sw('schaltet')-t0; q=ls(idx('navi')+1)-t0; r=sw('Wir')-t0
    def f(t,d):
        if t<a: return navim(t,(540,740,1.),lambda l:None,lambda l:None,z=1+.05*t,dark=1.)
        fl=1 if t>a+.35 else (0 if int((t-a)*18)%2 else .7); k=(t-q)/.3
        def ui(l):
            bar(l,'Route wird geändert' if t<r else 'Ziel: Zuhause',(t-q)/.25,'#1f6fb5' if t<r else '#c8372e')
            if q<t<r+.1: [l.circ(480+i*60,1090,14,'#ffffff',.35+.65*max(0,math.sin(t*8-i))) for i in range(3)]
        def m(l): track(l,RH,1-ease((t-q)/.9),'#4fa3ff'); me(l,*CAR0,t)
        x=path(t,[(0,540,860,1.5),(q,540,840,1.25,2.)]); gl=6*math.exp(-(t-a)*3)*math.sin(t*70)
        return navim(t,x,m,ui,z=1.03+.12*ease((t-q)/2.5),dx=gl,dark=1-fl)
    return f
def route():
    t0=T0('route'); a=sw('nicht') if 0 else [w[1] for w in T['words'] if w[0]=='nicht' and w[1]>t0][0]-t0; b=[w[1] for w in T['words'] if w[0]=='sondern'][0]-t0-.2
    def f(t,d):
        x=path(t,[(0,540,840,1.2),(.1,440,900,1.35,1.),(b,690,640,1.5,1.4),(b+1.2,770,540,2.0,1.4)]); u=ease((t-b)/1.5)
        def m(l):
            track(l,RT,u,'#ff4a3a'); me(l,*CAR0,t); pin(l,*HOMEP,'Meine Wohnung','#3fae6a',(t-.5)/.25,30)
            if t>a and t<b+.4: l.line([(HOMEP[0]-60,HOMEP[1]-110),(HOMEP[0]+60,HOMEP[1]+10)],WARN,14); l.line([(HOMEP[0]+60,HOMEP[1]-110),(HOMEP[0]-60,HOMEP[1]+10)],WARN,14)
            if u>.95: l.glow(*WOOD,200,'#ff4a3a',.5+.3*math.sin(t*6))
            pin(l,*WOOD,'Zuhause','#c8372e',(t-b-1.35)/.25,28)
        return navim(t,x,m,lambda l:None,z=1.15)
    return f
def finger(l,x,y,k):
    c=l.c; c.save(); c.translate(x,y); c.rotate(-.5); s=1.15-.12*k; c.scale(s,s); l.poly([(-60,250),(120,250),(210,900),(-60,900)],JACK); l.rect(-74,230,210,60,dk(JACK,.75),r=20); l.rect(-50,110,176,170,SKIN,r=50)
    for i in range(3): l.rect(16+i*36,96,40,110,dk(SKIN,.92-.04*i),r=19)
    l.rect(-40,-10,56,220,SKIN,r=28); l.rect(-30,-2,36,40,'#f6d9c4',r=16); c.restore()
def voice():
    t0=T0('voice'); a=sw('Abbrechen,')-t0-.35; hits=[a,a+.55,a+1.1,a+1.55]; q=ls(idx('voice')+1)-t0
    def f(t,d):
        h=max([0]+[1-abs(t-x-.02)/.14 for x in hits]); bad=ease((t-q+.1)/.3)
        def ui(l):
            if t<q:
                l.rect(120,345,840,120,'#c8372e',r=30); l.text('Ziel: Zuhause',540,424,58,'#ffffff','Poppins',1,1,'c'); sh=10*math.sin(t*70)*h; l.rect(220+sh,840+8*h,640,170,dk('#3d5a76',1-.35*h),r=44); l.text('Abbrechen',540+sh,946+8*h,76,'#ffffff','Poppins',1,1,'c')
                n=sum(t>x+.12 for x in hits)
                if n: l.rect(320,735,440,78,'#0b1c2c',.92,r=20); l.text('Nicht möglich',540,790,48,'#ff8a7d','Poppins',1,1,'c')
            else:
                l.rect(90,315,900,830,'#3a0d10',.82*bad); p=.5+.5*math.sin(t*5); l.glow(540,620,430,'#ff4a3a',.55*bad*(.6+.4*p)); c=l.c; c.save(); c.translate(540,640); s=.7+.3*out(bad)+.12*(t-q); c.scale(s,s)
                l.poly([(-190,-20),(0,-180),(190,-20)],'#ffffff'); l.rect(-140,-30,280,190,'#ffffff'); l.rect(-36,50,72,110,'#7a1a1c'); l.rect(-110,10,56,56,'#ffcf6a'); l.rect(54,10,56,56,'#ffcf6a'); c.restore()
                l.text('Sie werden erwartet',540,985,72,'#ffffff','Poppins',1,bad,'c')
        im=navim(t,(700,620,1.35),lambda l:(track(l,RT,1,'#ff4a3a'),me(l,*CAR0,t)),ui,z=1.02+.1*ease((t-q)/1.6))
        if t<q-.1: v=ease((t-.1)/.35)*(1-ease((t-q+.5)/.35)); put(im,lambda l:finger(l,lerp(1150,640,v),lerp(1700,925-28*h,v),h))
        return im
    return f
# ---------------------------------------------------------------- Draussen
def runner(l,x,y,s,t,look=False):    # laeuft nach rechts
    c=l.c; c.save(); c.translate(x,y); c.scale(s,s); a=math.sin(t*13); l.ell(0,2,90,12,'#000000',.35); up=-abs(math.cos(t*13))*14
    for q in(-1,1): u=a*q; k=(70*u,-120+(-30 if u>0 else 0)); f=(k[0]-(20 if u>0 else 90),-24-(60 if u<0 else 0)); l.line([(0,-240+up),k,f],'#33455c' if q>0 else '#263648',46); l.line([f,(f[0]+34,f[1]+6)],'#1c1714',28)
    l.line([(6,-430+up),(-50*a-20,-340+up),(-50*a+40,-290+up)],dk(JACK,.65),38); c.save(); c.translate(0,up); c.rotate(.12); c.move_to(-62,-230); c.curve_to(-76,-400,-60,-470,-10,-474); c.curve_to(56,-470,70,-380,58,-230); c.close_path(); lg(l,-70,70,[(0,dk(JACK,.75)),(1,JACK)]); c.fill(); c.restore()
    l.line([(34,-430+up),(34+50*a,-340+up),(94+50*a,-320+up)],JACK,38); l.circ(100+50*a,-320+up,18,SKIN); l.rect(20,-505+up,40,44,'#2b3a46'); c.save(); c.translate(46,-548+up); c.scale(-1 if look else 1,1)
    l.circ(0,0,50,SKIN); l.ell(48,8,12,10,SKIN); c.move_to(-54,20); c.curve_to(-72,-70,30,-86,52,-24); c.curve_to(20,-34,-10,-26,-16,6); c.close_path(); l.fill(HAIRC); l.ell(26,-6,9,11,'#ffffff'); l.circ(29,-5,5.5,'#0a0a0a'); l.ell(32,26,8,8,'#7a2f2c'); c.restore(); c.restore()
def stop():
    t0=T0('stop'); a=sw('springe')-t0-.1
    def f(t,d):
        u=min(1,t/.95); o=1500*(u-u*u/2)*.95; cx=lerp(330,430,out(t/1.)); x,y,z=path(t,[(0,540,840,1.12),(a,600,860,1.22,1.),(a+1.0,880,860,1.45,1.8)]); br=1.
        l=lay(); view(l,x,y,z,740,8*math.exp(-t*2)*math.sin(t*60)); forest(l,o); roadside(l,o); fd=ease((t-a+.35)/.3); car(l,cx,1140,.98,o/70,driver=t<a-.05,brake=br,fdoor=fd,dome=True,fogk=0,cabin=.55*fd)
        if t<1.1:
            for i in range(10): w=(t*2+i/10)%1; l.glow(cx-300-160*w,1130-40*w,30+70*w,'#dfe8ee',.3*(1-w)*(1.1-t))
        if t>a-.05: k=t-a+.05; runner(l,cx+100+210*k,1185,.8,t,k>1.35)
        rain(l,t,90,.4,.2); return l.rgb()
    return f
def door_():
    t0=T0('door'); a=sw('geht')-t0-.1
    def f(t,d):
        k=.95*ease((t-a)/2.1); x,y,z=path(t,[(0,470,860,1.25),(.2,330,880,1.95,d)]); l=lay(); view(l,x,y,z); forest(l,712); roadside(l,712); car(l,430,1140,.98,10,driver=False,brake=.6+.4*(int(t*2.4)%2),rdoor=max(k,.001),dome=True,cabin=.6)
        if k>0: beam(l,[(150,1070),(340,1070),(330+60*k,1330),(20,1330)],1070,1320,.45*k); l.glow(250,960,330,'#ffca80',.4*k)
        rain(l,t,90,.4,.12); im=l.rgb(); return light(im,lambda l:l.glow(0,900,700,'#ff2a1a',.18))
    return f
# Schritte in den Pfuetzen: Blick zurueck auf das stehende Auto
@lru_cache(None)
def lonely():
    l=big(); forest(l,150,640); c=l.c; l.grad(0,630,W,1300,'#3b4d5d','#131d27'); l.poly([(0,630),(0,1500),(250,640)],'#1c3630'); l.poly([(W,630),(W,1500),(830,640)],'#1c3630')
    car(l,540,760,.62,10,driver=False,brake=.9,rdoor=.95,dome=True,cabin=.6)
    beam(l,[(370,735),(480,735),(640,1100),(300,1100)],735,1080,.4); l.glow(400,720,330,'#ffca80',.4); return pyr(l)
PUD=[(420,800,70),(520,850,86),(430,910,108),(570,975,134),(440,1050,166),(600,1140,205),(500,1260,260)]
def steps():
    t0=T0('steps'); r=ls(idx('steps')+1)-t0; n=len(PUD); hit=[.35+i*(r-.45)/(n-2) for i in range(n-1)]+[r+1.75]
    def f(t,d):
        x,y,z=path(t,[(0,540,760,1.05),(.3,520,860,1.25,r),(r+.1,520,800,1.1,1.0)]); s=sum(12*math.exp(-(t-h)*9)*math.sin((t-h)*70)*(i+1)/n for i,h in enumerate(hit) if t>h); im=cam(lonely(),x,y,z,740,0,s)
        def g(l):
            view(l,x,y,z,740,0,s); c=l.c
            for i,(X,Y,R) in enumerate(PUD):
                l.ell(X,Y,R,R*.2,'#5a7d96',.8); l.ell(X-R*.55,Y+R*.07,R*.62,R*.15,'#5a7d96',.8); l.ell(X+R*.5,Y-R*.08,R*.66,R*.13,'#5a7d96',.8); l.ell(X+R*.15,Y-R*.06,R*.7,R*.08,'#9dbdd0',.5); l.ell(X-R*.35,Y+R*.03,R*.28,R*.045,'#ffd79a',.7); u=(t-hit[i])
                if u>0:
                    for q in range(3):
                        w=(u-q*.13)/.9
                        if 0<w<1: c.save(); c.translate(X,Y); c.scale(1,.26); c.new_sub_path(); c.arc(0,0,R*(.15+.95*w),0,7); c.restore(); c.set_source_rgba(1,1,1,.9*(1-w)); c.set_line_width(max(2,R*.05)); c.stroke()
                    if u<.6:
                        rr=random.Random(i)
                        for q in range(22): a=-math.pi*rr.uniform(.12,.88); v=R*rr.uniform(2.2,5.2); px,py=X+math.cos(a)*v*u*.8,Y+math.sin(a)*v*u*1.25+R*9*u*u; l.ell(px,py,R*.055,R*.075,'#e6f3fa',1-u/.6)
            rain(l,t,90,.4,.05)
        put(im,g); k=ease((t-r)/1.); im=cv2.convertScaleAbs(im,alpha=1-.12*k); return cv2.convertScaleAbs(im,alpha=max(0,1-ease((t-d+.3)/.25)))
    return f
SC=dict(dash=dash,mirror=mirror,ext=ext,seats=seats,fog=fog,window=window,neck=neck,navi=navi,route=route,voice=voice,stop=stop,door=door_,steps=steps)
