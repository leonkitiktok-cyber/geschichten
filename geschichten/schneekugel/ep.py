from more import *
from functools import lru_cache
ENDC=('Würdest du schütteln?','Folge für die nächste Geschichte')
PI=math.pi
def lerp(a,b,k): return a+(b-a)*k
def path(t,keys):       # keys: (Zeit, x, y, Zoom, Dauer)
    x,y,z=keys[0][1:4]
    for q,a,b,c,du in keys[1:]: k=ease((t-q)/du); x,y,z=lerp(x,a,k),lerp(y,b,k),z*(c/z)**k
    return x,y,z
def sl(n): return [w[1] for w in T['words'] if w[0].startswith(n)][-1]
def after(n,q): return next(w[1] for w in T['words'] if w[0].startswith(n) and w[1]>=q-.01)
def idx(n): return [l[0] for l in LN].index(n)
def gm(r,g,b,sat=.35): lu=np.array([.3,.59,.11]); M=sat*np.eye(3)+(1-sat)*np.stack([lu]*3); return (np.diag([r,g,b])@M).astype(np.float32)
def grade(im,M): return cv2.transform(im,M)
def gradeA(a,M): F=np.eye(4,dtype=np.float32); F[:3,:3]=M[::-1,::-1]; return cv2.transform(a,F)
def dk(h,k): return '#%02x%02x%02x'%tuple(int(min(255,255*v*k)) for v in hx(h))
class Spr:              # Zeichnung mit eigenem Nullpunkt, in mehreren Groessen vorgerendert
    def __init__(s,fn,x0,y0,w,h,scales=(1,2)):
        s.o=(x0,y0); s.v=[]
        for k in scales: l=L(int(w*k),int(h*k)); l.c.scale(k,k); l.c.translate(-x0,-y0); fn(l); s.v.append((k,l.arr()))
    def mat(s,k,x,y,z,rot):
        c,n=math.cos(rot)*z,math.sin(rot)*z; x0,y0=s.o; a=np.float32([[c/k,-n/k,c*x0-n*y0+x],[n/k,c/k,n*x0+c*y0+y]]); return a
    def put(s,im,x,y,z=1,rot=0,al=1.,M=None):
        k,a=next((q for q in s.v if q[0]>=z*.95),s.v[-1]); b=cv2.warpAffine(a,s.mat(k,x,y,z,rot),(W,H),flags=cv2.INTER_LINEAR); over(im,gradeA(b,M) if M is not None else b,0,0,al); return im
