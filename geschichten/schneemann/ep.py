from more import *
from functools import lru_cache
ENDC=('Hast du es gesehen?','Schau nochmal in den Wald')
SS=3
def lerp(a,b,k): return a+(b-a)*k
def path(t,keys):       # keys: (Zeit, x, y, Zoom, Dauer)
    x,y,z=keys[0][1:4]
    for q,a,b,c,du in keys[1:]: k=ease((t-q)/du); x,y,z=lerp(x,a,k),lerp(y,b,k),z*(c/z)**k
    return x,y,z
def pyr(l):
    im=l.rgb() if hasattr(l,'rgb') else l
    return [(1,cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA)),(1.7,cv2.resize(im,(int(W*1.7),int(H*1.7)),interpolation=cv2.INTER_AREA)),(SS,im)]
def cam(P,cx,cy,z,ty=740,dx=0,dy=0):
    s,im=next((q for q in P if q[0]>=z*.95),P[-1]); k=z/s
    return cv2.warpAffine(im,np.float32([[k,0,540-k*cx*s+dx],[0,k,ty-k*cy*s+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def view(l,x,y,z,ty=740,dx=0,dy=0): c=l.c; c.translate(540+dx,ty+dy); c.scale(z,z); c.translate(-x,-y)
def sl(n): return [w[1] for w in T['words'] if w[0].startswith(n)][-1]
def idx(n): return [l[0] for l in LN].index(n)
def gm(r,g,b,sat=.35):      # Farbstimmung: Matrix fuer RGB
    lu=np.array([.3,.59,.11]); M=sat*np.eye(3)+(1-sat)*np.stack([lu]*3); return (np.diag([r,g,b])@M).astype(np.float32)
NIGHT=gm(.20,.29,.46,.45); DUSK=gm(.40,.47,.68,.6); FILM=gm(.40,.62,.56,.12)
def grade(im,M): return cv2.transform(im,M)
def gradeA(a,M):
    F=np.eye(4,dtype=np.float32); F[:3,:3]=M[::-1,::-1]; return cv2.transform(a,F)
# --- Landschaft, Blick vom Haus zum Wald. Horizont y=700
def HT(y): return 1.33*(y-700)
def fir(l,x,y,h,c,snow,a=1,seed=0):
    r=random.Random(seed); l.rect(x-h*.025,y-h*.12,h*.05,h*.14,'#2a211c',a)
    for i in range(5):
        w=h*(.30-.05*i); y0=y-h*(.08+.17*i); y1=y0-h*.30; j=r.uniform(-.01,.01)*h
        l.poly([(x-w,y0+j),(x-w*.5,y0-h*.02),(x-w*.2,y0+h*.012),(x+w*.25,y0-h*.012),(x+w*.6,y0+h*.01),(x+w,y0-j),(x,y1)],c,a)
        l.poly([(x,y1),(x-w*.62,y0-h*.10),(x-w*.30,y0-h*.115),(x-w*.12,y0-h*.075),(x+w*.10,y0-h*.13),(x+w*.36,y0-h*.115)],snow,a*.9)
def beast(l,x,base,h,t=0,a=1,eyes=1,walk=0,col='#0b1116',arms=0):
    c=l.c; c.save(); c.translate(x,base); k=h/400; c.scale(k*.84,k); sw_=math.sin(t*3.2)*walk; c.rotate(sw_*.03)
    r=random.Random(5)
    for s in(-1,1): # Beine
        o=sw_*16*s; l.poly([(s*18,-190),(s*72,-190),(s*60,-20-max(0,o)),(s*78,0-max(0,o)),(s*16,0-max(0,o)),(s*24,-60)],col,a)
    pts=[]          # zottiger Rumpf
    base_=[(-62,-140),(-96,-210),(-118,-290),(-96,-338),(-52,-356),(-34,-392),(0,-402),(34,-392),(52,-356),(96,-338),(118,-290),(96,-210),(62,-140),(0,-120)]
    for i,p in enumerate(base_):
        q=base_[(i+1)%len(base_)]
        for j in range(4):
            u=j/4; X=lerp(p[0],q[0],u); Y=lerp(p[1],q[1],u); n=math.hypot(X,Y+250) or 1; e=(9 if j%2 else 0)*r.uniform(.6,1.4); pts.append((X+X/n*e,Y+(Y+250)/n*e))
    l.poly(pts,col,a)
    for s in(-1,1): # lange Arme
        u=arms; ex,ey=s*(136+22*u),lerp(-190,-300,u); hx_,hy=s*(112+34*u)+sw_*10*s,lerp(-58,-400,u)
        l.line([(s*100,-300),(ex,ey),(hx_,hy)],col,34,a)
        for f in(-1,0,1): l.line([(hx_,hy),(hx_+f*13,hy+(34 if u<.5 else -34))],col,8,a)
    for s in(-1,1):
        for p,w in(([(s*22,-385),(s*52,-440),(s*50,-500)],9),([(s*46,-428),(s*92,-462),(s*104,-515)],7),([(s*50,-470),(s*24,-505)],5),([(s*84,-456),(s*126,-470)],5),([(s*88,-335),(s*128,-392)],8),([(s*70,-345),(s*88,-404)],6)): l.line(p,col,w,a)
    if eyes:
        for s in(-1,1): l.glow(s*15,-362,26,'#f4ffd0',.55*eyes); l.ell(s*15,-362,6.5,5,'#fbffe6',eyes)
    c.restore()
SKY=[('#a9c4dc','#f3dfd6'),('#b9c6d2','#e6ebef'),('#8fb4d8','#ffe3c0')]
LURK=[(705,756,110,.38),(800,772,160,.42),(780,792,215,.66)]     # im Wald versteckt: jeden Tag naeher
@lru_cache(None)
def yard(day=0,prints=False,lurk=True,light=False):
    l=L(W*SS,H*SS); c=l.c; c.scale(SS,SS); l.grad(0,0,W,840,*SKY[day]); 
    if day==2: l.glow(200,430,620,'#fff3cf',.7)
    for q in range(7): l.ell(120+q*170+(q%3)*40,250+(q*97)%190,170,26,'#ffffff',.16)
    r=random.Random(7)
    for i in range(24): fir(l,-20+i*48+r.uniform(-14,14),742,r.uniform(230,330),'#93aabb','#dfe9f0',1,i)
    l.grad(0,560,W,200,'#dfe9f0','#dfe9f0',0,.45)
    for i in range(15): fir(l,-10+i*80+r.uniform(-20,20),768,r.uniform(330,470),'#55717f','#e6eff5',1,40+i)
    l.grad(0,600,W,180,'#cfdde8','#cfdde8',0,.35)
    if lurk: bx,by,bh,al=LURK[day]; beast(l,bx,by,bh,0,1,.6,col=('#56707e','#455d6a','#2c414c')[day]); fir(l,bx-bh*.42,by+6,bh*1.25,'#3c5866','#e6eff5',1,77)
    for i,x in enumerate((-10,95,215,330,610,1000,1085)): fir(l,x,800+(i*13)%22,r.uniform(520,690),'#274350','#eef5fa',1,80+i)
    # Schnee
    c.move_to(0,792); c.curve_to(260,772,420,806,640,790); c.curve_to(820,776,960,800,W,784); c.line_to(W,H); c.line_to(0,H); c.close_path()
    g=C.LinearGradient(0,780,0,1500); g.add_color_stop_rgb(0,*hx('#d6e3ef')); g.add_color_stop_rgb(.35,*hx('#eef4fa')); g.add_color_stop_rgb(1,*hx('#c6d6e6')); c.set_source(g); c.fill()
    for (x,y,w,h,a) in((210,905,330,20,.5),(800,960,420,26,.45),(330,1090,520,36,.45),(860,1230,520,44,.4),(240,1420,620,60,.4),(800,1640,700,70,.4)):
        l.ell(x,y+h*.6,w,h,'#a9c0d6',a*.5); l.ell(x,y,w,h,'#f8fbfe',a)
    for i in range(420):
        y=800+1100*r.random()**1.5; l.circ(r.random()*W,y,1+1.6*(y-780)/1000,'#ffffff',.9)
    # Zaun
    l.rect(0,776,W,9,'#7b5d44'); l.rect(0,812,W,9,'#7b5d44'); l.rect(0,772,W,5,'#ffffff')
    for i in range(37):
        x=i*30-4; l.poly([(x,846),(x,756),(x+9,744),(x+18,756),(x+18,846)],'#9a7657' if i%3 else '#8b6a4e'); l.rect(x+13,756,5,90,'#5f4633',.45); l.ell(x+9,748,11,6,'#ffffff')
    l.ell(540,850,640,10,'#f4f8fc',.95)
    # kahler Baum links, Vogelhaus und Laterne rechts
    T_='#3c2f29'; l.ell(70,992,120,14,'#9db4cb',.6)
    l.poly([(48,990),(98,990),(86,640),(64,640)],T_)
    for (p,w) in(([(75,720),(150,590),(175,470)],15),([(75,660),(30,520),(40,400)],15),([(80,680),(110,500),(90,340)],17),([(150,590),(235,520),(262,430)],9),([(110,520),(170,400),(160,320)],8),([(40,500),(-10,420)],8),([(235,520),(300,505)],6)):
        l.line(p,T_,w); l.line([(x-2,y-w*.4) for x,y in p],'#ffffff',max(3,w*.35),.9)
    l.rect(938,800,14,170,'#6a4e39'); l.ell(945,972,46,9,'#9db4cb',.6); l.rect(900,722,90,82,'#a9493d'); l.circ(945,765,17,'#2a1713'); l.poly([(880,728),(945,664),(1010,728)],'#5a4334'); l.poly([(876,724),(945,652),(1014,724),(1000,728),(945,676),(890,728)],'#ffffff')
    l.rect(849,905,10,170,'#2b3238'); l.ell(854,1076,38,9,'#9db4cb',.7); l.rect(832,846,44,62,'#2b3238',r=6); l.rect(838,853,32,48,'#fff2b8' if light else '#8a96a0'); l.poly([(822,848),(854,818),(886,848)],'#2b3238'); l.poly([(822,845),(854,812),(886,845),(854,826)],'#ffffff')
    if prints:
        for x,y,s,sd in PR: foot(l,x,y,s,sd)
    return pyr(l)
def foot(l,x,y,s,sd,c='#6f8db0',a=.95,wet=False):       # Zehen zeigen zum Haus (nach unten)
    k=l.c; k.save(); k.translate(x,y); k.scale(s,s*.62); k.rotate(-.12*sd)
    if not wet: l.ell(0,-14,41,80,'#ffffff',.9)
    l.ell(0,8,31,34,c,a); l.ell(0,-44,22,40,c,a)
    for q in(-1,0,1): l.ell(q*21,34,11,17,c,a); l.poly([(q*22-5,48),(q*22+5,48),(q*25,72+(0 if q else 9))],c,a)
    if not wet: l.ell(0,2,21,24,'#48658a',.75); l.ell(0,-46,13,27,'#48658a',.75)
    else: l.ell(-8,-18,8,16,'#ffffff',.18)
    k.restore()
PR=[]
_y=868
_i=0
while _y<1800:
    _s=(_y-700)/420; _sd=1 if _i%2 else -1; _cx=lerp(700,625,min(1,(_y-868)/500)); PR.append((_cx+_sd*46*_s,_y,_s,_sd)); _y+=max(34,96*_s); _i+=1
# --- Schneemann, 400 Einheiten hoch
def shovel(l,x,y,rot):
    c=l.c; c.save(); c.translate(x,y); c.rotate(rot); l.rect(-6,-60,12,250,'#b98a55',r=5); l.rect(-1,-60,5,250,'#8d6538',.6); l.rect(-26,184,52,13,'#2c3339',r=6)
    c.move_to(-50,-160); c.line_to(50,-160); c.curve_to(56,-110,46,-66,14,-52); c.line_to(-14,-52); c.curve_to(-46,-66,-56,-110,-50,-160); c.close_path(); l.fill('#2f6fb5'); l.rect(-50,-166,100,11,'#c9d3da',r=3)
    for q in(-24,0,24): l.line([(q,-148),(q*.7,-74)],'#1f4f86',5,.7)
    c.restore()
def ball(l,x,y,rx,ry):
    c=l.c; c.save(); c.translate(x,y); c.scale(rx,ry); g=C.RadialGradient(-.35,-.42,.05,0,0,1.02)
    for q,k in((0,'#ffffff'),(.55,'#eef4fa'),(.82,'#c9d8e8'),(1,'#93abc6')): g.add_color_stop_rgb(q,*hx(k))
    c.set_source(g); c.arc(0,0,1,0,7); c.fill(); c.restore()
def hat(l,x,y,rot=0,s=1):
    c=l.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); l.ell(0,0,70,13,'#171a20'); l.poly([(-43,0),(-47,-74),(47,-74),(43,0)],'#20242b'); l.rect(-46,-24,92,18,'#b23335'); l.ell(0,-74,47,10,'#2d323b'); l.poly([(-38,-2),(-42,-70),(-28,-72),(-26,-2)],'#ffffff',.09); l.ell(0,-79,42,8,'#ffffff',.95); c.restore()
def snowman(l,x,base,h,t=0,front=False,melt=0.,shov=None,shadow=True,fierce=-.5):
    c=l.c; c.save(); c.translate(x,base); k=h/400; c.scale(k,k); m=melt; q=1-m; wob=math.sin(t*1.7)*2
    if shadow: l.ell(14,-2,150+60*m,24,'#7f9abb',.55)
    if m>0: l.ell(0,0,120+95*m,14+14*m,'#b9d3e8',.9*min(1,m*3)); l.ell(-20,-3,90+60*m,8+8*m,'#e9f4fc',.8*min(1,m*3))
    R=shov or 0; sx,sy,sr=lerp(0,28,R),lerp(-170,-330,R),lerp(.62,.18,R)
    if front: sx,sy=66,-150
    if m>.55: u=ease((m-.55)/.35); sx,sy,sr=lerp(sx,-10,u),lerp(sy,-6,u),lerp(sr,-1.62,u)
    else: sy*=1-m*.5
    if shov is not None and not front: shovel(l,sx,sy,sr)
    ag=(lambda s:(sx-math.sin(sr)*s,sy+math.cos(sr)*s))
    if q>.12:
        w=1+.25*m
        if not front and shov is not None and m<=.5:
            for s in(-1,1): gx,gy=ag(-30 if s>0 else 60); l.line([(s*60,-228*q),(s*lerp(122,118,R),lerp(-196,-262,R)*q),(gx,gy)],'#4a3527',11)
        ball(l,0,-84*q,112*w*min(1,q*1.5),90*q+4); ball(l,0,-205*q,80*w*min(1,q*1.4),70*q+3)
        for s in(-1,1):
            if shov is None or m>.5: e=[(s*70,-215*q),(s*120,-235*q+30*m),(s*158,-262*q+60*m)]
            else: continue
            if front and shov is not None: continue
            l.line(e,'#4a3527',10)
            if shov is None: l.line([(s*128,-240*q+30*m),(s*140,-272*q+50*m)],'#4a3527',6); l.line([(s*140,-250*q+50*m),(s*166,-242*q+60*m)],'#4a3527',5)
        ball(l,0,-300*q,56*w*min(1,q*1.3),53*q+3)
        # Schal
        y=-258*q; l.ell(0,y,62*w,17,'#8f2328'); l.ell(0,y-4,61*w,13,'#c93a3c')
        for i in range(5): X=-44+i*22; l.line([(X,y-12),(X+3,y+8)],'#f1d9b8',4,.8)
        n=math.sin(t*2.3)*7; a_,b_=(-24,-1) if not front else (34,1)
        c.move_to(a_-13,y+2); c.curve_to(a_-18+n*.3,y+40,a_-10+n,y+70,a_-20+n*1.6,y+112*q); c.line_to(a_+14+n*1.6,y+116*q); c.curve_to(a_+20+n,y+70,a_+12+n*.3,y+40,a_+13,y+2); c.close_path(); l.fill('#c93a3c'); 
        for i in(1,2,3): u=i/3.6; l.line([(a_-15+n*u*1.5,y+112*q*u),(a_+15+n*u*1.5,y+113*q*u)],'#f1d9b8',5,.8)
        if front:
            for s in(-1,1):
                l.circ(s*20,-308,8.5,'#15181d'); l.circ(s*20+3,-311,2.6,'#ffffff')
                l.line([(s*8,-321+5*fierce),(s*34,-328-3*fierce)],'#2a211c',5.5)
            l.poly([(-5,-300),(6,-290),(44+wob*.3,-283),(-3,-284)],'#ee8433'); l.line([(12,-293),(16,-287)],'#b85a1c',2); l.line([(24,-289),(27,-285)],'#b85a1c',2)
            for i in range(5): X=-20+i*10; l.circ(X,-268-abs(i-2)*3,3.6,'#15181d')
            for yy in(-228,-200,-172): l.circ(0,yy,7,'#20242b'); l.circ(-2,yy-2,2,'#ffffff',.6)
    if front and shov is not None and m<.5:
        shovel(l,sx,sy,sr)
        for s in(-1,1): gx,gy=ag(-10 if s>0 else 75); l.line([(s*66,-222),(s*108,-176),(gx,gy)],'#4a3527',10); [l.line([(gx,gy),(gx+f*9-s*6,gy-9)],'#4a3527',5) for f in(-1,0,1)]
    u=ease((m-.35)/.6); hat(l,lerp(0,66,u),lerp(-340*q if m<.9 else -34,-10,u) if m<.35 else lerp(-340*.65,-14,u),lerp(0,.32,u)+.01*wob)
    c.restore()
# --- fallender Schnee, davor und dahinter
FL=[(random.Random(i).random()*1180,random.Random(i+500).random()*1960,random.Random(i+900).choice([2,2,3,3,4,6,9])) for i in range(150)]
def snow(im,t,n=150,col=(246,250,255),wind=30,speed=1.):
    for i,(x,y,r) in enumerate(FL[:n]):
        X=(x+wind*r*.5*t+math.sin(t*.9+i)*18)%1180-50; Y=(y+(55+r*38)*speed*t)%1960-20
        cv2.circle(im,(int(X*8),int(Y*8)),int(r*8),col,-1,cv2.LINE_AA,3)
    return im
def put(im,fn,M=None,al=1.):
    l=lay(); fn(l); a=l.arr(); over(im,gradeA(a,M) if M is not None else a,0,0,al); return im
POS=[(540,846),(500,1010),(430,1300)]
def frame_():          # Terrassentuer von innen
    l=lay(); F='#3b2a22'
    for x in(0,1006): l.rect(x,0,74,H,F); l.rect(x+(62 if x==0 else 0),0,12,H,'#5a4234')
    l.rect(0,0,W,96,F); l.rect(74,88,932,10,'#5a4234'); l.rect(0,1700,W,220,F); l.rect(74,1692,932,12,'#6b5040')
    l.poly([(130,98),(330,98),(74,760),(74,420)],'#ffffff',.07); l.poly([(420,98),(480,98),(74,1120),(74,980)],'#ffffff',.05)
    l.rect(1022,860,40,150,'#b9a06a',r=16); l.rect(950,900,96,26,'#d8c48e',r=12); return l.arr()
def zoomA(a,z,dx=0,dy=0): return a if abs(z-1)<.002 and not dx and not dy else cv2.warpAffine(a,np.float32([[z,0,540*(1-z)+dx],[0,z,740*(1-z)+dy]]),(W,H),flags=cv2.INTER_LINEAR)
def one():
    P=yard(0); a=sw('Schneemann,')-.3; q=ls(1); r=ls(2); x0,y0=POS[0]
    def f(t,d):
        x,y,z=path(t,[(0,540,800,1.12),(.2,x0,y0-95,3.1,2.4),(q-.1,x0,y0-70,1.75,1.8),(r-.1,x0,y0-20,3.0,2.6)])
        im=cam(P,x,y,z,780); put(im,lambda l:(view(l,x,y,z,780),snowman(l,x0,y0,HT(y0),t))); return snow(im,t,90)
    return f
def daynight(PA,PB,A,B_,cut,fa,fb):       # Zeitraffer: Tag -> Nacht -> Morgen, waehrenddessen neuer Platz
    def f(t,d):
        if t<cut:
            k=ease(t/(cut*.75)); x,y,z=A(t); im=cam(PA,x,y,z,780); put(im,lambda l:(view(l,x,y,z,780),fa(l,t))); return snow(cv2.addWeighted(im,1-k,grade(im,NIGHT),k,0),t*(1+2*k),110)
        x,y,z=B_(t-cut); k=ease((t-cut)/.55); im=cam(PB,x,y,z,780); put(im,lambda l:(view(l,x,y,z,780),fb(l,t)))
        if k<1: im=cv2.addWeighted(grade(im,NIGHT),1-k,im,k,0)
        return snow(im,t,90)
    return f
def two():
    x0,y0=POS[0]; x1,y1=POS[1]; t0=T0('two'); cut=sw('plötzlich')-t0-.25; q=ls(idx('two')+1)-t0
    return daynight(yard(0),yard(1),lambda t:(530,860,1.35+.05*t),lambda u:path(u,[(0,520,900,1.35),(.1,x1,y1-190,1.75,2.2),(q-cut,x1+20,y1-60,1.5,2.6)]),cut,lambda l,t:snowman(l,x0,y0,HT(y0),t),lambda l,t:snowman(l,x1,y1,HT(y1),t))
def three():
    P1,P2=yard(1),yard(2); FR=frame_(); x1,y1=POS[1]; x2,y2=POS[2]; t0=T0('three'); cut=sw('direkt')-t0-.35; q=ls(idx('three')+1)-t0
    f0=daynight(P1,P2,lambda t:(540,740,1.),lambda u:path(u,[(0,540,740,1.06),(.05,540,740,1.,.8),(q-cut,600,700,1.28,2.2)]),cut,lambda l,t:snowman(l,x1,y1,HT(y1),t),lambda l,t:snowman(l,x2,y2,HT(y2),t,shov=0))
    def f(t,d):
        im=f0(t,d); z=1. if t<q else 1+.36*ease((t-q)/2.2); s=0
        if cut<t<cut+.6: s=10*math.exp(-(t-cut)*7)*math.sin(t*85); im=np.roll(im,int(s),1)
        over(im,zoomA(FR,z)); return im
    return f
def wife(l):        # Frau von hinten am Fenster
    c=l.c; c.move_to(560,1920); c.curve_to(570,1420,650,1330,770,1300); c.line_to(870,1300); c.curve_to(990,1330,1070,1420,1090,1920); c.close_path(); g=C.LinearGradient(560,0,1090,0); g.add_color_stop_rgb(0,*hx('#4c8a84')); g.add_color_stop_rgb(1,*hx('#2b5450')); c.set_source(g); c.fill()
    for i in range(9): l.line([(600+i*56,1420+abs(i-4)*16),(590+i*58,1920)],'#2b5450',5,.45)
    l.rect(778,1210,84,120,'#d9a583',r=20); l.ell(820,1318,82,26,'#3f7670')
    c.move_to(700,1110); c.curve_to(690,930,950,930,940,1110); c.curve_to(945,1220,900,1262,820,1264); c.curve_to(740,1262,695,1220,700,1110); l.fill('#6b4227')
    for i in range(7): X=726+i*31; c.move_to(X,1010+abs(i-3)*10); c.curve_to(X-6,1100,X+4,1180,lerp(X,820,.35),1250); c.set_source_rgba(*hx('#8f5c38'),.7); c.set_line_width(5); c.stroke()
    l.circ(820,952,58,'#6b4227'); l.circ(808,938,38,'#855434',.7); l.line([(772,985),(868,985)],'#c93a3c',12)
def ask():
    P=yard(2); FR=frame_(); w=lay(); wife(w); WI=w.arr(); x2,y2=POS[2]; t0=T0('ask'); q=ls(idx('ask')+1)-t0; b=sl('immer')-t0; bx,by,bh,_=LURK[2]
    def f(t,d):
        ey=None
        x,y,z=path(t,[(0,560,740,1.),(q,600,720,1.12,1.2),(b-.25,bx,by-120,2.9,1.7)]); im=cam(P,x,y,z,740)
        put(im,lambda l:(view(l,x,y,z),snowman(l,x2,y2,HT(y2),t,shov=0))); snow(im,t+4,90); k=z**1.35; over(im,zoomA(FR,k))
        over(im,zoomA(WI,k,(k-1)*160,-(1-out(t/.5))*-260+(k-1)*260+4*math.sin(t*2)))
        if t>b+.55:
            g=min(1,(t-b-.55)/.35)*(0 if b+1.25<t<b+1.36 else 1); k_=bh/400
            def ey(l):
                view(l,x,y,z)
                for s in(-1,1): X=bx+s*15*.84*k_; Y=by-362*k_; l.glow(X,Y,26*k_,'#f4ffd0',.8*g); l.ell(X,Y,6.5*k_,5*k_,'#fbffe6',g)
        else: ey=None
        if t>b: im=cv2.addWeighted(im,1-.35*ease((t-b)/1.2),grade(im,NIGHT),.35*ease((t-b)/1.2),0)
        if ey: put(im,ey)
        return im
    return f
def kettle(l,x,y,rot):
    c=l.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(1.25,1.25)
    c.new_sub_path(); c.arc(20,-120,92,math.pi*1.02,math.pi*1.98); c.set_source_rgb(*hx('#22272d')); c.set_line_width(24); c.set_line_cap(1); c.stroke()
    l.poly([(-96,20),(-178,-74),(-150,-92),(-70,-40)],'#a9322f')
    c.move_to(-110,90); c.curve_to(-130,-70,-60,-118,20,-118); c.curve_to(100,-118,170,-70,150,90); c.close_path(); g=C.LinearGradient(-120,0,150,0); g.add_color_stop_rgb(0,*hx('#d9524a')); g.add_color_stop_rgb(1,*hx('#8f2628')); c.set_source(g); c.fill()
    l.ell(20,92,130,18,'#7a2022'); l.ell(20,-116,52,13,'#7a2022'); l.circ(20,-134,14,'#22272d'); l.ell(-58,-20,16,52,'#ffffff',.3); c.restore()
def melt():
    P=yard(2,lurk=False); x2,y2=POS[2]; t0=T0('melt'); a=sw('hole')-t0; q=sw('kippe')-t0-.35; e=ls(idx('melt')+1)-t0+1.5
    def f(t,d):
        m=.98*ease((t-q-.3)/(e-q-.3))**.9 if t>q+.3 else 0; x,y,z=path(t,[(0,500,760,1.02),(q-.4,470,840,1.18,1.6),(e-.35,430,1190,1.75,1.8)]); im=cam(P,x,y,z,760)
        kx=lerp(1350,690,out((t-a+.2)/.9)); kx+=900*ease((t-e+.35)/.7); ky=330; r=-.75*ease((t-q+.25)/.5); h=HT(y2); top=y2-h*.98*(1-m*.95)-10
        def d_(l):
            view(l,x,y,z,760); snowman(l,x2,y2,h,t,melt=m,shov=0); on=q<t<e-.3
            sx,sy=kx-178*1.25*math.cos(r)-74*1.25*math.sin(-r)*.6-10,ky-178*1.25*math.sin(r)-74*1.25*math.cos(r)*.6+35
            if on:
                g=min(1,(t-q)/.25); c=l.c; ex,ey=x2+20,lerp(sy,max(top+20,sy+60),g)
                for w,co,al in((34,'#cfe6f5',.75),(16,'#ffffff',.9)): c.move_to(sx,sy); c.curve_to(sx-60,sy+20,ex+6*math.sin(t*30),sy+90,ex+8*math.sin(t*23),ey); c.set_source_rgba(*hx(co),al); c.set_line_width(w); c.set_line_cap(1); c.stroke()
                for i in range(9): u=(t*2.2+i/9)%1; s_=(-1)**i; l.circ(ex+s_*(20+i*13)*u*1.6,ey-70*math.sin(u*3.1)+60*u,8*(1-u)+3,'#dff0fa',.9)
            kettle(l,kx,ky,r)
            if t>q:
                for i in range(16):
                    u=(t*.55+i/16)%1; st=min(1,(t-q)/.6)*(1-ease((t-e-.3)/1.)); l.glow(x2+math.sin(i*2.4+t)*150*(.5+u)+30,lerp(y2-h*.75*(1-m),y2-h*.75*(1-m)-430,u),90+130*u,'#ffffff',.5*st*math.sin(u*math.pi))
        put(im,d_); return snow(im,t,60)
    return f
def osd(l,tm,rec=True):
    l.rect(60,205,10,60,'#ffffff',.8); l.rect(60,205,60,10,'#ffffff',.8); l.rect(1010,205,10,60,'#ffffff',.8); l.rect(960,205,60,10,'#ffffff',.8)
    l.rect(60,1110,10,60,'#ffffff',.8); l.rect(60,1160,60,10,'#ffffff',.8); l.rect(1010,1110,10,60,'#ffffff',.8); l.rect(960,1160,60,10,'#ffffff',.8)
    if rec: l.circ(120,272,13,'#ff4a3a')
    l.text('GARTEN',146,286,40,'#ffffff','Poppins',1,.95); l.text(tm,960,336,40,'#ffffff','Poppins',1,.95,'l') if 0 else l.text(tm,745,286,42,'#ffffff','Poppins',1,.95)
SCAN=np.ones((H,W,3),np.uint8)*255; SCAN[::6]=205; SCAN[1::6]=225
@lru_cache(None)
def filmyard(): return pyr(grade(yard(1,lurk=False)[2][1],FILM))
def footage(t,b=None,shov=0,sec=0,zz=1.,shake=0,bt=0):       # b=(x,y,Hoehenfaktor,Armheben)
    x,y,z=540+shake,740,zz; im=cam(filmyard(),x,y,z)
    if b:
        X,Y,al,ar=b; l=lay(); view(l,x,y,z); l.ell(X,Y,(Y-700)*.75,(Y-700)*.07,'#0c1a18',.5*al); beast(l,X,Y,2.05*(Y-700),bt,al,1,1,col='#0a1413',arms=ar); over(im,l.arr())
    x2,y2=POS[2]; put(im,lambda l:(view(l,x,y,z),snowman(l,x2-60,y2,HT(y2),t*.6,shov=shov)),FILM); snow(im,t*1.3,120,(205,232,222),60)
    im=cv2.multiply(im,SCAN,scale=1/255)
    s=int(sec); put(im,lambda l:osd(l,'03:%02d:%02d'%(s//60,s%60),int(t*2)%2==0)); return im
def film():
    t0=T0('film'); q=sw('Video')-t0
    r=lay(); r.grad(0,0,W,1240,'#2b2531','#443541'); r.grad(0,1240,W,680,'#5a3f30','#1c120e'); r.glow(170,420,620,'#ffb765',.55); r.line([(170,560),(170,1240)],'#1b1418',14); r.poly([(60,560),(280,560),(230,390),(110,390)],'#ffd79a'); r.ell(170,1240,90,14,'#1b1418')
    r.rect(690,330,300,400,'#161c2a'); r.rect(700,340,280,380,'#26364f'); r.line([(840,340),(840,720)],'#161c2a',12); r.line([(700,530),(980,530)],'#161c2a',12); r.rect(676,724,328,20,'#5c4a4f')
    for i in range(14): r.circ(715+(i*67)%255,350+(i*113)%360,4,'#dfe9f4',.8)
    BG_=r.rgb(); tb=lay(); tb.rect(150,500,780,640,'#000000',.5,r=50); tb.rect(130,470,820,640,'#15181c',r=50); T1=tb.arr(); hd=lay()
    for s in(-1,1):
        X=540+s*430; c=hd.c; hd.poly([(X+s*10,980),(X+s*150,1180),(X+s*190,1920),(X-s*70,1920),(X-s*60,1100)],'#3a5f7d'); hd.ell(X-s*4,1010,64,96,'#e3ad86'); hd.rect(X-(70 if s>0 else 20),900,90,46,'#edbb95',r=23)
    HA_=hd.arr()
    def f(t,d):
        k=ease((t-q+.5)/1.5); s=lerp(1,1.42,k); scr=footage(t,None,0,45+t); scr=scr[200:200+int(1080*560/740),:]; scr=cv2.resize(scr,(740,560),interpolation=cv2.INTER_AREA)
        im=BG_.copy(); over(im,T1); im[510:1070,170:910]=scr; g=lay(); 
        l=lay(); l.circ(540,790,64,'#000000',.55*(1-k)); l.poly([(518,752),(518,828),(582,790)],'#ffffff',.95*(1-ease((t-q)/.3))); over(im,l.arr()); over(im,HA_); return zoom(im,s,.5,.41)
    return f
def bpath(u):       # Wesen kommt naeher
    k=ease(u); return lerp(800,775,k),lerp(805,985,k)
def beast_():
    t0=T0('beast'); a=sw('kommt')-t0-.2; q=ls(idx('beast')+1)-t0
    def f(t,d):
        u=.55*min(1,max(0,(t-a)/(q-a)))+.45*min(1,max(0,(t-q)/(d-q))); X,Y=bpath(u); al=min(1,max(0,(t-a)/.8)); z=1+.16*ease((t-q)/2.2)
        g=1 if not(a-.25<t<a) else .3; im=footage(t,(X,Y,al,0),0,60*0+178+t,z,4*math.sin(t*3.2)*u,t); return im if g==1 else cv2.convertScaleAbs(im,alpha=g)
    return f
def shield():
    t0=T0('shield'); a=sw('hebt')-t0-.25; b=sw('weicht')-t0-.15
    def f(t,d):
        r=out((t-a)/.45); k=ease((t-b)/1.9); X=lerp(775,830,k); Y=lerp(985,790,k); sh=12*math.exp(-max(0,t-a-.2)*5)*math.sin(t*80) if t>a+.2 else 0
        return footage(t+4,(X,Y,1-ease((t-b-1.1)/.9),.5*ease(t/.5)*(1-ease((t-b)/.6))),r,184+t,1.16-.06*ease((t-a)/.6),sh,t*1.4)
    return f
# --- Gegenblick: vom Garten zum Haus
@lru_cache(None)
def house(warm=True):
    l=L(W*SS,H*SS); c=l.c; c.scale(SS,SS); l.grad(0,0,W,1000,'#16233f','#4a5f86'); r=random.Random(4)
    for i in range(80): l.circ(r.random()*W,r.random()*420,r.choice([1.2,1.8,2.6]),'#eaf1f8',.2+.6*r.random())
    for i,x in enumerate((-20,60,1000,1080)): fir(l,x,900,560+60*(i%2),'#1b2c40','#8fa6c4',1,i)
    l.rect(150,520,780,440,'#7d6a63'); 
    for q in range(11): l.line([(150,540+q*40),(930,540+q*40)],'#65544f',3,.6)
    l.rect(760,250,76,190,'#5d4943'); l.rect(752,238,92,22,'#dfe9f6',r=8); l.poly([(80,540),(300,290),(780,290),(1000,540)],'#443a45'); l.poly([(70,536),(296,274),(784,274),(1010,536),(960,520),(770,318),(310,318),(120,520)],'#dbe6f5')
    for i in range(12): X=110+i*78; l.poly([(X-7,538),(X+7,538),(X,566+(i*17)%22)],'#cfe0f4')
    W1,W2=('#ffd98c','#ffb555') if warm else ('#31415c','#1f2a40')
    for x,y,w,h in((210,610,150,170),(720,610,150,170),(425,580,230,380)):
        l.rect(x-12,y-12,w+24,h+24,'#efe6da'); l.grad(x,y,w,h,W1,W2); l.rect(x+w/2-5,y,10,h,'#efe6da'); 
        if h<200: l.rect(x,y+h/2-5,w,10,'#efe6da'); l.rect(x-20,y+h+8,w+40,16,'#e8f0fa',r=7)
    if warm:       # zwei Silhouetten hinter der Tuer
        for x,s,k in((485,1,.0),(600,.93,1)):
            l.circ(x,700/1,26*s,'#5a3320'); l.poly([(x-44*s,960),(x-40*s,756),(x-14,728),(x+14,728),(x+40*s,756),(x+44*s,960)],'#5a3320')
            if k: l.circ(x,672,14,'#5a3320')
        l.rect(535,580,10,380,'#efe6da')
    g=C.LinearGradient(0,940,0,1700); g.add_color_stop_rgb(0,*hx('#a8bbd8')); g.add_color_stop_rgb(1,*hx('#5d749c')); c.set_source(g); c.rectangle(0,945,W,1000); c.fill()
    l.ell(540,948,700,16,'#c3d2e8')
    for (x,y,w,h) in((200,1040,380,24),(860,1100,420,30),(300,1260,520,44),(820,1480,600,60)): l.ell(x,y+h*.6,w,h,'#5f77a0',.35); l.ell(x,y,w,h,'#bccde6',.4)
    if warm: l.glow(540,1010,420,'#ffc46a',.6,.3); l.glow(285,700,260,'#ffc46a',.35); l.glow(795,700,260,'#ffc46a',.35); l.glow(540,770,360,'#ffc46a',.35)
    return pyr(l)
EVE=gm(.70,.78,.98,.85)
def truth():
    P=house(True); t0=T0('truth'); q=sw('Er',) if 0 else next(w[1] for w in T['words'] if w[0]=='jede')-t0-1.0
    def f(t,d):
        x,y,z=path(t,[(0,540,930,1.55),(.1,540,880,1.32,2.),(q,540,800,1.0,2.4)]); im=cam(P,x,y,z,760)
        l=lay(); view(l,x,y,z,760); l.glow(540,900,430,'#ffd79a',.35); snowman(l,540,1190,640,t,True,shov=0); over(im,gradeA(l.arr(),EVE)); return snow(im,t,110,(214,226,244))
    return f
def gone():
    A,B_=house(True),house(False); l0=T0('gone')
    def f(t,d):
        x,y,z=path(t,[(0,540,800,1.0),(.05,500,1130,2.0,2.2)]); k=ease((t-.1)/1.1); im=mix(cam(A,x,y,z,760),cam(B_,x,y,z,760),k)
        put(im,lambda l:(view(l,x,y,z,760),snowman(l,540,1190,640,t,True,melt=0,shov=0)),EVE,1-k)if k<1 else 0
        put(im,lambda l:(view(l,x,y,z,760),snowman(l,540,1190,640,t,melt=.985,shov=0)),EVE,k); return snow(im,t+5,110,(190,204,228))
    return f
@lru_cache(None)
def nightyard(lit):
    P=yard(1,True,False,lit)[2][1]; im=grade(P,NIGHT if lit else gm(.09,.13,.22,.4))
    if lit:
        g=lay(); g.glow(854,1010,1050,'#ffd98a',.85,.62); g.glow(854,876,230,'#fff0c0',.9); G=cv2.resize(g.rgb(),(W*SS,H*SS)).astype(np.uint16)
        a=(P.astype(np.uint16)*G)>>8; im=cv2.add(im,(a*0.85).astype(np.uint8)); k=lay(); k.glow(854,876,190,'#fff0c0',.8); im=cv2.add(im,cv2.resize(k.rgb(),(W*SS,H*SS)))
    return pyr(im)
def leftover(l,t): snowman(l,215,1250,640,t,melt=.985,shov=0,shadow=False)
def light():
    A,B_=nightyard(False),nightyard(True); FR=gradeA(frame_(),gm(.5,.5,.55,.8)); t0=T0('light'); q=sw('Licht')-t0-.05; r=ls(idx('light')+1)-t0; LM=gm(.62,.62,.62,.8)
    def f(t,d):
        on=t>q and not(q+.1<t<q+.2); x,y,z=path(t,[(0,540,740,1.),(r-.25,690,850,2.5,1.1),(r+1.1,575,1230,1.55,d-r-1.1)]); im=cam(B_ if on else A,x,y,z,740)
        put(im,lambda l:(view(l,x,y,z),leftover(l,t)),LM if on else gm(.12,.16,.25,.4)); snow(im,t,110,(236,226,200) if on else (60,74,98))
        if q<t<q+.35 and on: im=cv2.convertScaleAbs(im,alpha=1+.5*(1-(t-q)/.35))
        k=z**1.4; 
        if k<3: over(im,zoomA(FR,k))
        return im
    return f
def final():
    # Wohnzimmer von innen, Tuer steht offen
    BGp=nightyard(True)[0][1]; l=L(W*2,H*2); c=l.c; c.scale(2,2); l.grad(0,0,W,900,'#5b4a50','#8a6d62'); l.rect(0,872,W,30,'#d9cbb8'); l.grad(0,900,W,1020,'#a87850','#5a3a24')
    for i in range(-9,20): X=540+(i-5)*46; l.line([(X,900),(540+(X-540)*3.6,1920)],'#6e4a2e',3,.7)
    for i in range(1,11): l.line([(0,900+11*i*i),(W,900+11*i*i)],'#6e4a2e',2,.35)
    l.rect(268,170,544,732,'#efe4d4'); l.rect(290,192,500,710,'#0a1220')
    # Bild oder Regal an der Wand, Vorhaenge
    l.rect(60,330,150,190,'#3b2a22'); l.rect(72,342,126,166,'#7fa0a8'); l.poly([(72,508),(110,420),(140,460),(165,400),(198,508)],'#4f6f66')
    for s,x in((1,214),(-1,866)):
        for i in range(4): l.rect(x-26+i*13,150,14,745,'#a9493d' if i%2 else '#8d3a32')
    l.rect(170,136,740,16,'#3b2a22',r=8); l.rect(900,560,130,340,'#4b3428'); l.rect(890,548,150,18,'#6b4c39'); l.rect(945,430,40,118,'#3d6b66',r=14); l.glow(965,380,120,'#e8b0a0',.25)
    for q in range(6): l.circ(965+30*math.cos(q),390+26*math.sin(q),18,'#c95a5a' if q%2 else '#e0877a')
    l.glow(540,930,560,'#ffd98a',.45,.35); 
    y=960; i=0       # nasse Spuren zum Betrachter hin
    while y<2000: s=(y-760)/330; sd=1 if i%2 else -1; foot(l,540+sd*62*s,y,s*1.02,sd,'#26201f',.78,True); y+=95*s; i+=1
    R_=cv2.cvtColor(l.arr(),cv2.COLOR_BGRA2RGB)
    v=cv2.resize(BGp[330:330+1136,140:940],(1000,1420),interpolation=cv2.INTER_AREA); R_[384:1804,580:1580]=v
    s2=L(W*2,H*2); s2.c.scale(2,2); s2.ell(540,900,270,20,'#f1f5fa'); s2.poly([(290,192),(150,130),(150,1000),(290,902)],'#efe4d4'); s2.poly([(272,220),(170,178),(170,945),(272,880)],'#5f7c98',.9); s2.poly([(262,230),(200,205),(172,640),(172,480)],'#ffffff',.25); s2.circ(163,600,11,'#c9a35a')
    b=s2.arr(); a=b[:,:,3:]/255.; R_=(R_*(1-a)+b[:,:,2::-1]).clip(0,255).astype(np.uint8)
    P=[(1,cv2.resize(R_,(W,H),interpolation=cv2.INTER_AREA)),(2,R_)]; e=sl('zurück')-T0('final'); 
    sh=lay(); sh.c.save(); beast(sh,540,2250,1750,0,1,0,0,col='#000000',arms=.55); sh.c.restore(); S0=cv2.GaussianBlur(sh.arr(),(0,0),16)
    def f(t,d):
        z=lerp(1.62,1.0,ease(t/1.9)); y=lerp(860,740,ease(t/1.9)); im=cam(P,540,y,z,740)
        for i in range(26): # Schnee weht herein
            u=(t*.5+i/26)%1; X=540+(i*83%420-210)*(1+u); Y=lerp(430+(i*61)%300,1000+(i*37)%260,u); r=2+4*u; cv2.circle(im,(int((540+(X-540)*z)*8),int((740+(Y-y)*z)*8)),int(r*8*z),(240,240,238),-1,cv2.LINE_AA,3)
        k=ease((t-e-.15)/1.5)
        if k>0: s=lerp(1.02,1.12,k); over(im,cv2.warpAffine(S0,np.float32([[s,0,540*(1-s)],[0,s,(1-k)*1500]]),(W,H)),0,0,.8)
        if t>d-.75: im=im if int(t*22)%3 and t<d-.35 else (im*.12).astype(np.uint8)
        return im
    return f
SC=dict(one=one,two=two,three=three,ask=ask,melt=melt,film=film,beast=beast_,shield=shield,truth=truth,gone=gone,light=light,final=final)