def cam(P,cx,cy,z,ty=740,rot=0,dx=0,dy=0):     # P: Liste (Massstab, Bild)
    s,im=next((q for q in P if q[0]>=z*.95),P[-1]); k=z/s; c,n=k*math.cos(rot),k*math.sin(rot); X,Y=cx*s,cy*s
    return cv2.warpAffine(im,np.float32([[c,-n,540-c*X+n*Y+dx],[n,c,ty-n*X-c*Y+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def pyr(im,ss): return [(k,cv2.resize(im,(int(W*k),int(H*k)),interpolation=cv2.INTER_AREA)) for k in (1,1.8) if k<ss]+[(ss,im)]
def fir(l,x,y,h,c,snow,seed=0):
    r=random.Random(seed); l.rect(x-h*.025,y-h*.12,h*.05,h*.14,'#2a211c')
    for i in range(5):
        w=h*(.30-.05*i); y0=y-h*(.08+.17*i); y1=y0-h*.30; j=r.uniform(-.01,.01)*h
        l.poly([(x-w,y0+j),(x-w*.5,y0-h*.02),(x-w*.2,y0+h*.012),(x+w*.25,y0-h*.012),(x+w*.6,y0+h*.01),(x+w,y0-j),(x,y1)],c)
        l.poly([(x,y1),(x-w*.62,y0-h*.10),(x-w*.30,y0-h*.115),(x-w*.12,y0-h*.075),(x+w*.10,y0-h*.13),(x+w*.36,y0-h*.115)],snow,.9)
# ---------------------------------------------------------------- Dorf bei Nacht
def house(l,x,y,w,h,col,rh,seed=0,door=True):       # x Mitte, y Boden
    r=random.Random(seed); X=x-w/2; Y=y-h; l.ell(x,y+4,w*.62,16,'#0c1630',.35)
    l.rect(x+w*.2,Y-rh*.9,w*.11,rh*.6,dk(col,.55)); l.ell(x+w*.255,Y-rh*.9,w*.075,6,'#e6effa')
    l.grad(X,Y,w,h,col,dk(col,.72)); l.rect(X+w*.84,Y,w*.16,h,'#0a1024',.22)
    for q in range(1,int(h/26)): l.line([(X,Y+q*26),(X+w,Y+q*26)],dk(col,.6),2,.35)
    l.poly([(X-w*.09,Y+6),(x,Y-rh),(X+w*1.09,Y+6)],dk(col,.5)); l.poly([(X-w*.11,Y+8),(X-w*.02,Y-rh*.18),(x,Y-rh*1.1),(X+w*1.02,Y-rh*.18),(X+w*1.11,Y+8),(X+w*.9,Y-rh*.12),(X+w*.7,Y-rh*.2),(x,Y-rh*.55),(X+w*.28,Y-rh*.16),(X+w*.1,Y-rh*.1)],'#dbe7f6')
    for q in range(7): u=X-w*.06+q*w*1.12/6; l.poly([(u-4,Y+5),(u+4,Y+5),(u,Y+14+r.random()*18)],'#cfe0f4')
    ww,wh=w*.2,w*.24; n=2 if h<w*1.05 else 2
    for fl in range(1 if h<w*.75 else 2):
        for i in range(3):
            wx=X+w*(.12+.28*i); wy=Y+h*(.14 if h>=w*.75 else .2)+fl*h*.44
            if fl==(0 if h<w*.75 else 1) and i==1 and door: l.rect(wx-2,y-h*.42,ww+6,h*.42,dk(col,.4),r=4); l.circ(wx+ww-4,y-h*.2,3.5,'#e0bd74'); continue
            on=r.random()<.72; l.rect(wx-5,wy-5,ww+10,wh+10,'#e9e2d8'); l.grad(wx,wy,ww,wh,'#ffdf94' if on else '#33456b','#ffb04e' if on else '#22304f'); l.rect(wx+ww/2-2,wy,4,wh,'#e9e2d8'); l.rect(wx,wy+wh/2-2,ww,4,'#e9e2d8'); l.ell(wx+ww/2,wy+wh+8,ww*.72,6,'#e6effa')
            if on: l.glow(wx+ww/2,wy+wh/2,ww*2.3,'#ffb95e',.33)
V=2.2
@lru_cache(None)
def sky():
    l=L(int(W*V),int(H*V)); l.c.scale(V,V); l.grad(0,0,W,1050,'#101f4a','#54719f'); l.rect(0,1050,W,900,'#54719f'); r=random.Random(3)
    l.glow(300,120,700,'#4a63b8',.35)
    for i in range(150): x,y=r.random()*W,14+r.random()*806; q=r.choice([1.3,1.8,2.4,3.2]); l.circ(x,y,q,'#f2f6ff',.35+.6*r.random()); (q>3 and l.glow(x,y,20,'#cfe0ff',.5))
    l.glow(850,170,360,'#e9eeff',.5); l.circ(850,170,62,'#f6f1dc'); [l.circ(850+a,170+b,c,'#d8d0b6',.6) for a,b,c in((-20,-14,13),(18,10,17),(-8,26,9),(26,-22,7))]
    return pyr(l.rgb(),V)
def town_(l):
    c=l.c; r=random.Random(8)
    c.move_to(-60,905); c.curve_to(200,800,420,880,620,850); c.curve_to(820,800,1000,850,1140,880); c.line_to(1140,1980); c.line_to(-60,1980); c.close_path(); l.fill('#7f9bc4')
    for i in range(22): fir(l,-40+i*54+r.uniform(-14,14),900+r.uniform(-16,16),r.uniform(90,150),'#2b4468','#b9cde8',i)
    c.move_to(-60,960); c.curve_to(260,915,520,965,760,930); c.curve_to(900,915,1000,930,1140,940); c.line_to(1140,1980); c.line_to(-60,1980); c.close_path(); g=C.LinearGradient(0,930,0,1700); g.add_color_stop_rgb(0,*hx('#a3bbdc')); g.add_color_stop_rgb(.4,*hx('#c3d5ec')); g.add_color_stop_rgb(1,*hx('#7f98c0')); c.set_source(g); c.fill()
    # Kirche
    l.rect(236,760,104,250,'#a99c98'); l.grad(236,760,104,250,'#b5a8a4','#85797c'); l.poly([(222,764),(288,600),(354,764)],'#4b4560'); l.poly([(222,764),(288,596),(300,640),(262,700),(250,764)],'#dbe7f6'); l.line([(288,604),(288,560)],'#e0bd74',5); l.line([(274,577),(302,577)],'#e0bd74',5)
    l.circ(288,812,27,'#f4ecd6'); l.line([(288,812),(288,793)],'#2a2230',4); l.line([(288,812),(301,820)],'#2a2230',4); l.rect(270,870,36,60,'#ffc870',r=16); l.glow(288,900,90,'#ffb95e',.4)
    for a in((90,1010,150,120,'#8c5a4c',72,1),(450,1000,160,112,'#5f7485',78,2),(640,1004,150,126,'#a07a4a',74,3),(820,998,165,116,'#7a4c58',80,4),(1010,1012,150,122,'#54786e',70,5)): house(l,*a)
    for a,b,h in((180,1050,190),(545,1046,170),(915,1050,200)): fir(l,a,b,h,'#1f3a55','#dbe7f6',int(a))
    for (x,y,w,h) in((250,1080,400,22),(840,1090,380,24)): l.ell(x,y,w,h,'#dfe9f7',.7)
    for a in((150,1230,270,232,'#b0654a',128,7),(480,1216,230,172,'#4d6c8a',112,11),(905,1236,280,238,'#8f6a3c',134,9)): house(l,*a)
    for a,b,h in((322,1236,270),(1075,1250,300),(-12,1250,300)): fir(l,a,b,h,'#183049','#e6effa',int(a))
    for x,y in((668,1250),(356,1300)):
        l.rect(x-4,y-190,8,190,'#1c2438'); l.rect(x-17,y-236,34,48,'#1c2438',r=5); l.rect(x-12,y-230,24,36,'#fff0b8'); l.ell(x,y-240,22,7,'#e6effa'); l.glow(x,y-212,170,'#ffd98a',.5); l.glow(x,y+6,230,'#ffd98a',.45,.3)
    for (x,y,w,h,a) in((540,1330,700,40,.6),(300,1470,620,50,.5),(820,1640,700,60,.45)): l.ell(x,y+h*.5,w,h,'#6f8cb8',a*.4); l.ell(x,y,w,h,'#dbe6f5',a)
@lru_cache(None)
def town(): return Spr(town_,-60,540,1200,1440,(1,V))
def tcam(x,y,z,ty=740,dx=0): return 540+(0-x)*z+dx,ty+(0-y)*z
FL=[(random.Random(i).random()*1180,random.Random(i+500).random()*1960,random.Random(i+900).choice([2,2,3,3,4,6,9])) for i in range(200)]
def snow(im,t,n=150,col=(240,246,255),wind=30,speed=1.):
    for i,(x,y,r) in enumerate(FL[:int(n)]):
        X=(x+wind*r*.5*t+math.sin(t*.9+i)*18)%1180-50; Y=(y+(55+r*38)*speed*t)%1960-20; cv2.circle(im,(int(X*8),int(Y*8)),int(r*8),col,-1,cv2.LINE_AA,3)
    return im
# Riss und Klebeband: gleiche Form auf dem Glas und am Himmel. Einheit = Radius
CR=[(-.86,-.10),(-.66,-.20),(-.52,-.06),(-.30,-.19),(-.12,-.04),(.06,-.16),(.22,.02),(.42,-.10),(.60,.06),(.88,-.02)]
BRN=[[(-.52,-.06),(-.60,.12),(-.52,.22)],[(-.30,-.19),(-.34,-.36),(-.22,-.46)],[(-.12,-.04),(-.05,.13),(-.13,.25)],[(.06,-.16),(.12,-.34),(.05,-.45)],[(.22,.02),(.32,.17),(.28,.30)],[(.42,-.10),(.52,-.26),(.48,-.36)],[(.60,.06),(.68,.18)]]
def crack(l,R,k,w,glow=0):        # k 0..1 waechst
    def part(p,k):
        d=[math.dist(a,b) for a,b in zip(p,p[1:])]; rest=sum(d)*min(1,max(0,k)); o=[p[0]]
        for a,b,e in zip(p,p[1:],d):
            if rest<=0: break
            u=min(1,rest/e); o.append((lerp(a[0],b[0],u),lerp(a[1],b[1],u))); rest-=e
        return [(x*R,y*R) for x,y in o]
    M=part(CR,k); S=[part(b,(k-(b[0][0]+.86)/1.74)*4) for b in BRN]; S=[s for s in S if len(s)>1]
    if len(M)<2: return
    for p,f in [(M,1)]+[(s,.6) for s in S]:
        if glow: l.line(p,'#bfe0ff',w*f*5,.16*glow); l.line(p,'#dff0ff',w*f*2.6,.3*glow)
        l.line([(x+w*.5,y+w*.6) for x,y in p],'#0a1020',w*f*1.5,.65); l.line(p,'#ffffff',w*f,.97)
def tape(l,R,k):        # k 0..1 wird von links nach rechts aufgeklebt
    if k<=0: return
    c=l.c; c.save(); c.rotate(.035); w=1.96*R*k; x=-.98*R; h=.40*R; y=-.28*R; n=11
    p=[(x+(.016*R if i%2 else 0),y+h*i/n) for i in range(n+1)]+[(x+w-(.016*R if i%2 else 0),y+h*i/n) for i in range(n,-1,-1)]
    l.poly([(a+.01*R,b+.025*R) for a,b in p],'#000000',.25); l.poly(p,'#e2c48d',.66); l.poly([(x+.02*R,y+h*.10),(x+w-.02*R,y+h*.10),(x+w-.02*R,y+h*.24),(x+.02*R,y+h*.24)],'#ffffff',.30)
    for i in range(5): u=x+w*(.12+.19*i); l.line([(u,y+2),(u+.03*R,y+h-2)],'#ffffff',.008*R,.35); l.line([(u+.012*R,y+2),(u+.042*R,y+h-2)],'#9a7a44',.006*R,.35)
    l.line([(x,y),(x+w,y)],'#fff2d0',.008*R,.7); l.line([(x,y+h),(x+w,y+h)],'#8d6d38',.008*R,.6); c.restore()
@lru_cache(None)
def ctSpr(kind): return Spr(lambda l:crack(l,540,1,7,1) if kind=='c' else tape(l,540,1),-600,-330,1200,660,(1,V))
SKC=(540,345)           # Mitte von Riss und Klebeband am Himmel
def outside(t,x,y,z,ty=740,dx=0,rot=0,cr=0,tp=0,face=None,sn=150,bright=1.,sp=1.,wind=30,lights=True,tint=None,tpa=1.,low=0.,up_=0.):
    im=cam(sky(),x,y,z,ty,0,dx)
    if tint is not None: im=cv2.addWeighted(im,1-tint[1],tint[0],tint[1],0)
    X,Y=tcam(x,y,z,ty,dx); CY=SKC[1]-up_
    if face: face(im,X,Y,z)
    if cr:
        sx,sy=X+SKC[0]*z,Y+CY*z
        if cr>=1: ctSpr('c').put(im,sx,sy,z)
        else: l=lay(); l.c.translate(sx,sy); l.c.scale(z,z); crack(l,540,cr,7,1); over(im,l.arr())
    if tp:
        if tp>=1: ctSpr('t').put(im,X+SKC[0]*z,Y+CY*z,z,0,tpa)
        else: l=lay(); l.c.translate(X+SKC[0]*z,Y+CY*z); l.c.scale(z,z); tape(l,540,tp); over(im,l.arr())
    town().put(im,X,Y+low*z,z)
    if bright!=1: im=cv2.convertScaleAbs(im,alpha=bright)
    return snow(im,t,sn,wind=wind,speed=sp) if sn>0 else im
# ---------------------------------------------------------------- Erzaehler: Brille, gelber Pulli
SKN='#eab68f'; HAIR='#6a3f26'; PUL='#e0a02e'
def head(l,x,y,s,look=(0,0),smile=0.,brow=0.,op=0.,blink=0.,body=True,wide=1.,rot=0,refl=None):
    c=l.c; c.save(); c.translate(x,y); c.scale(s,s)
    if body:
        c.move_to(-345,1150); c.line_to(-330,640); c.curve_to(-325,330,-230,275,-90,232); c.line_to(90,232); c.curve_to(230,275,325,330,330,640); c.line_to(345,1150); c.close_path(); g=C.LinearGradient(-330,0,330,0); g.add_color_stop_rgb(0,*hx('#f0b443')); g.add_color_stop_rgb(1,*hx('#b0741c')); c.set_source(g); c.fill()
        for i in range(-5,6): l.line([(i*40,290+abs(i)*9),(i*56,1150)],'#a86f1b',5,.35)
        l.rect(-58,130,116,120,dk(SKN,.76),r=20); l.ell(0,246,96,30,'#c98a24'); l.ell(0,238,66,20,dk(SKN,.7))
    c.rotate(rot)
    for q in(-1,1): l.ell(q*136,6,24,42,dk(SKN,.84)); l.ell(q*138,8,12,26,dk(SKN,.66))
    c.move_to(-134,-50); c.curve_to(-138,104,-84,196,0,200); c.curve_to(84,196,138,104,134,-50); c.curve_to(134,-195,-134,-195,-134,-50); g=C.LinearGradient(-134,0,134,0); g.add_color_stop_rgb(0,*hx('#f6c9a3')); g.add_color_stop_rgb(.6,*hx(SKN)); g.add_color_stop_rgb(1,*hx(dk(SKN,.78))); c.set_source(g); c.fill()
    l.ell(-84,66,30,18,'#e07a5c',.28); l.ell(84,66,30,18,'#d06a50',.28)
    # Haare
    c.move_to(-146,4); c.curve_to(-182,-150,-120,-236,-30,-226); c.curve_to(20,-262,150,-230,152,-110); c.curve_to(164,-70,152,-30,146,4); c.curve_to(138,-40,128,-80,104,-104); c.curve_to(60,-84,20,-92,-8,-118); c.curve_to(-40,-84,-90,-80,-116,-92); c.curve_to(-134,-60,-138,-30,-146,4); l.fill(HAIR)
    for p in(((-60,-215),(-96,-170),(-118,-110)),((-8,-228),(-30,-180),(-30,-120)),((50,-232),(50,-180),(30,-116)),((100,-206),(112,-160),(108,-112))): c.move_to(*p[0]); c.curve_to(*p[0],*p[1],*p[2]); c.set_source_rgba(*hx('#9a6238'),.8); c.set_line_width(7); c.set_line_cap(1); c.stroke()
    for q in(-1,1):         # Augen und Brille
        ex=q*57; h=26*wide*(1-blink)+1.5
        l.ell(ex,-8,34,h,'#fbf7ee'); c.save(); c.translate(ex,-8); c.scale(34,h); c.arc(0,0,1,0,7); c.restore(); c.save(); c.clip()
        X,Y=ex+look[0]*17,-8+look[1]*13; l.circ(X,Y,16,'#4d7a4f'); l.circ(X,Y,9,'#0c0a0a'); l.circ(X+6,Y-6,4.5,'#ffffff'); c.restore(); c.new_path()
        l.line([(ex-32,-10-h*.4),(ex,-9-h),(ex+32,-10-h*.4)],'#4a2a1a',5,.8)
        l.line([(q*24,-66-brow*16),(q*58,-76-brow*26),(q*94,-62-brow*16)],HAIR,13)
        c.new_sub_path(); c.arc(ex,-6,49,0,7); c.set_source_rgba(1,1,1,.07); c.fill_preserve(); c.set_source_rgb(*hx('#20222a')); c.set_line_width(9); c.stroke()
        if refl: c.save(); c.arc(ex,-6,44,0,7); c.clip(); l.poly([(ex-44,20),(ex-10,-50),(ex+8,-50),(ex-26,40)],refl,.28); c.restore(); c.new_path()
    l.line([(-9,-12),(9,-12)],'#20222a',9); l.line([(-106,-14),(-136,-20)],'#20222a',8); l.line([(106,-14),(136,-20)],'#20222a',8)
    c.move_to(-4,20); c.curve_to(-18,52,-20,66,2,68); c.curve_to(14,68,18,62,18,58); c.set_source_rgb(*hx(dk(SKN,.66))); c.set_line_width(6); c.set_line_cap(1); c.stroke()
    w=42+smile*34; u=smile*26
    if op>.04: l.ell(0,122,26+10*op,6+30*op,'#4a1a1c'); l.ell(0,122+20*op,18,8*op,'#c25a58')
    else:
        c.move_to(-w,118-u); c.curve_to(-w*.55,122+u*2.1,w*.55,122+u*2.1,w,118-u)
        if smile>.35: c.curve_to(w*.5,118+u*.45,-w*.5,118+u*.45,-w,118-u); c.set_source_rgb(.98,.96,.91); c.fill_preserve()
        c.set_source_rgb(*hx('#8a3f35')); c.set_line_width(7); c.stroke()
    c.restore()
def finger(l,a,b,w,nail=None):
    l.line([a,b],dk(SKN,.62),w+5); l.line([a,b],SKN,w); l.line([(a[0],a[1]-w*.18),(b[0],b[1]-w*.18)],'#f8cfac',w*.32,.6)
    if nail: 
        an=math.atan2(b[1]-a[1],b[0]-a[0]); c=l.c; c.save(); c.translate(*b); c.rotate(an); l.ell(w*.12,0,w*.30,w*.27,'#fbe0cb'); c.restore()
def sleeve(l,a,b,w): l.line([a,b],dk(PUL,.55),w+8); l.line([a,b],PUL,w); l.line([(a[0]-w*.2,a[1]),(b[0]-w*.2,b[1])],'#f3bd55',w*.2,.6)
def openhand(l,x,y,s,side=1,rot=0,arm=520,palm=True):       # erhobene Hand, Finger nach oben, Daumen zur Seite -side
    c=l.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); sleeve(l,(side*26,arm),(0,150),118); l.rect(-48,80,96,80,dk(PUL,.82),r=22)
    finger(l,(-side*42,50),(-side*104,-22),36); l.rect(-62,-58,124,160,dk(SKN,.64),r=46); l.rect(-59,-55,118,154,SKN,r=44)
    for i,(u,h) in enumerate(((-44,-150),(-15,-176),(15,-168),(44,-132))): finger(l,(side*u,-30),(side*u*1.18,h),29)
    l.rect(-54,-46,108,130,SKN,r=40)
    if palm: l.line([(-36,10),(0,-6),(40,4)],dk(SKN,.74),5,.7); l.line([(-38,34),(-4,26),(20,66)],dk(SKN,.74),5,.6)
    c.restore()
def cuphand(l,x,y,s,side):      # leere, nach oben offene Hand von unten
    c=l.c; c.save(); c.translate(x,y); c.scale(side*s,s); c.rotate(.42); sleeve(l,(0,1100),(0,190),170); l.rect(-76,110,152,100,dk(PUL,.82),r=26)
    finger(l,(60,50),(150,-20),48); l.rect(-86,-70,172,210,dk(SKN,.64),r=60); l.rect(-82,-66,164,202,SKN,r=58)
    for u,h in((-60,-170),(-20,-206),(20,-198),(58,-156)): finger(l,(u,-30),(u*1.15,h),39)
    l.rect(-76,-56,152,170,SKN,r=54); l.ell(0,30,46,50,dk(SKN,.86),.5); l.line([(-54,0),(0,-20),(54,-4)],dk(SKN,.72),6,.7); l.line([(-52,40),(-6,26),(28,90)],dk(SKN,.72),6,.6); c.restore()
# ---------------------------------------------------------------- Schneekugel, Nullpunkt = Mitte des Glases, Radius 330
GR=330; WIN=(-52,66,74,74)   # kleines Fenster: x,y,w,h
def myhouse(l):
    l.ell(10,188,210,22,'#5d78a6',.5); l.rect(44,-190,32,70,'#5b3a34'); l.ell(60,-190,21,7,'#f4f8fd'); c=l.c
    l.grad(-128,-56,256,244,'#c0644a','#8a4133'); 
    for q in range(9): l.line([(-128,-34+q*25),(128,-34+q*25)],'#7a382c',2,.4)
    l.poly([(-156,-50),(0,-196),(156,-50)],'#8f4a3a'); l.poly([(-170,-44),(-142,-92),(0,-218),(142,-92),(170,-44),(146,-52),(0,-172),(-146,-52)],'#f2f7fd')
    for i in range(9): X=-146+i*36; 
    l.circ(0,-88,27,'#f0e7da'); l.circ(0,-88,20,'#ffd98a'); l.rect(-2,-108,4,40,'#f0e7da'); l.rect(-20,-90,40,4,'#f0e7da')
    x,y,w,h=WIN; l.glow(x,y,130,'#ffbf66',.5); l.rect(x-w/2-8,y-h/2-8,w+16,h+16,'#f5ede0'); l.grad(x-w/2,y-h/2,w,h,'#ffe6a6','#ffbd60')
    l.rect(x-22,y+h/2-26,44,5,'#9a5a2a')
    l.rect(30,36,68,152,'#f0e7da',r=5); l.grad(36,42,56,146,'#3f7fb5','#28527c'); l.rect(46,54,36,40,'#ffd98a',r=4); l.circ(82,122,5,'#f3d58a')
    l.ell(64,190,54,9,'#e8f0fa'); l.glow(-52,190,120,'#ffcf87',.5,.25)
def inner_(l):
    c=l.c; c.save(); c.arc(0,0,GR-6,0,7); c.clip(); l.grad(-GR,-GR,2*GR,2*GR,'#16285a','#7f9fce'); r=random.Random(2)
    for i in range(40): l.circ(r.uniform(-300,300),r.uniform(-310,20),r.choice([1,1.5,2.2]),'#ffffff',.3+.6*r.random())
    l.ell(-190,170,230,90,'#8fa9d2'); l.ell(210,180,240,100,'#8fa9d2')
    for a,b,h in((-235,150,190),(225,160,210),(-170,172,240),(178,176,250)): fir(l,a,b,h,'#25506a','#e6effa',int(a+300))
    l.ell(0,268,360,110,'#eaf1fa'); myhouse(l); l.ell(-150,232,120,20,'#ffffff',.9); l.ell(140,240,150,22,'#ffffff',.9); l.ell(0,300,330,70,'#dce7f5',.9)
    c.restore(); c.new_path()
def glass_(l):
    c=l.c; c.save(); c.arc(0,0,GR,0,7); g=C.RadialGradient(0,0,GR*.70,0,0,GR); g.add_color_stop_rgba(0,.7,.85,1,0); g.add_color_stop_rgba(.75,.62,.8,1,.10); g.add_color_stop_rgba(1,.85,.94,1,.5); c.set_source(g); c.fill(); c.restore()
    c.new_sub_path(); c.arc(0,0,GR-2,0,7); c.set_source_rgba(.9,.96,1,.75); c.set_line_width(4); c.stroke()
    c.new_sub_path(); c.arc(0,0,GR-34,PI*1.06,PI*1.42); c.set_source_rgba(1,1,1,.5); c.set_line_width(24); c.set_line_cap(1); c.stroke(); l.circ(-118,-256,11,'#ffffff',.6)
    c.new_sub_path(); c.arc(0,0,GR-24,PI*.10,PI*.30); c.set_source_rgba(1,.86,.6,.35); c.set_line_width(13); c.stroke()
    # Sockel
    l.ell(0,300,236,34,'#3b2114'); l.grad(-226,296,452,46,'#8c5634','#6a3d23'); l.ell(0,342,258,26,'#9a6240'); l.poly([(-258,342),(258,342),(292,500),(-292,500)],'#7a482b'); l.grad(-258,342,516,30,'#9a6240','#7a482b')
    for i in range(6): l.line([(-262-i*5,372+i*23),(262+i*5,366+i*23)],'#5a321c',2,.4)
    l.ell(0,500,292,22,'#5a321c'); l.rect(-176,366,352,116,'#6b4a17',r=12); l.grad(-170,370,340,106,'#f0cf7c','#c08f35'); l.line([(-170,371),(170,371)],'#fff0c0',3)
    for a in(-156,156): [l.circ(a,b,5,'#7d5a1e') for b in(384,462)]
    l.text('BITTE NICHT',0,414,42,'#3d2708','Poppins',1,1,'c'); l.text('SCHÜTTELN',0,462,46,'#3d2708','Poppins',1,1,'c')
@lru_cache(None)
def gs(k): return Spr(inner_ if k=='i' else glass_,-340,-340,680,900,(.45,1,2,4))
FK=[(random.Random(i).random()*math.tau,(random.Random(i+300).random()**.5)*(GR-22),random.Random(i+600).choice([2.4,3,4,5,6.5]),random.Random(i+900).uniform(.5,1.4)) for i in range(190)]
def globe(im,x,y,z,rot=0,t=0,sw_=0.,ph=0.,cr=0.,tp=0.,man=None,M=None,base=True,extra=None):
    """sw_: wie viel Schnee wirbelt (0..1), ph: Wirbelphase"""
    gs('i').put(im,x,y,z,rot,1,M); c,n=math.cos(rot)*z,math.sin(rot)*z; P=lambda a,b:(x+c*a-n*b,y+n*a+c*b)
    if man is not None:
        l=lay(); k=l.c; k.translate(x,y); k.rotate(rot); k.scale(z,z); wx,wy,ww,wh=WIN; k.rectangle(wx-ww/2,wy-wh/2,ww,wh); k.clip()
        X=wx+man; l.circ(X,wy-6,13,'#4a2a1c'); l.poly([(X-25,wy+40),(X-20,wy+14),(X,wy+5),(X+20,wy+14),(X+25,wy+40)],'#4a2a1c'); l.rect(wx-2.5,wy-wh/2,5,wh,'#f5ede0'); l.rect(wx-ww/2,wy-4,ww,5,'#f5ede0'); over(im,l.arr())
    for i,(a,r,s,v) in enumerate(FK[:int(190*max(.10,sw_))]):
        A=a+ph*v; R=r*(.86+.14*math.sin(ph*1.7+i)); gx,gy=R*math.cos(A),R*math.sin(A)*.96
        if sw_<.2: gy=(a/math.tau*520+t*26*v)%520-300; gx=math.sin(i*7.1)*190+12*math.sin(t+i)
        if gx*gx+gy*gy>(GR-20)**2: continue
        X,Y=P(gx,gy)
        if -20<X<W+20 and -20<Y<H+20: cv2.circle(im,(int(X*8),int(Y*8)),int(s*z*8*.9),(246,250,255) if M is None else (150,165,195),-1,cv2.LINE_AA,3)
    gs('g').put(im,x,y,z,rot,1,M)
    if cr or tp or extra:
        l=lay(); k=l.c; k.translate(x,y); k.rotate(rot); k.scale(z,z); cr and crack(l,GR,cr,4.5,.5); tp and tape(l,GR,tp); extra and extra(l); over(im,l.arr())
def grips(l):           # beide Haende halten die Kugel
    for s in(-1,1):
        sleeve(l,(s*1150,1900),(s*430,300),170); l.ell(s*372,120,86,140,dk(SKN,.66)); l.ell(s*372,118,82,136,SKN); l.ell(s*386,90,40,90,'#f8cfac',.35)
        for i,(u,v) in enumerate(((250,10),(232,76),(236,142),(258,204))): finger(l,(s*360,34+i*58),(s*u,v),54,1)
# ---------------------------------------------------------------- Zimmer
BK=['#b5483e','#3f7f8a','#d9a441','#5a6fa8','#7f9a55','#8a5a86','#d9774a','#e6d9bf','#39567d']
def books():
    r=random.Random(5); o=[]
    for s in range(4):
        x=112
        while x<940:
            w=r.randint(30,58); h=r.randint(128,184); 
            if r.random()<.9: o.append((x,402+s*222,w,h,r.choice(BK)))
            x+=w+r.choice([0,2,3])
    return o
BO=books(); SHB=[402+s*222 for s in range(4)]
def wall_(l):
    l.grad(0,0,W,1500,'#5a4a63','#7d5c5c'); l.rect(0,1260,W,660,'#4a2f22')
    for i in range(0,W,90): l.line([(i,0),(i,1260)],'#6d566c',3,.35)
    l.glow(540,420,1000,'#ffbf78',.34)
    l.rect(60,170,960,1100,'#3a2116',r=8); l.rect(92,196,896,1060,'#2a170f')
    for y in SHB: l.rect(84,y,912,24,'#8a5636'); l.rect(84,y+20,912,8,'#1a0e08',.7)
    l.rect(60,170,34,1100,'#7a4a2e'); l.rect(986,170,34,1100,'#6a3d25'); l.rect(44,150,992,32,'#8f5b3a',r=6)
def book(l,x,y,w,h,c,rot=0):    # x links, y unten
    k=l.c; k.save(); k.translate(x+w/2,y-h/2); k.rotate(rot); l.rect(-w/2,-h/2,w-2,h,c,r=3); l.rect(-w/2,-h/2,w*.22,h,'#000000',.16); l.rect(-w/2,-h*.34,w-2,h*.07,'#f2e2bc',.75); l.rect(-w/2,h*.24,w-2,h*.05,'#f2e2bc',.75); k.restore()
@lru_cache(None)
def wall(full): 
    def fn(l): wall_(l); [book(l,*b) for b in BO] if full else None
    l=L(W*2,H*2); l.c.scale(2,2); fn(l); return [(1,cv2.resize(l.rgb(),(W,H),interpolation=cv2.INTER_AREA)),(2,l.rgb())]
@lru_cache(None)
def tablebg():          # unscharfer Hintergrund mit Fenster, Tisch vorne
    l=lay(); l.grad(0,0,W,1200,'#4b3f57','#6d4f52'); l.rect(90,150,470,760,'#2a1c1c'); l.grad(116,176,418,708,'#16285a','#5d7cb0'); l.rect(316,176,18,708,'#2a1c1c'); l.ell(325,900,260,30,'#cfdcf0',.8)
    for i in range(16): l.circ(130+(i*97)%390,200+(i*151)%420,5,'#ffffff',.7)
    for a,b in((170,690),(250,720),(410,700),(480,730)): l.rect(a-26,b,60,190,'#2a3a5c'); l.rect(a-10,b+40,26,30,'#ffcf7a')
    l.rect(700,210,320,780,'#4a2c1e')
    for s in range(3):
        for i in range(7): l.rect(722+i*40,260+s*240+(i*37)%40,34,170-(i*37)%40,BK[(i*2+s)%9])
        l.rect(700,430+s*240,320,18,'#8a5636')
    l.glow(900,330,620,'#ffb765',.6); a=cv2.GaussianBlur(l.rgb(),(0,0),16)
    m=lay(); c=m.c; m.rect(0,1120,W,800,'#8a5535'); m.grad(0,1120,W,800,'#a5683f','#4a2817'); r=random.Random(1)
    for i in range(16): y=1130+i*i*3.3; m.line([(0,y),(W,y+r.uniform(-14,14))],'#6a3d22',2+i*.25,.5)
    m.line([(0,1121),(W,1121)],'#d09a68',5,.8); m.glow(540,1230,560,'#ffce8a',.35,.3); over(a,m.arr()); return pyr(a,1.0)[-1:]
def bgcam(x,y,z): return cam(tablebg(),540+(x-540)*.5,y,1+(z-1)*.45 if z>1 else 1)
@lru_cache(None)
def winframe():
    def fn(l):
        F='#efe6d8'; l.rect(-200,-200,1480,400,'#6a5360'); l.rect(-200,-200,280,2320,'#6a5360'); l.rect(1000,-200,280,2320,'#6a5360'); l.rect(-200,1150,1480,1000,'#6a5360')
        l.rect(56,150,40,1010,F); l.rect(984,150,40,1010,F); l.rect(56,150,968,40,F); l.rect(56,420,968,20,F); l.rect(96,190,8,960,'#a99c8c'); l.rect(96,182,888,8,'#a99c8c')
        l.rect(20,1130,1040,54,'#f7efe2',r=8); l.rect(20,1176,1040,18,'#9a8c7c'); l.glow(540,1700,900,'#ffb765',.25)
        for s,x in((1,-40),(-1,1120)):
            for i in range(6): X=x+s*i*26; l.poly([(X-16,90),(X+16,90),(X+18+s*6*i*.2,1230),(X-18+s*6*i*.2,1230)],'#b5483e' if i%2 else '#98382f')
        l.rect(-200,70,1480,26,'#3b2418',r=10)
    c=Spr(fn,-200,-200,1480,2320,(1,2)); 
    for k,a in c.v: a[int((440+200)*k):int((1130+200)*k),int((104+200)*k):int((984+200)*k)]=0; a[int((190+200)*k):int((420+200)*k),int((104+200)*k):int((984+200)*k)]=0
    return c
def winshot(im,z,x=540,y=640,ty=640): winframe().put(im,*tcam(x,y,z,ty),z)
def shake(t,q,a=16,d=6): return a*math.exp(-(t-q)*d)*math.sin((t-q)*80) if t>q else 0
# ================================================================ Szenen
def globe1():
    a=sw('hinter')-.1; wx,wy=WIN[:2]
    def f(t,d):
        x,y,z=path(t,[(0,0,60,1.12),(.1,0,40,1.0,1.6),(a-.1,wx,wy-6,3.9,2.1)]); im=bgcam(540+x,740,z)
        m=-95+190*ease((t-a-.5)/2.6) if t>a else None
        globe(im,540-x*z,690-y*z,z,0,t,.1,0,man=m); return im
    return f
def note():
    t0=T0('note'); q=sw('Sockel')-t0-.5; b=sl('Bitte') if 0 else after('Bitte',T0('note'))-t0
    tag=lambda l:(l.line([(236,318),(330,250),(372,196)],'#e9e2d8',5),l.c.save(),l.c.translate(330,120),l.c.rotate(.16),l.rect(-92,-60,190,120,'#000000',.3,r=12),l.rect(-98,-66,190,120,'#f6edd8',r=12),l.circ(-70,-40,9,'#5a4a3a'),l.text('Flohmarkt',0,-6,31,'#5a4a3a','Poppins',1,1,'c'),l.text('3 Euro',0,38,40,'#b3342a','Poppins',1,1,'c'),l.c.restore())
    def f(t,d):
        x,y,z=path(t,[(0,70,90,1.12),(.1,40,110,1.2,2.),(q-.3,0,424,2.35,1.5),(b,0,424,2.62,2.)]); im=bgcam(540+x,740+y*.4,z); globe(im,540-x*z,lerp(690,800,ease((t-q+.3)/1.5))-y*z,z,0,t,.1,0,extra=tag); 
        s=(t-b)/1.0
        if 0<s<1: l=lay(); X=lerp(60,1020,s); l.poly([(X-50,680),(X+30,680),(X-20,960),(X-100,960)],'#ffffff',.35*math.sin(s*PI)); over(im,l.arr())
        return im
    return f
def shk():
    t0=T0('shake')
    def f(t,d):
        k=ease(t/.35); u=t*17; im=bgcam(540,740,1.1); dx,dy=k*78*math.sin(u),k*26*math.cos(u*1.3)
        globe(im,540+dx,700+dy,.96,.20*k*math.sin(u+.5),t,lerp(.15,1,k),t*7,extra=grips); return im
    return f
def snow1():
    t0=T0('snow')
    def f(t,d):
        z=lerp(1.0,1.2,ease(t/d)); n=200*ease(t/1.5); im=outside(t+3,540,700,1.+.12*ease(t/d),700,sn=n,sp=1.1); winshot(im,z,540,700,700)
        sw_=1-.6*ease(t/3); globe(im,540+270*z,700+(1136-700-500*.40)*z,.40*z,0,t,sw_,12+6*(1-math.exp(-t*.8))); return im
    return f
def tilt():
    def f(t,d):
        r=.44*ease((t-.35)/1.7); im=bgcam(540,740,1.1); globe(im,540+40*r,700,.98,r,t,.16,0,extra=grips); return im
    return f
def falling(im,t,t_,cx,cy,z,rot,ty=740,only=False):      # Buecher kippen nacheinander heraus
    l=lay(); c=l.c; c.translate(540,ty); c.rotate(rot); c.scale(z,z); c.translate(-cx,-cy); r=random.Random(3)
    for i,(x,y,w,h,col) in enumerate(BO):
        q=t_+(940-x)/1100*1.25+r.random()*.45; u=t-q; v=r.uniform(-3,3); hx_=r.uniform(60,260)
        if u<0: book(l,x,y,w,h,col,.0 if u<-.15 else .05)
        elif u<1.6: book(l,x+hx_*u,y-60*u+1500*u*u,w,h,col,v*u)
    over(im,l.arr())
def shelf():
    t0=T0('shelf'); q=sw('rutschen')-t0-.45
    def f(t,d):
        r=.17+.05*ease(t/2); z=1.34; im=cam(wall(False),540,700,z,740,r); falling(im,t,q,540,700,z,r)
        l=lay(); k=ease((t-q-.25)/.3); c=l.c; c.translate(540,740); c.rotate(r*.35); c.translate(-540,-740); head(l,540,660+10*math.sin(t*2),1.18,look=(lerp(-.1,.95,k),lerp(.9,-.1,k)),brow=.2+.9*k,op=.75*k,wide=1+.3*k,rot=-.05*k,refl='#fff0c8'); over(im,l.arr())
        globe(im,540,1010,.44,.44,t,.2,0,extra=grips); return im
    return f
def lensring(im,x,y,R,rot=.8,hl=620):
    l=lay(); c=l.c; c.save(); c.translate(x,y); c.rotate(rot); l.rect(R,-34,90,68,'#8f6a2c',r=10); l.rect(R+70,-46,hl,92,'#3a1f14',r=44); l.rect(R+80,-36,hl-20,22,'#7a4a32',.8,r=11); c.restore()
    for w,co in((46,'#6b4a17'),(34,'#e3bb62'),(10,'#fff0c0')): c.new_sub_path(); c.arc(x,y,R+18,0,7); c.set_source_rgb(*hx(co)); c.set_line_width(w); c.stroke()
    c.new_sub_path(); c.arc(x,y,R*.86,PI*1.1,PI*1.4); c.set_source_rgba(1,1,1,.35); c.set_line_width(R*.06); c.set_line_cap(1); c.stroke(); over(im,l.arr())
def circmask(x,y,R): m=np.zeros((H,W),np.uint8); cv2.circle(m,(int(x*8),int(y*8)),int(R*8),255,-1,cv2.LINE_AA,3); return cv2.merge([m]*3)
def inlens(im,inn,x,y,R): m=circmask(x,y,R); return cv2.add(cv2.multiply(im,255-m,scale=1/255),cv2.multiply(inn,m,scale=1/255))
def lupe():
    wx,wy=WIN[:2]
    def f(t,d):
        k0=ease(t/2.2); z=lerp(1.,1.28,k0); X,Y=540-wx*.5*(z-1)*2,lerp(690,598,k0); im=bgcam(540,740,z); globe(im,X,Y,z,0,t,.1,0,man=0)
        tx,ty=X+wx*z,Y+wy*z; k=out(t/1.3); lx,ly=lerp(1250,tx,k),lerp(1350,ty,k); R=lerp(215,300,ease((t-1.)/1.2)); Z=z*lerp(2.3,4.,ease((t-1.)/1.4)); inn=np.zeros_like(im); inn[:]=(70,60,80)
        u,v=(lx-X)/z,(ly-Y)/z; globe(inn,lx-u*Z,ly-v*Z,Z,0,t,.1,0,man=0); im=inlens(im,inn,lx,ly,R); lensring(im,lx,ly,R); return im
    return f
def him(t,arm,look,brow,op=0,back=1.):       # der Mann hinter dem Fensterchen
    im=cam(wall(False),540,700,1.12); l=lay(); 
    for i in range(12): x,y,w,h,c=BO[i*5%len(BO)]; book(l,90+i*82,1160+(i*37)%40,w,h*.8,c,(-1)**i*(.5+.1*i))
    head(l,500,600,1.06,look=look,brow=brow,op=op,wide=1+.25*brow,refl='#fff0c8')
    l.rect(-20,1130,1120,800,'#8a5535'); l.grad(-20,1130,1120,300,'#a5683f','#6a3d22'); l.line([(0,1131),(W,1131)],'#d09a68',5); over(im,l.arr())
    globe(im,470,955,.37,.0,t,.12,0); l=lay()
    for s in((-1,1) if arm<=0 else (-1,)):
        sleeve(l,(470+s*300,1230),(470+s*170,1030),84); l.ell(470+s*138,990,36,52,SKN); [finger(l,(470+s*132,958+i*23),(470+s*92,952+i*25),22,1) for i in range(4)]
    if arm>0: openhand(l,lerp(700,800,arm),lerp(1200,800,arm),.92,1,.10*math.sin(t*2),600)
    over(im,l.arr()); return im
def man_():
    t0=T0('man'); a=sw('hebe')-t0-.15; b=after('hebt',T0('man')+3)-t0-.2; e=b+.55
    def f(t,d):
        k=ease((t-b)/.55); g=ease((t-e)/.35); im=him(t,k,(0,lerp(.9,-.25,g)),.15+.75*g,.0); z=lerp(1.,1.04,ease(t/3))+.08*ease((t-e)/1.); im=zoom(im,z,.5,.36)
        R=472; x,y=540,700; vg=np.zeros_like(im); vg[:]=(30,20,26); im=inlens(vg,im,x,y,R); l=lay(); c=l.c; g_=C.RadialGradient(x,y,R*.7,x,y,R); g_.add_color_stop_rgba(0,0,0,0,0); g_.add_color_stop_rgba(1,0,0,.02,.55); c.set_source(g_); c.arc(x,y,R,0,7); c.fill()
        l.rect(x-9,y-R,18,R*2,'#f5ede0',.0); over(im,l.arr()); lensring(im,x,y,R,.9 if 0 else 2.35)
        h=ease((t-a)/.6)
        if h>0: l=lay(); openhand(l,950,lerp(1900,1225,h),1.3,1,.06*math.sin(t*2)-.05,700,False); over(im,l.arr())
        return im
    return f
@lru_cache(None)
def floor():
    l=lay(); l.grad(0,0,W,H,'#9a6340','#5a3320'); r=random.Random(6)
    for i in range(13):
        y=i*150; l.line([(0,y),(W,y)],'#4a2817',6,.8); l.line([(0,y+5),(W,y+5)],'#c08a5c',2,.5); x=r.randint(100,900); l.line([(x,y),(x,y+150)],'#4a2817',5,.8)
        for j in range(5): a=y+20+j*26; l.line([(0,a),(W,a+r.uniform(-8,8))],'#7a4a2c',2,.35)
    l.ell(540,1010,640,250,'#7f3434',.95); l.ell(540,1010,600,226,'#a5483e'); l.ell(540,1010,520,186,'#e0b56a'); l.ell(540,1010,500,176,'#8a3a36'); l.glow(300,500,1000,'#ffcf8a',.35)
    for i,(x,y) in enumerate(((120,300),(930,420),(160,1500),(900,1380),(960,820),(90,820))): book(l,x,y,70,190,BK[i],.6+i*1.1)
    return [(1,l.rgb())]
def fall():
    t0=T0('fall'); q=sw('fallen,')-t0+.15; c_=sw('plötzlich',)-t0-.1 if 0 else after('plötzlich',T0('fall'))-t0-.05
    def f(t,d):
        s=shake(t,q,42,1.6); dx,dy=s,s*.7*math.sin(t*61); zk=ease((t-c_+.3)/1.3); z=1+.55*zk
        im=cam(floor(),540,760,1.12*(1+.35*(z-1)),740,0.004*s,dx,dy); u=min(1,t/q); 
        if t<q: y,r,k=lerp(-500,760,u**2),lerp(1.9,-.34,u),lerp(1.25,.86,u)
        else: b=t-q; y=760-120*abs(math.sin(b*6.5))*math.exp(-b*3.2); r=-.34+.25*math.sin(b*7)*math.exp(-b*2.2); k=.86
        l=lay(); l.ell(560+dx,1120,330*min(1,u+.1),60,'#1a0c08',.5*u); over(im,l.arr()) if z<1.05 else 0
        globe(im,540+dx-30*(z-1),y-190*zk+dy,k*z,r,t,min(1,.3+u),t*6*(1 if t<q+1 else 1),cr=ease((t-c_)/.75)*1. if t>c_ else 0)
        if q<t<q+1.8:
            for i in range(26): g=t-q-.1-(i%7)*.1; g>0 and cv2.circle(im,(int((i*173)%W),int(60+(i*57)%300+700*g*g)),3+i%4,(222,206,190),-1,cv2.LINE_AA)
        if 0<t-q<.12: im=cv2.convertScaleAbs(im,alpha=1.35)
        return im
    return f
def skyc():
    t0=T0('sky'); q=sw('derselbe')-t0-.1
    def f(t,d):
        x,y,z=path(t,[(0,540,700,1.0),(.3,540,620,1.18,1.4),(q-.3,540,520,1.02,1.1)]); k=ease((t-q)/1.5)
        im=outside(t+9,x,y,z,lerp(700,700,1),dx=shake(t,q,10,3),cr=.999*k if k<1 else 1,sn=130)
        fz=1+5*ease((t-q+.95)/.9)**2
        if fz<5.5: winshot(im,fz*(1+.04*t),540,640,700)
        if 0<t-q<1.5: 
            g=.16*math.sin((t-q)*40)*math.exp(-(t-q)*2); im=cv2.convertScaleAbs(im,alpha=1+max(0,g)*2)
        return im
    return f
def tapes():
    t0=T0('tape'); q=sw('klebe')-t0-.1
    def f(t,d):
        k=ease((t-q)/1.9); z=1.27+.03*t/d; j=3*math.sin(t*37)*(1-.3*k); im=bgcam(540,740,1.3); k=max(k,.0)
        def ex(l):
            c=l.c; c.save(); c.rotate(.035); e=(-.98+1.96*k)*GR
            if k<1:     # Rolle und Finger fuehren das Band
                rx=e+120; l.poly([(e,-.28*GR),(rx,-.28*GR-60),(rx,.12*GR-60),(e,.12*GR)],'#ecd09a',.8); l.circ(rx+40,-86,104,'#8d6d38'); l.circ(rx+40,-86,98,'#d9b878'); l.circ(rx+40,-86,58,'#8a6a42'); l.circ(rx+40,-86,50,'#4b3a46')
            c.restore(); u=e if k<1 else .98*GR+360*ease((t-q-1.95)/.5)
            jx=j/1.4; sleeve(l,(u+760,1500),(u+190,300),150); l.ell(u+140,160,92,110,dk(SKN,.66)); l.ell(u+140,158,88,106,SKN)
            for i,(a,b) in enumerate(((-26,-8),(-6,44),(16,92),(48,138))): finger(l,(u+120+i*6,92+i*40),(u+a+jx,b),52,1)
        globe(im,540+j,598,z,0,t,.12,0,cr=1,tp=k,extra=ex); return im
    return f
def skytape():
    t0=T0('skytape'); q=sw('legt')-t0-.15
    def f(t,d):
        k=ease((t-q)/1.9); x,y,z=path(t,[(0,540,560,1.0),(.1,540,640,1.0,1.),(d-2.2,540,660,1.10,2.2)]); im=outside(t+15,x,y,z,700,cr=1,tp=.999*k if k<1 else 1,sn=120,dx=shake(t,q+1.9,9,4))
        return im
    return f
def closet():
    t0=T0('closet'); q=sl('Schrank') if 0 else after('Schrank',T0('closet'))-t0-.3
    l=lay(); l.rect(0,0,W,H,'#5a4450'); l.rect(80,120,920,1700,'#4a2c1e',r=10); l.grad(120,160,840,1620,'#2c1a14','#1c100c'); 
    for y in(560,1180,1700): l.rect(120,y,840,26,'#7a4a2e'); l.rect(120,y+26,840,16,'#000000',.35)
    for i,c in enumerate(('#7fa0a8','#d9a441','#b5483e','#e6d9bf')): l.rect(170,500-i*62,330,56,c,r=18); l.rect(170,520-i*62,330,8,dk(c,.7),.7)
    l.rect(560,380,330,180,'#a5683f',r=8); l.rect(560,440,330,12,'#e0c090'); l.rect(160,1440,260,260,'#5a6fa8',r=10); l.rect(480,1500,400,200,'#7f9a55',r=12); l.glow(540,800,700,'#ffcf8a',.25); B0=l.rgb()
    def dr(l,s,k):  # Tuer: k 0 offen .. 1 zu
        xh=80 if s<0 else 1000; w=462*math.sin(k*PI/2); e=xh-s*w; o=90*(1-k); p=[(xh,120),(e,120-o),(e,1820+o),(xh,1820)]; l.poly(p,'#8a5636'); l.line(p+[p[0]],'#4a2c1e',6)
        if w>60:
            for a,b in((.06,.44),(.52,.94)): X1,X2=xh-s*w*.14,xh-s*w*.84; y0,y1=120+1700*a,120+1700*b; l.poly([(X1,y0),(X2,y0-o*.7),(X2,y1+o*.7),(X1,y1)],'#a06a45'); l.line([(X1,y0),(X2,y0-o*.7),(X2,y1+o*.7)],'#5e3823',5)
            l.circ(xh-s*w*.93,860,17,'#e3bb62')
    def f(t,d):
        im=B0.copy(); k=ease((t-q)/.75); y=lerp(300,1180-500*.84,out(t/.9)) if 0 else 1180-510*.9
        globe(im,540+lerp(260,0,out(t/.7)),y,.9,0,t,.12,0,cr=1,tp=1)
        if k<1: im=cv2.convertScaleAbs(im,alpha=1-.45*k)
        l=lay(); dr(l,-1,max(.04,k)); dr(l,1,max(.04,k))
        if t>q+.85:    # Schluessel dreht sich
            r=1.57*ease((t-q-1.)/.3); c=l.c; l.rect(562,920,44,72,'#c9a04a',r=10); c.save(); c.translate(584,950); c.rotate(r); l.rect(-7,-6,14,80,'#f0d488',r=6); l.circ(0,96,32,'#f0d488'); l.circ(0,96,17,'#8a5636'); c.restore()
        over(im,l.arr()); return zoom(im,1.02+.12*ease(t/d)+.0,.5,.42,shake(t,q+.72,14,8))
    return f
@lru_cache(None)
def beyond():           # hinter dem Himmel: das riesige Zimmer, unscharf
    a=cam(wall(True),540,700,1.5); a=cv2.GaussianBlur(a,(0,0),22); return cv2.convertScaleAbs(a,alpha=.78)
GM=gm(.90,.86,.93,.9)
def giant(look,brow,smile,op,blink,rise=1.,sc=2.08,hands=0.,dx=0,rot=0):
    def face(im,X,Y,z):
        l=lay(); c=l.c; c.translate(X+dx,Y); c.scale(z,z); yy=lerp(1500,605,rise); l.glow(540,yy,760,'#ffce8a',.35); head(l,540,yy,sc,look,smile,brow,op,blink,True,1.12,rot,refl='#cfe4ff')
        if hands>0:
            for s in(-1,1):
                X0=540+s*lerp(800,485,hands); sleeve(l,(X0+s*260,1300),(X0+s*80,900),260); l.ell(X0+s*40,690,130,230,dk(SKN,.64)); l.ell(X0+s*40,688,124,224,SKN)
                for i in range(4): finger(l,(X0+s*20,540+i*96),(X0-s*(120-14*abs(i-1.4)),520+i*100),88,1)
        over(im,gradeA(l.arr(),GM))
    return face
def face_():
    t0=T0('face'); q=sw('dunkel,')-t0-.35; r=sw('erscheint')-t0-.5; b=sl('Gesicht') if 0 else after('Gesicht',T0('face'))-t0
    def f(t,d):
        dark=ease((t-q)/.9); up=ease((t-r)/2.0); br=1-.62*dark+.50*ease((t-r)/1.6); x,y,z=path(t,[(0,540,760,1.25),(.1,540,700,1.0,2.6),(b+.1,540,720,1.1,1.6)])
        im=outside(t+20,x,y,z,720,cr=1,tp=1,tpa=1-.45*up,low=135*up,up_=95*up,sn=110,bright=br,tint=(beyond(),.9*up),face=giant((.0,.55),.2,0,0,0 if not(b+.3<t<b+.45) else 1,up) if t>r else None,dx=3*math.sin(t*33)*up*(1-ease((t-b)/.5)))
        fz=1+5*ease((t-1.2)/1.1)**2
        if fz<5.5: winshot(im,fz,540,640,700)
        return im
    return f
def mine():
    t0=T0('mine'); q=sw('Dabei')-t0-.15; n=after('nicht',T0('mine'))-t0
    def f(t,d):
        x,y,z=path(t,[(0,540,700,1.55),(.1,540,700,1.75,1.5),(q-.1,540,740,1.05,.9)]); im=outside(t+26,x,y,z,690,cr=1,tp=1,tpa=.5,low=135,up_=95,sn=110,bright=.88,tint=(beyond(),.9),face=giant((.25*math.sin(t*1.1),.6),.25,0,0,1 if 1.1<t<1.22 else 0))
        h=out((t-q)/.7)
        if t>q:
            l=lay(); s=8*math.sin(t*30)*.5; cuphand(l,300+s,lerp(1900,1085,h),.95,1); cuphand(l,780-s,lerp(1900,1085,h),.95,-1); over(im,l.arr())
        return im
    return f
def last():
    t0=T0('last'); q=sw('liest')-t0-.3; w=ls(len(LN)-1)-t0; e=w+next(x[2] for x in T['words'][::-1] if x[0].startswith('schütteln'))-t0-w+.1
    def f(t,d):
        h=out((t-.35)/.8); rd=ease((t-q)/.5); g=ease((t-e)/.45); lk=(lerp(0,.55*math.sin((t-q)*3.2),rd),lerp(.5,.95,rd)); lk=(lk[0]*(1-g),lerp(lk[1],.1,g)); sh=ease((t-e-.55)/.25); u=(t-e-.55)*19
        dx,dy=sh*70*math.sin(u),sh*30*math.cos(u*1.27); op=.35*max(0,math.sin((t-w)*13)) if w<t<e else 0
        x,y,z=path(t,[(0,540,720,1.06),(q,540,720,1.16,2.6),(e-.1,540,700,1.34,.5)])
        im=outside(t+31,x,y,z,710,cr=1,tp=1,tpa=.5,low=135,up_=95,sn=110+90*sh,wind=30+0*sh,sp=1,bright=.9,tint=(beyond(),.9),face=giant(lk,.2+.7*g,g,op,0,1,2.08,h,rot=.03*g))
        if sh>0:
            r=sh*.055*math.sin(u+.5); M=np.float32([[math.cos(r)*1.1,-math.sin(r),540-540*1.1*math.cos(r)+740*math.sin(r)+dx],[math.sin(r),math.cos(r)*1.1,740-740*1.1*math.cos(r)-540*math.sin(r)+dy]]); im=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            for i in range(int(330*sh)):
                a=i*2.399+u*.33*(.6+(i%7)*.12); R=60+((i*67)%1050); cv2.circle(im,(int((540+R*math.cos(a)+dx)*8),int((760+R*1.25*math.sin(a)+dy)*8)),(4+i%9)*8,(244,248,255),-1,cv2.LINE_AA,3)
            if t>d-.45: im=cv2.convertScaleAbs(im,alpha=max(0,1-(t-d+.45)/.4))
        return im
    return f
SC=dict(globe=globe1,note=note,shake=shk,snow=snow1,tilt=tilt,shelf=shelf,lupe=lupe,man=man_,fall=fall,sky=skyc,tape=tapes,skytape=skytape,closet=closet,face=face_,mine=mine,last=last)
