from more import *
from functools import lru_cache
ENDC=('Hast du es gesehen?','Schau nochmal ins Küchenfenster')
SS=2
def lerp(a,b,k): return a+(b-a)*k
def path(t,keys):       # keys: (Zeit, x, y, Zoom, Dauer)
    x,y,z=keys[0][1:4]
    for q,a,b,c,du in keys[1:]: k=ease((t-q)/du); x,y,z=lerp(x,a,k),lerp(y,b,k),z*(c/z)**k
    return x,y,z
def pyr(l):
    im=l.rgb() if hasattr(l,'rgb') else l
    return [(1,cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA)),(SS,im)]
def cam(P,cx,cy,z,ty=740,dx=0,dy=0):
    s,im=next((q for q in P if q[0]>=z*.95),P[-1]); k=z/s
    return cv2.warpAffine(im,np.float32([[k,0,540-k*cx*s+dx],[0,k,ty-k*cy*s+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def view(l,x,y,z,ty=740,dx=0,dy=0): c=l.c; c.translate(540+dx,ty+dy); c.scale(z,z); c.translate(-x,-y)
def idx(n): return [l[0] for l in LN].index(n)
def sl(n): return [w[1] for w in T['words'] if w[0].startswith(n)][-1]
def gm(r,g,b,sat=.35):
    lu=np.array([.3,.59,.11]); M=sat*np.eye(3)+(1-sat)*np.stack([lu]*3); return (np.diag([r,g,b])@M).astype(np.float32)
NIGHT=gm(.36,.46,.68,.55)
def grade(im,M): return cv2.transform(im,M)
def gradeA(a,M):
    F=np.eye(4,dtype=np.float32); F[:3,:3]=M[::-1,::-1]; return cv2.transform(a,F)
def put(im,fn,M=None,al=1.):
    l=lay(); fn(l); a=l.arr(); over(im,gradeA(a,M) if M is not None else a,0,0,al); return im
def big(): l=L(W*SS,H*SS); l.c.scale(SS,SS); return l
dk=lambda h,k:'#%02x%02x%02x'%tuple(int(min(255,255*v*k)) for v in hx(h))
# ---------------------------------------------------------------- Karte in der App
ROOMS=dict(flur=(500,560,140,570,'#dfe6ec',''),wohn=(170,560,318,200,'#ffe2b0','Wohnzimmer'),mia=(170,772,318,160,'#ffd0d8','Mia'),bad=(170,944,318,186,'#c4e8ee','Bad'),kueche=(652,560,258,250,'#cfe9c6','Küche'),eltern=(652,822,258,308,'#ddd3f2','Eltern'))
NEW=(420,352,300,196)
ORDER=['flur','wohn','kueche','mia','eltern','bad']
def furn(l,n,c):
    r=lambda x,y,w,h,q=8:(l.rect(x,y,w,h,c,.32,r=q))
    if n=='wohn': r(190,575,130,46); r(190,705,120,40); r(400,640,60,60,30)
    if n=='mia': r(186,860,120,56); r(400,786,72,40)
    if n=='bad': r(186,1070,140,46,22); r(420,1066,50,50,25)
    if n=='kueche': r(672,574,220,36); r(740,690,84,84,42)
    if n=='eltern': r(770,900,124,170); r(668,1086,90,32)
def path_lines(l,x,y,w,h):
    p=[]; yy=y+26; s=0
    while yy<y+h-14: p+=[(x+20,yy),(x+w-20,yy)] if s==0 else [(x+w-20,yy),(x+20,yy)]; yy+=26; s=1-s
    l.line(p,'#ffffff',5,.75)
def roomdraw(l,n,k):
    if k<=0: return
    x,y,w,h,c,tx=ROOMS[n]; s=out(k); l.c.save(); l.c.translate(x+w/2,y+h/2); l.c.scale(s,s); l.c.translate(-x-w/2,-y-h/2)
    l.rect(x-5,y-5,w+10,h+10,'#5b6d7c',r=8); l.rect(x,y,w,h,c,r=5); path_lines(l,x,y,w,h); furn(l,n,dk(c,.5))
    if tx: l.text(tx,x+w/2,y+h/2+(16 if n!='eltern' else -60),40 if n!='wohn' else 42,'#2b3a46','Poppins',1,1,'c')
    l.c.restore()
def doors(l):
    for x,y in((488,640),(488,832),(488,1010),(638,660),(638,950)): l.rect(x,y,16,66,'#dfe6ec')
def newroom(l,k,t=0,mine=0.):
    if k<=0: return
    x,y,w,h=NEW; s=1+(1-out(k))*.5; p=.5+.5*math.sin(t*5); l.c.save(); l.c.translate(x+w/2,y+h/2); l.c.scale(s,s); l.c.translate(-x-w/2,-y-h/2); a=min(1,k*2)
    l.glow(x+w/2,y+h/2,300,'#ff4a3a',.35*a*(1-mine)*(.6+.4*p)); l.rect(x-6,y-6,w+12,h+12,'#d8382c' if mine<.5 else '#2f6fa8',a,r=8); l.rect(x,y,w,h,'#ffc9c0',a,r=5)
    if mine>0: l.rect(x,y,w,h,'#bfdcf2',mine,r=5); l.rect(x+16,y+14,70,110,'#2f5f86',.35*mine,r=8); l.rect(x+w-110,y+14,94,44,'#2f5f86',.35*mine,r=6); l.rect(x+w-60,y+h-80,40,64,'#2f5f86',.35*mine,r=6)
    if mine<1:
        c=l.c; c.save(); c.rectangle(x,y,w,h); c.clip()
        for i in range(14): l.line([(x-200+i*40,y+h),(x+i*40,y)],'#e8776a',4,.35*a*(1-mine))
        c.restore(); l.text('?',x+w/2,y+142,130,'#c22c22','Poppins',1,a*(1-mine),'c')
    l.c.restore()
def disc(l,x,y,s=1): l.circ(x+2,y+4,21*s,'#000000',.3); l.circ(x,y,21*s,'#ffffff'); l.circ(x,y,17*s,'#28343e'); l.circ(x,y,7*s,'#4fc3ff')
@lru_cache(None)
def phone(day):
    l=big(); l.grad(0,0,W,H,'#33485a','#141d26'); l.glow(200,300,700,'#ffcf8a',.35); l.glow(950,1500,700,'#4f86a8',.35)
    l.rect(96,120,900,1960,'#000000',.4,r=90); l.rect(84,104,912,1960,'#15191e',r=88); l.rect(104,124,872,1960,'#f3f6f9',r=70)
    l.rect(450,146,180,30,'#15191e',r=15); l.text('Krümel',160,262,58,'#1d2a34'); l.text(day,920-l.c.text_extents('x')[4],262,44,'#ffffff',a=0)
    l.c.select_font_face('Poppins',0,1); l.c.set_font_size(40); w=l.c.text_extents(day)[4]; l.rect(920-w-44,214,w+44,66,'#2f78b4',r=33); l.text(day,920-w-22,262,40,'#ffffff')
    l.rect(140,318,800,850,'#e3e9ef',r=30)
    for i in range(1,16): l.line([(140+i*50,322),(140+i*50,1164)],'#cdd7e0',2,.6)
    for i in range(1,17): l.line([(144,318+i*50),(936,318+i*50)],'#cdd7e0',2,.6)
    for i,c in enumerate(('#4fa3dc','#dfe5ea','#dfe5ea')): l.rect(140+i*272,1530,256,130,c,r=36)
    l.text('Start',268,1614,46,'#ffffff','Poppins',1,1,'c'); l.text('Pause',540,1614,46,'#5b6b78','Poppins',1,1,'c'); l.text('Laden',812,1614,46,'#5b6b78','Poppins',1,1,'c')
    return pyr(l)
def dotdraw(l,x,y,t,k=1.):
    p=(t*1.1)%1; l.circ(x,y,(18+50*p)*k,'#e2261a',.45*(1-p)); l.circ(x,y,27*k,'#ffffff'); l.circ(x,y,20*k,'#e2261a')
def tag(l,x,y,tx,k,col='#c22c22',size=36):
    if k<=0: return
    l.c.select_font_face('Poppins',0,1); l.c.set_font_size(size); w=l.c.text_extents(tx)[4]+48; s=out(k); l.c.save(); l.c.translate(x,y); l.c.scale(s,s)
    l.poly([(-14,-2),(14,-2),(0,-22)],col); l.rect(-w/2,-4,w,size*1.75,col,r=18); l.text(tx,0,size*1.16,size,'#ffffff','Poppins',1,1,'c'); l.c.restore()
def mapim(day,x,y,z,fn,ty=740,dx=0,dy=0):
    im=cam(phone(day),x,y,z,ty,dx,dy); put(im,lambda l:(view(l,x,y,z,ty,dx,dy),fn(l))); return im
def allrooms(l):
    for n in ORDER: roomdraw(l,n,1)
    doors(l)
def map_():
    q=sw('Montag')-.1; z_=sl('Zimmer') if 0 else next(w[1] for w in T['words'] if w[0]=='Zimmer')-.25
    way=[(570,1090),(570,700),(330,700),(330,600),(570,620),(780,640),(780,760),(570,850),(330,850),(570,900),(780,960),(570,1040),(330,1040),(570,1000),(570,600)]
    def f(t,d):
        u=min(1,t/(z_-.2))*(len(way)-1.001); i=int(u); a,b=way[i],way[i+1]; v=ease(u-i); rx,ry=lerp(a[0],b[0],v),lerp(a[1],b[1],v); st=.35
        x,y,z=path(t,[(0,540,800,1.22),(.1,540,740,1.02,z_*.8),(z_,570,470,2.0,1.1)])
        def g(l):
            for j,n in enumerate(ORDER): roomdraw(l,n,(t+.45-j*st)/.35)
            if t>2: doors(l)
            newroom(l,(t-z_)/.3,t); disc(l,rx,ry)
        s=10*math.exp(-(t-z_)*6)*math.sin(t*80) if t>z_ else 0
        return mapim('Montag',x,y,z,g,740,s)
    return f
def dot():
    t0=T0('dot'); q=sw('roter')-t0-.1; r=sl('Unbekanntes')-t0-.1
    def f(t,d):
        x,y,z=path(t,[(0,540,740,1.05),(.1,570,470,2.1,q+.3),(r,570,480,2.35,1.4)])
        def g(l):
            allrooms(l); newroom(l,1,t)
            k=(t-q)/.25
            if k>0: dotdraw(l,570,452,t,1+1.6*max(0,1-k)); 
            tag(l,570,494,'Unbekanntes Hindernis',(t-r)/.25,size=27)
        return grade(mapim('Dienstag',x,y,z,g),gm(1-.12,.9,.96,.92))
    return f
def along(ps,u):
    L_=[math.dist(a,b) for a,b in zip(ps,ps[1:])]; s=u*sum(L_)
    for (a,b),q in zip(zip(ps,ps[1:]),L_):
        if s<=q: return lerp(a[0],b[0],s/q),lerp(a[1],b[1],s/q)
        s-=q
    return ps[-1]
def trail(l,ps,u):
    for i in range(int(u*46)):
        X,Y=along(ps,i/46); l.circ(X,Y,6,'#e2261a',.55)
def move():
    t0=T0('move'); a=sw('bewegt')-t0; b=sw('Küche,')-t0+.25; w=[(570,452),(570,690),(780,690),(790,660)]
    me=(790,650)
    def f(t,d):
        u=ease((t-a)/(b-a)); X,Y=along(w,u); x,y,z=path(t,[(0,570,480,1.9),(a,590,640,1.75,1.5),(b-.9,740,660,2.1,1.2)])
        def g(l):
            allrooms(l); newroom(l,1,t); trail(l,w,u); 
            if u<.98: l.circ(me[0],me[1],25,'#ffffff'); l.circ(me[0],me[1],18,'#2f8fe0'); tag(l,me[0],me[1]+32,'Dein Handy',1,'#2f78b4',26)
            dotdraw(l,X,Y,t)
        return grade(mapim('Mittwoch',x,y,z,g),gm(.8,.84,.95,.9))
    return f
def race():
    t0=T0('race'); a=sw('rennt')-t0-.3; b=sl('mitten')-t0+.5; w=[(790,660),(570,690),(570,452)]
    def f(t,d):
        u=ease((t-a)/(b-a)); X,Y=along(w,u); x,y,z=path(t,[(0,760,670,2.0),(a,600,600,1.8,b-a),(b,570,460,2.7,2.6)]); sh=5 if t<b+.3 else 2
        def g(l): allrooms(l); newroom(l,1,t); trail(l,w,u); dotdraw(l,X,Y,t)
        im=mapim('Mittwoch',x,y,z,g,740,sh*math.sin(t*37),sh*math.sin(t*29)); k=ease((t-b)/1.2); return grade(im,gm(.8+.1*k,.8-.12*k,.92-.2*k,.9))
    return f
def mine():
    t0=T0('mine'); a=[w[1] for w in T['words'] if w[0]=='mein'][-1]-t0-.1; b=ls(idx('mine')+1)-t0
    def f(t,d):
        m=ease((t-a)/.7); x,y,z=path(t,[(0,570,460,2.2),(b,570,455,2.9,1.6)]); r=(t-b-.2)/.25
        def g(l):
            allrooms(l); newroom(l,1,t,m); l.text('Mein Zimmer',570,390,38,'#1d3f5e','Poppins',1,ease((t-a-.3)/.4),'c'); dotdraw(l,570,462,t); tag(l,570,500,'Ich',r,'#c22c22',30)
        return grade(mapim('Mittwoch',x,y,z,g),gm(.82,.84,.95,.9))
    return f
# ---------------------------------------------------------------- Kruemel, der Roboter (Breite 400)
def robot(l,x,y,s,t=0,eye='#4fc3ff',look=0,txt=None,blink=True):
    c=l.c; c.save(); c.translate(x,y); c.scale(s,s)
    l.ell(0,12,214,26,'#000000',.4)
    for q in(-1,1): l.rect(q*120-26,-22,52,30,'#14181c',r=10)
    for i in range(9): a=i*.7+t*14; l.line([(-150,4),(-150+70*math.cos(a),4+12*math.sin(a))],'#e8b23c',4)
    c.move_to(-200,-78); c.line_to(-200,-26); c.curve_to(-190,8,190,8,200,-26); c.line_to(200,-78); c.close_path(); g=C.LinearGradient(-200,0,200,0)
    for q,k in((0,'#9fb0bd'),(.3,'#f2f6f9'),(.7,'#dbe4ea'),(1,'#8495a3')): g.add_color_stop_rgb(q,*hx(k))
    c.set_source(g); c.fill(); l.ell(0,-78,200,40,'#f7fafc'); l.ell(0,-80,176,32,'#dfe8ee'); l.ell(0,-92,62,16,'#28343e'); l.rect(-62,-122,124,30,'#28343e'); l.ell(0,-122,62,16,'#3d4c58')
    c.move_to(-128,-46); c.curve_to(-60,-32,60,-32,128,-46); c.line_to(124,-10); c.curve_to(60,2,-60,2,-124,-10); c.close_path(); l.fill('#10171d')
    if txt: l.text(txt,0,-9,23,eye,'Poppins',1,1,'c')
    else:
        b=.12 if blink and (t%2.7)<.13 else 1
        for q in(-1,1): l.glow(q*44+look*16,-22,34,eye,.8); l.ell(q*44+look*16,-22,13,11*b,eye)
    c.restore()
def brick(l,x,y,r,c='#e23b32',s=1):
    l.c.save(); l.c.translate(x,y); l.c.rotate(r); l.c.scale(s,s); l.rect(-44,-26,88,52,c,r=5); l.rect(-44,12,88,14,dk(c,.7),r=5)
    for q in(-24,24): l.rect(q-14,-40,28,16,dk(c,.92),r=5)
    l.c.restore()
def sock(l,x,y,r,s=1):
    l.c.save(); l.c.translate(x,y); l.c.rotate(r); l.c.scale(s,s); c=l.c; c.move_to(-30,-70); c.line_to(20,-70); c.line_to(22,-10); c.curve_to(70,0,90,40,50,46); c.line_to(-14,46); c.curve_to(-40,40,-32,0,-30,-70); l.fill('#5a8f5e')
    for i in range(3): l.rect(-30,-64+i*20,51,9,'#f3e6c0')
    l.c.restore()
def cube(l,x,y,r,s=1): l.c.save(); l.c.translate(x,y); l.c.rotate(r); l.c.scale(s,s); l.rect(-34,-34,68,68,'#f0b93a',r=8); l.rect(-25,-25,50,50,'#f8dc8e',r=5); l.text('A',0,20,52,'#b0482e','Poppins',1,1,'c'); l.c.restore()
@lru_cache(None)
def living():
    l=big(); l.grad(0,0,W,1010,'#f0d9b8','#e3c39a')
    for i in range(14): l.rect(i*80,0,3,980,'#d2ad82',.5)
    l.rect(600,140,380,470,'#ffffff',r=8); l.grad(622,162,336,426,'#8cc8ec','#e2f3fb'); l.ell(720,560,150,70,'#8ab873'); l.ell(900,575,130,80,'#6fa35d'); l.rect(784,162,12,426,'#ffffff'); l.rect(622,370,336,10,'#ffffff'); l.rect(585,600,410,24,'#efe3d2')
    for x in(560,966):
        for i in range(4): l.rect(x+i*14,110,16,620,'#3f7f86' if i%2 else '#4d949b')
    l.rect(530,96,530,18,'#6a4a35',r=9)
    l.rect(120,200,150,190,'#6a4a35'); l.rect(132,212,126,166,'#dce9ea'); l.poly([(132,378),(180,280),(215,330),(240,290),(258,378)],'#7a9f97'); l.rect(310,250,120,120,'#6a4a35'); l.rect(320,260,100,100,'#f3e3c4'); l.circ(370,310,30,'#d97a5a')
    l.rect(0,975,W,36,'#fbf3e6'); l.grad(0,1010,W,910,'#c08a56','#7f5230')
    for i in range(1,12): yy=1010+7*i*i; l.line([(0,yy),(W,yy)],'#8f6038',3,.6)
    for i in range(30): l.line([(i*97%1080,1010+7*(i%11)**2),(i*97%1080,1010+7*(i%11+1)**2)],'#8f6038',3,.6)
    l.rect(30,690,520,190,'#c9564a',r=50); l.rect(0,800,600,190,'#d9665a',r=40); l.line([(300,810),(300,985)],'#a8433a',5); l.rect(20,975,30,45,'#4b3428'); l.rect(550,975,30,45,'#4b3428'); l.rect(80,720,130,120,'#f1cf74',r=24); l.rect(380,725,120,115,'#4d949b',r=24)
    l.rect(860,820,120,170,'#e8e0d2',r=16); l.rect(850,808,140,26,'#cfc4b0',r=10)
    for i in range(9): a=-2.7+i*.27; l.c.save(); l.c.translate(920,810); l.c.rotate(a+math.pi/2); l.ell(0,-120,24,100,'#4f8f56' if i%2 else '#3d7746'); l.c.restore()
    l.ell(540,1290,620,150,'#3f7f86',.95); l.ell(540,1286,560,128,'#5fa1a5'); l.ell(540,1284,440,94,'#3f7f86',.55)
    l.glow(780,1150,700,'#fff2c8',.35,.45); return pyr(l)
def robot_():
    P=living(); t0=T0('robot'); q=sw('räumt')-t0-.2; e=sl('nicht') if 0 else sw('hierhergehört')-t0+.3
    its=[(470,1165,brick,.2),(690,1185,sock,-.2),(890,1165,cube,.15)]
    def f(t,d):
        rx=lerp(-60,800,ease((t+.55)/(e+1.1))); x,y,z=path(t,[(0,430,900,1.55),(.1,640,880,1.3,d)]); im=cam(P,x,y,z,760)
        def g(l):
            view(l,x,y,z,760); r=random.Random(3)
            for i in range(60):
                X,Y=120+r.random()*900,1125+r.random()*110
                if X>rx+140: l.circ(X,Y,2+4*r.random(),r.choice(['#e8c07a','#f3dca8','#6e4a2e']))
            for X,Y,fn,ro in its:
                k=min(1,max(0,(rx+330-X)/170))
                if k<1: fn(l,lerp(X,rx+150,k**2),Y-60*math.sin(k*3.1)+20*k,ro+5*k*k,**({'s':1.25*(1-.85*k**2)}))
            if t>.1: 
                for i in range(6): u=(t*2+i/6)%1; l.line([(rx+190+90*(1-u),1190-30+i*12),(rx+190+90*(1-u)+34,1190-30+i*12)],'#ffffff',4,.6*u)
            robot(l,rx,1200+3*math.sin(t*22),.95,t,look=1)
        return put(im,g)
    return f
# ---------------------------------------------------------------- Flur, am Ende nur eine Wand
VX,VY=540,690
@lru_cache(None)
def hall():
    l=big(); a,b,e,f_=300,780,340,1030       # Rueckwand
    l.poly([(-240,-260),(1320,-260),(b,e),(a,e)],'#f3e9da'); l.poly([(-240,-260),(a,e),(a,f_),(-240,1800)],'#d8c3a0'); l.poly([(1320,-260),(b,e),(b,f_),(1320,1800)],'#c7af8a')
    l.poly([(-240,1800),(a,f_),(b,f_),(1320,1800),(1320,1920),(-240,1920)],'#a06f43')
    c=l.c; c.save(); c.move_to(300,f_); c.line_to(b,f_); c.line_to(1320,1800); c.line_to(1320,1920); c.line_to(-240,1920); c.line_to(-240,1800); c.close_path(); c.clip()
    for i in range(-10,21): X=540+(i-5)*34; l.line([(X,f_),(540+(X-540)*3.9,2250)],'#7d5230',3,.6)
    l.poly([(420,f_+10),(660,f_+10),(980,1920),(100,1920)],'#8e3b3a'); l.poly([(440,f_+16),(640,f_+16),(920,1920),(160,1920)],'#b5524a'); 
    for i in range(9): y=f_+30+i*i*13; k=(y-VY)/(f_-VY); l.poly([(540-14*k,y),(540,y-9*k),(540+14*k,y),(540,y+9*k)],'#f0cf8e',.85)
    c.restore()
    # Seitentueren
    def P_(s,u,yy): X=lerp(a if s<0 else b,-240 if s<0 else 1320,u); k=(X-540)/((a if s<0 else b)-540); return X,VY+(yy-VY)*k
    for s in(-1,1):
        for u0,u1,c_ in((.07,.2,'#efe6d8'),(.36,.68,'#f4ecdf')):
            m=.012; l.poly([P_(s,u0-m,455),P_(s,u1+m*2,455),P_(s,u1+m*2,f_),P_(s,u0-m,f_)],'#8f7350'); l.poly([P_(s,u0,470),P_(s,u1,470),P_(s,u1,f_),P_(s,u0,f_)],c_)
            for y0,y1 in((500,700),(750,985)): h=(u1-u0)*.18; l.poly([P_(s,u0+h,y0),P_(s,u1-h,y0),P_(s,u1-h,y1),P_(s,u0+h,y1)],'#d9cbb5')
            X,Y=P_(s,u0+(u1-u0)*.1,745); l.circ(X,Y,8+10*u0*2,'#b48a4a')
        l.poly([P_(s,0,f_-22),P_(s,1,f_-22),P_(s,1,f_),P_(s,0,f_)],'#fbf3e6',.8)
    # Rueckwand mit Tapete, zugeklebter Tuerumriss
    l.rect(a,e,b-a,f_-e,'#8fb3ab')
    for i in range(13): l.rect(a+i*37,e,18,f_-e,'#9fc2b8')
    for i in range(12):
        for j in range(9): X=a+27+i*37+(0); Y=e+30+j*76+(i%2)*38; l.circ(X,Y,5,'#e9d9a8',.8); l.ell(X,Y+12,2.5,9,'#6d948b',.8)
    l.rect(a,f_-24,b-a,24,'#fbf3e6'); l.rect(a,e,b-a,10,'#fbf3e6'); l.line([(442,f_-24),(442,520),(638,520),(638,f_-24)],'#5d837b',3,.55); l.line([(446,f_-24),(446,524),(634,524),(634,f_-24)],'#c5ddd4',2,.5)
    # Familienbild: drei Personen
    l.rect(456,560,168,140,'#000000',.2,r=4); l.rect(452,552,168,140,'#7a5230',r=4); l.rect(462,562,148,120,'#f7efdf')
    for X,h,hc,cc,s in((500,632,'#6b4227','#4c8a84',1.),(572,626,'#3a2a22','#46618f',1.05),(537,652,'#d9a04a','#e0697e',.75)):
        l.poly([(X-24*s,682),(X-18*s,h+18*s),(X+18*s,h+18*s),(X+24*s,682)],cc); l.circ(X,h-2,17*s,hc); l.circ(X,h+3,13*s,'#efc4a0')
    l.line([(540,-40),(540,300)],'#4a3b30',5); l.poly([(480,370),(600,370),(566,290),(514,290)],'#e6b45a'); l.ell(540,370,60,12,'#fff4d0')
    l.glow(540,400,760,'#fff0c0',.5); l.glow(540,1300,700,'#ffe2a0',.2,.5)
    return pyr(l)
def fist(l,x,y,s,r):        # Hand klopft, Aermel gruen
    c=l.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s)
    l.poly([(20,60),(150,20),(560,560),(330,700)],'#3f8a5a'); l.poly([(20,60),(60,48),(420,640),(330,700)],'#2f6d46'); l.poly([(8,66),(160,12),(186,50),(34,112)],'#58a874')
    l.rect(-70,-80,170,160,'#e3ad86',r=52)
    for i in range(4): l.rect(-92+i*4,-84+i*38,74,40,'#eebd98',r=19); l.line([(-84+i*4,-46+i*38),(-30,-46+i*38)],'#b97f5c',4,.6)
    l.rect(-30,30,100,44,'#eebd98',r=22); c.restore()
def wall():
    P=hall(); t0=T0('wall'); q=ls(idx('wall')+1)-t0; k0=sw('klopfe')-t0-.05; hits=[k0,k0+.28,k0+.56]; w=sw('Wand.')-t0
    def f(t,d):
        x,y,z=path(t,[(0,540,860,.98),(.1,540,700,1.75,w),(q-.2,520,800,2.5,1.0),(q+1.4,520,790,2.8,1.6)]); s=sum(9*math.exp(-(t-h)*12)*math.sin((t-h)*90) for h in hits if t>h); im=cam(P,x,y,z,740,s)
        def g(l):
            for h in hits:
                u=(t-h)/.5
                if 0<u<1:
                    l.c.new_sub_path(); l.c.arc(500,760,40+190*out(u),0,7); l.c.set_source_rgba(1,1,1,.7*(1-u)); l.c.set_line_width(9*(1-u)+1); l.c.stroke()
                    for i in range(9): l.circ(500+math.cos(i*2.1)*120*u,790+i%3*20+260*u*u,5,'#f3ead8',1-u)
            v=out((t-q+.35)/.35); ho=max([0]+[1-abs(t-h)/.12 for h in hits]); fist(l,lerp(1250,650-70*ho,v),lerp(1300,800-24*ho,v),1.05,-.1-.12*ho)
        return put(im,g)
    return f
# ---------------------------------------------------------------- Figuren
HOOD='#3f8a5a'
def boyback(l,x,y,s,t=0,arm=True):      # der Erzaehler von hinten, y=Schulterhoehe
    c=l.c; c.save(); c.translate(x,y); c.scale(s,s); b=2*math.sin(t*2)
    c.move_to(-190,620); c.curve_to(-196,200,-190,40,-70,10+b); c.line_to(70,10+b); c.curve_to(190,40,196,200,190,620); c.line_to(186,1300); c.line_to(-186,1300); c.close_path(); g=C.LinearGradient(-190,0,190,0); g.add_color_stop_rgb(0,*hx(dk(HOOD,.62))); g.add_color_stop_rgb(.6,*hx(HOOD)); g.add_color_stop_rgb(1,*hx(dk(HOOD,1.15))); c.set_source(g); c.fill()
    l.line([(-128,170),(-136,600)],dk(HOOD,.45),6,.7); l.line([(128,170),(136,600)],dk(HOOD,.45),6,.7)
    c.move_to(-104,20+b); c.curve_to(-110,150,110,150,104,20+b); c.curve_to(60,-26,-60,-26,-104,20+b); l.fill(dk(HOOD,.8)); c.move_to(-78,22+b); c.curve_to(-70,96,70,96,78,22+b); c.curve_to(40,0,-40,0,-78,22+b); l.fill(dk(HOOD,.5))
    l.rect(-34,-50+b,68,70,'#c98c66',r=14); l.ell(-88,-120+b,16,26,'#d29a72'); l.ell(88,-120+b,16,26,'#d29a72')
    c.move_to(-88,-100+b); c.curve_to(-116,-260,116,-260,88,-100+b); c.curve_to(84,-40,50,-24,0,-24+b); c.curve_to(-50,-24,-84,-40,-88,-100+b); l.fill('#a4582c')
    for i in range(9): X=-64+i*16; c.move_to(X*.4,-212+b); c.curve_to(X*1.2,-160,X*1.1,-90,X*.9,-34+b-abs(i-4)*4); c.set_source_rgba(*hx('#c9743c' if i%2 else '#7e4020'),.6); c.set_line_width(5); c.stroke()
    c.restore()
@lru_cache(None)
def kitchen_bg():
    l=big(); l.grad(0,0,W,1180,'#e9ddc4','#cdb893')
    for i in range(10):
        for j in range(6): l.rect(i*112+4,560+j*76,106,70,'#f6f0e0',r=6)
    for x,w in((20,230),(830,240)):
        l.rect(x,130,w,380,'#5c8a80',r=10); l.rect(x+12,142,w/2-16,356,'#6d9c91',r=8); l.rect(x+w/2+4,142,w/2-16,356,'#6d9c91',r=8); l.circ(x+w/2-16,440,8,'#e0c070'); l.circ(x+w/2+16,440,8,'#e0c070')
    # Fenster nachts mit Spiegelbild der Kueche (ohne Erzaehler)
    l.rect(280,150,520,640,'#f7f1e6',r=8); l.grad(304,174,472,592,'#0d1828','#1b2c42'); c=l.c; c.save(); c.rectangle(304,174,472,592); c.clip()
    l.line([(540,174),(540,250)],'#6b7f90',5); l.poly([(486,310),(594,310),(566,246),(514,246)],'#c79a4a'); l.ell(540,310,54,10,'#fff2c8'); l.glow(540,340,330,'#ffd78a',.42)
    l.rect(330,330,110,240,'#33504f',.8); l.rect(338,338,46,224,'#3f625f',.8); l.rect(390,338,46,224,'#3f625f',.8); l.rect(618,360,130,406,'#8a7a62',.6); l.rect(630,374,106,392,'#070b12',.9); l.ell(683,742,38,10,'#cfdbe4',.8); l.rect(646,738,74,18,'#aebdc9',.8,r=8); l.glow(683,748,60,'#4fc3ff',.9); l.circ(672,750,4,'#9fe0ff'); l.circ(694,750,4,'#9fe0ff')
    l.ell(410,720,120,22,'#6d5338',.8); l.circ(400,690,24,'#b8573f',.7); l.circ(438,698,18,'#c99a3f',.7)
    l.poly([(320,174),(400,174),(304,420),(304,230)],'#ffffff',.08); l.poly([(700,174),(730,174),(520,766),(490,766)],'#ffffff',.06); c.restore()
    l.rect(535,174,10,60,'#f7f1e6',0); l.rect(262,782,556,26,'#fffaf0',r=6)
    l.rect(0,1010,W,46,'#8a5c3a'); l.rect(0,1056,W,900,'#5c8a80')
    for i in range(5): l.rect(i*220+10,1080,200,700,'#6d9c91',r=10); l.rect(i*220+80,1110,60,14,'#e0c070',r=7)
    l.rect(70,900,130,112,'#c9d3da',r=14); l.rect(86,880,98,24,'#8d9aa4',r=8); l.circ(135,956,28,'#33414b'); l.rect(870,890,60,122,'#d9665a',r=12); l.rect(944,920,54,92,'#f0c45a',r=12); l.ell(785,1000,70,16,'#b48a5a'); l.circ(765,975,26,'#d9503f'); l.circ(808,978,24,'#e8b23c')
    l.glow(540,320,820,'#ffe2a0',.35); return pyr(l)
def kitchen():
    im0=grade(kitchen_bg()[1][1],gm(.72,.76,.9,.8)); P=pyr(im0); t0=T0('kitchen'); q=sw('stehen,')-t0-.2; M=gm(.8,.84,.95,.85)
    def f(t,d):
        x,y,z=path(t,[(0,520,740,1.),(q-.6,540,620,1.42,2.0)]); im=cam(P,x,y,z,740)
        def g(l):
            view(l,x,y,z,740); boyback(l,350,850,1.0,t)
            l.line([(500,1030),(575,1130),(600,1010)],HOOD,74); l.rect(566,890,98,176,'#15191e',r=16); l.rect(574,900,82,156,'#f3f6f9',r=10); l.rect(590,930,50,60,'#cfe9c6'); l.rect(596,1000,38,30,'#dfe6ec'); l.rect(562,985,30,64,'#e3ad86',r=14)
            for i in range(3): l.rect(646,980+i*26,28,20,'#e3ad86',r=9)
            dotdraw(l,615,960,t,.42)
        l=lay(); g(l); over(im,gradeA(l.arr(),M)); r=lay(); view(r,x,y,z,740); r.glow(615,970,300,'#bfe0ff',.3); r.glow(540,1300,600,'#ff3a2a',.22*(.5+.5*math.sin(t*6.9))); im=cv2.add(im,r.rgb()); return im
    return f
# ---------------------------------------------------------------- Mein Zimmer mit Tuer
@lru_cache(None)
def myroom():
    l=big(); l.grad(0,0,W,1240,'#4f7296','#6d93b5')
    l.rect(0,1210,W,34,'#e6eef4'); l.grad(0,1244,W,700,'#8a6a50','#4b3526')
    for i in range(-8,20): X=540+(i-5)*80; l.line([(X,1244),(540+(X-540)*2.4,1920)],'#5f4532',3,.7)
    l.rect(262,262,556,982,'#e6eef4',r=6)
    l.rect(40,330,180,240,'#f3e6c0'); l.circ(130,430,60,'#e08a3c'); l.ell(130,436,96,18,'#f0c45a'); l.ell(130,428,62,9,'#e08a3c'); l.text('KOSMOS',130,545,32,'#33506a','Poppins',1,1,'c')
    l.rect(860,300,190,20,'#8a5c3a'); 
    for i,c in enumerate(('#d9503f','#f0c45a','#58a874','#e6eef4','#8a62a8','#d9665a')): l.rect(872+i*27,190+(i*17)%40,24,110-(i*17)%40,c,r=3)
    l.rect(-30,1010,250,250,'#d9b98a',r=20); l.rect(-30,980,260,110,'#3f8a5a',r=30); l.rect(-30,960,150,70,'#f6f0e6',r=26)
    l.rect(870,860,240,26,'#d9b98a'); l.rect(886,886,20,360,'#b8935f'); l.line([(960,860),(960,770),(1010,720)],'#2b3a46',9); l.poly([(980,700),(1050,730),(1020,770),(966,740)],'#f0c45a'); l.rect(900,800,36,60,'#d9665a',r=8)
    l.line([(150,60),(930,60)],'#e6eef4',2,.5)
    for i in range(9): X=170+i*92; l.circ(X,72+16*math.sin(i*1.4),12,'#fff0b0')
    return l
def mydoor(l,k=0.):      # k=1 offen
    x,y,w,h=290,290,500,954
    l.rect(x,y,w,h,'#0d141c')
    if k>0: l.grad(x,y,w,h,'#f3e2c0','#c9a474',.9*k,.9*k)
    w2=w*(1-.86*k); c=l.c; g=C.LinearGradient(x,0,x+w2,0); g.add_color_stop_rgb(0,*hx('#f2f5f8')); g.add_color_stop_rgb(1,*hx('#ccd8e2')); sh=70*k
    c.move_to(x,y); c.line_to(x+w2,y+sh*-.6); c.line_to(x+w2,y+h+sh); c.line_to(x,y+h); c.close_path(); c.set_source(g); c.fill()
    for a,b in((.08,.42),(.5,.92)): l.poly([(x+w2*.14,y+h*a),(x+w2*.86,y+h*a),(x+w2*.86,y+h*b),(x+w2*.14,y+h*b)],'#b3c3d0'); l.poly([(x+w2*.17,y+h*a+12),(x+w2*.86,y+h*a+12),(x+w2*.86,y+h*b),(x+w2*.17,y+h*b)],'#dfe7ee')
    l.rect(x+w2*.89,y+500,w2*.045+4,70,'#b9a06a',r=8); l.rect(x+w2*.74,y+520,w2*.18,16,'#d8c48e',r=8)
def run():
    H_=pyr(grade(hall()[1][1],gm(.66,.72,.88,.8))); R_=myroom().rgb(); P=pyr(grade(R_,gm(.6,.68,.84,.85))); t0=T0('run'); c1=sw('schlage')-t0-.25; s_=sw('zu')-t0; M=gm(.62,.7,.86,.85); g0=lay(); g0.glow(540,1244,600,'#ffd890',.7,.35); G=g0.rgb()
    def f(t,d):
        if t<c1:
            k=t/c1; z=1.05+1.5*k**1.4; im=cam(H_,540,760-20*k,z,740,22*math.sin(t*15),18*abs(math.sin(t*15))); l=lay()       # rennen: Arme pendeln
            for s in(-1,1): u=math.sin(t*15)*s; X=540+s*(400-60*u); Y=1210-190*u; l.line([(540+s*620,1620),(X,Y+40)],HOOD,120); l.circ(X,Y,58,'#e3ad86'); [l.rect(X-46+i*24,Y-52,22,48,'#eebd98',r=10) for i in range(4)]
            over(im,gradeA(l.arr(),M))
            for i in range(2): im=cv2.addWeighted(im,.7,zoom(im,1.05+.04*i,.5,.39),.3,0)
            return im
        k=1-ease((t-c1)/max(.1,s_-c1))**1.5; sh=20*math.exp(-(t-s_)*7)*math.sin(t*85) if t>s_ else 0; x,y,z=540,760,1.12+.16*ease((t-s_)/2)-.05*k; br=5*math.sin(t*5) if t>s_ else 0
        im=cam(P,x,y,z,740,sh,br); put(im,lambda l:(view(l,x,y,z,740,sh,br),mydoor(l,k)),M)
        return cv2.addWeighted(im,1,zoom(G,z,.5,.39),.25+.75*k,0)
    return f
# ---------------------------------------------------------------- Schwester und Mutter vor der Wand
def girlback(l,x,y,s,t,point):
    c=l.c; c.save(); c.translate(x,y); c.scale(s,s); l.ell(0,452,130,20,'#000000',.3)
    for q in(-1,1): l.rect(q*36-20,330,40,110,'#6a7fa8',r=10); l.ell(q*40,444,34,16,'#e0697e')
    c.move_to(-60,0); c.curve_to(-100,30,-104,220,-130,350); c.line_to(130,350); c.curve_to(104,220,100,30,60,0); c.close_path(); l.fill('#e0697e')
    for i in range(5): l.circ(-76+i*38,290+(i%2)*24,9,'#ffe0e6')
    for i in range(3): l.circ(-50+i*46,150+(i%2)*40,9,'#ffe0e6')
    l.line([(-78,40),(-120,150),(-96,230)],'#e0697e',42); l.circ(-94,240,20,'#efc4a0')
    ex,ey=lerp(118,150,point),lerp(230,-120,point); l.line([(76,40),(lerp(120,130,point),lerp(150,0,point)),(ex,ey)],'#e0697e',40); l.circ(ex,ey-14*point+10,20,'#efc4a0')
    if point>.3: l.line([(ex,ey-10),(ex-4,ey-52)],'#efc4a0',13)
    l.rect(-24,-34,48,50,'#dba27c'); w=6*math.sin(t*3)
    for q in(-1,1): c.move_to(q*70,-120); c.curve_to(q*150+w,-130,q*160+w,-20,q*112+w,30); c.curve_to(q*104,-20,q*90,-60,q*66,-84); l.fill('#d9a04a'); l.circ(q*80,-108,15,'#4d949b')
    l.ell(0,-108,86,92,'#d9a04a'); l.line([(0,-198),(0,-24)],'#efc074',5); 
    for i in(-3,-2,-1,1,2,3): c.move_to(i*4,-190); c.curve_to(i*26,-150,i*28,-90,i*22,-40); c.set_source_rgba(*hx('#b8822f'),.5); c.set_line_width(4); c.stroke()
    c.restore()
def mumback(l,x,y,s,t):
    c=l.c; c.save(); c.translate(x,y); c.scale(s,s); l.ell(0,770,150,22,'#000000',.3)
    for q in(-1,1): l.rect(q*48-36,420,72,330,'#46618f',r=16); l.ell(q*52,760,46,18,'#7a5230')
    c.move_to(-60,0); c.curve_to(-150,20,-140,200,-122,440); c.line_to(122,440); c.curve_to(140,200,150,20,60,0); c.close_path(); l.fill('#4c8a84'); 
    l.line([(-116,60),(-160,220),(-96,330)],'#437b75',56); l.line([(116,60),(166,220),(120,350)],'#437b75',56); l.circ(122,372,26,'#e3ad86')
    l.rect(-28,-44,56,60,'#cf9a74'); c.move_to(-92,-110); c.curve_to(-110,-260,110,-260,92,-110); c.curve_to(116,-10,120,60,80,90); c.line_to(-80,90); c.curve_to(-120,60,-116,-10,-92,-110); l.fill('#6b4227')
    for i in range(7): X=-66+i*22; c.move_to(X*.4,-210); c.curve_to(X*1.2,-130,X*1.2,-30,X*1.1,76); c.set_source_rgba(*hx('#8f5c38'),.7); c.set_line_width(6); c.stroke()
    c.restore()
def mia():
    P=hall(); t0=T0('mia'); q=ls(idx('mia')+1)-t0; w=sl('Wand') if 0 else [w[1] for w in T['words'] if w[0]=='Wand'][-1]-t0
    def f(t,d):
        x,y,z=path(t,[(0,540,820,1.12),(.1,540,830,1.3,q),(q,535,810,1.42,2.4)]); im=cam(P,x,y,z,740); b=abs(math.sin(t*3.2))
        def g(l):
            view(l,x,y,z,740); robot(l,540,1052-10*b,.36,t,'#ff4a3a' if t>w-.2 else '#4fc3ff',blink=False); 
            if b<.14: l.line([(480,990),(462,974)],'#ffffff',4,.8); l.line([(600,990),(618,974)],'#ffffff',4,.8)
            mumback(l,770,650,.66,t); girlback(l,345,850,.74,t,ease((t-q+.2)/.5))
        put(im,g); return im
    return f
# ---------------------------------------------------------------- Kuechentisch, keiner sieht ihn
def head(l,x,y,s,skin,hair,st,shirt,t=0,talk=False,look=0,sad=False,blink=0):
    c=l.c; c.save(); c.translate(x,y); c.scale(s,s)
    if st=='long': l.rect(-60,-46,120,150,dk(hair,.85),r=44)
    if st=='tails':
        for q in(-1,1): l.ell(q*66,24,20,46,hair)
    c.move_to(-104,300); c.curve_to(-106,120,-84,78,-28,66); c.line_to(28,66); c.curve_to(84,78,106,120,104,300); c.close_path(); g=C.LinearGradient(-104,0,104,0); g.add_color_stop_rgb(0,*hx(shirt)); g.add_color_stop_rgb(1,*hx(dk(shirt,.7))); c.set_source(g); c.fill()
    l.rect(-16,36,32,40,dk(skin,.8),r=8); l.line([(-30,68),(-12,84),(12,84),(30,68)],dk(shirt,.6),8)
    l.ell(-47,4,9,13,dk(skin,.88)); l.ell(47,4,9,13,dk(skin,.88))
    c.move_to(-46,-12); c.curve_to(-48,36,-27,57,0,57); c.curve_to(27,57,48,36,46,-12); c.curve_to(46,-68,-46,-68,-46,-12); l.fill(skin)
    c.move_to(-50,4); c.curve_to(-64,-84,64,-84,50,4); c.curve_to(45,-22,32,-36,8,-34); c.curve_to(-22,-32,-42,-24,-50,4); l.fill(hair); l.line([(-26,-50),(-4,-57)],'#ffffff',4,.18)
    if st=='tails': l.circ(-56,-12,8,'#4d949b'); l.circ(56,-12,8,'#4d949b')
    if st=='beard': c.move_to(-46,10); c.curve_to(-44,62,44,62,46,10); c.curve_to(36,26,20,20,0,20); c.curve_to(-20,20,-36,26,-46,10); l.fill(hair)
    for q in(-1,1):
        X=q*18+look*5; l.ell(q*18,1,9.5,8.5,'#ffffff'); l.circ(X,1.5,5.4,'#2a1c18'); l.circ(X+1.8,-.5,1.6,'#ffffff'); l.line([(q*10,(-20 if sad else -14)),(q*27,(-13 if sad else -15))],dk(hair,.7),3.6)
    l.line([(-1+look*2,8),(-4+look*3,18),(3+look*3,20)],dk(skin,.72),2.8); o=(4+7*abs(math.sin(t*9))) if talk else 0
    if talk: l.ell(look*3,33,12,o,'#7a2622')
    elif sad: c.move_to(-12,37); c.curve_to(-5,30,5,30,12,37); c.set_source_rgb(*hx('#7a3a34')); c.set_line_width(3.6); c.stroke()
    else: c.move_to(-14,29); c.curve_to(-6,38,6,38,14,29); c.set_source_rgb(*hx('#9a3a34')); c.set_line_width(4); c.stroke()
    c.restore()
@lru_cache(None)
def dining():
    l=big(); l.grad(0,0,W,1100,'#f4e4c6','#e6caa0')
    for i in range(12): l.rect(i*92,0,40,1100,'#efdab6',.6)
    l.rect(330,150,420,360,'#ffffff',r=8); l.grad(350,170,380,320,'#9bd0ee','#eef8fc'); l.ell(430,480,130,50,'#8ab873'); l.ell(660,490,120,60,'#6fa35d'); l.rect(534,170,12,320,'#ffffff')
    l.rect(60,230,190,18,'#8a5c3a'); 
    for X,c in((90,'#d9665a'),(140,'#5c8a80'),(190,'#f0c45a')): l.rect(X,180,38,50,c,r=6)
    l.rect(840,180,170,210,'#8a5c3a'); l.rect(854,194,142,182,'#f7efdf'); l.circ(925,285,56,'#5c8a80'); l.line([(925,285),(925,245)],'#ffffff',6); l.line([(925,285),(955,295)],'#ffffff',6)
    l.rect(0,1070,W,30,'#fbf3e6'); l.grad(0,1100,W,900,'#b98a5a','#8a5c3a'); return pyr(l)
def tbl(l):
    l.poly([(110,1010),(970,1010),(1100,1230),(-20,1230)],'#c98f56'); l.rect(-20,1230,1120,40,'#9a6536'); l.rect(-20,1270,1120,700,'#7d5230'); 
    for i in range(5): l.line([(110+i*215,1010),(-20+i*280,1230)],'#a8713f',3,.6)
    for X,Y in((235,1110),(540,1130),(845,1110)): l.ell(X,Y+5,92,30,'#000000',.2); l.ell(X,Y,90,28,'#ffffff'); l.ell(X,Y,62,18,'#e6edf2'); l.ell(X,Y-6,40,13,'#d9a04a'); l.ell(X,Y-9,30,8,'#f0c878')
    for X,c in((370,'#d9503f'),(690,'#5c8a80')): l.rect(X-26,1050,52,64,c,r=10); l.ell(X,1050,26,8,dk(c,.6))
def table_():
    P=dining(); t0=T0('table'); q=sw('Montag',) if 0 else [w[1] for w in T['words'] if w[0]=='Montag'][-1]-t0
    def f(t,d):
        x,y,z=path(t,[(0,540,780,1.04),(.6,540,700,1.42,d)]); im=cam(P,x,y,z,740); k=ease((t-q)/(d-q)); al=lerp(.95,.28,k)
        def me(l):
            view(l,x,y,z,740); wv=math.sin(t*9)*28; l.line([(655,680),(745,640),(735+wv,500)],HOOD,54); l.circ(735+wv,478,30,'#f0c4a0'); [l.line([(735+wv+i*14,470),(735+wv+i*19,424)],'#f0c4a0',12) for i in(-1,0,1,2)]
            head(l,540,560,1.65,'#f0c4a0','#a4582c','short',HOOD,t,sad=True)
        l=lay(); me(l); a=gradeA(l.arr(),gm(lerp(1,.8,k),lerp(1,.9,k),1,lerp(1,.25,k))); over(im,a,0,0,al)
        m=int(t*1.1)%3
        def fam(l):
            view(l,x,y,z,740); head(l,235,850,1.5,'#efc4a0','#6b4227','long','#4c8a84',t,m==0,1); head(l,845,840,1.55,'#e3ad86','#3a2a22','beard','#46618f',t+1,m==1,-1); head(l,540,905,1.25,'#f5d2b4','#d9a04a','tails','#e0697e',t+2,m==2,-1 if m==0 else 1); tbl(l)
        put(im,fam); return im
    return f
# ---------------------------------------------------------------- Ende
def final():
    P=pyr(grade(myroom().rgb(),gm(.42,.5,.7,.75))); t0=T0('final'); q=ls(idx('final')+1)-t0; a=sw('hell,')-t0-.35; e=sl('entfernt')-t0; M=gm(.42,.5,.7,.75); RX,RY=540,1120
    def f(t,d):
        g=ease((t-a)/.8); r=ease((t-q+.6)/.8); red=ease((t-q-.1)/.3)
        x,y,z=path(t,[(0,540,800,1.12),(.1,540,1000,1.5,q-.4),(q-.3,540,1050,1.9,1.4)]); s=5*math.sin(t*60)*ease((t-e)/.4); im=cam(P,x,y,z,740,s)
        # Licht unter der Tuer, dann faehrt Kruemel mitten durch die Tuer
        put(im,lambda l:(view(l,x,y,z,740,s),mydoor(l,0)),M); l=lay(); view(l,x,y,z,740,s); co='#59c8ff' if red<.5 else '#ff3a2a'; l.rect(290,1236,500,10,co,g); l.glow(540,1244,520,co,.9*g,.4); l.glow(540,900,700,co,.45*r); im=cv2.add(im,l.rgb())
        if r>0:
            b=.5+.5*math.sin(t*14); l=lay(); view(l,x,y,z,740,s); yy=lerp(1190,1205,r); sc=lerp(.5,1.02,r); robot(l,540,yy,sc,t,co,txt='HINDERNIS' if t>q+.05 else None,blink=False)
            over(im,l.arr(),0,0,min(1,r*1.6)); h=lay(); view(h,x,y,z,740,s); h.glow(540,yy-20,420,co,.55*red*(.6+.4*b)); 
            sw_=math.sin((t-q)*4)*330
            if t>q: h.poly([(540,yy-110*sc),(540+sw_-90,300),(540+sw_+90,300)],co,.22*red)
            im=cv2.add(im,h.rgb())
        k=(t-e-.8)/2.1
        if k>0:      # alles wird eingesaugt
            k=min(1,k); yy,xx=np.mgrid[0:H:4,0:W:4].astype(np.float32); dx,dy=xx-540,yy-880; r_=np.sqrt(dx*dx+dy*dy)+1; f_=1+6*k**2*(420/(r_+140)); an=2.6*k**2*np.exp(-r_/700); c_,s2=np.cos(an),np.sin(an)
            mx=540+(dx*c_-dy*s2)*f_; my=880+(dx*s2+dy*c_)*f_; mx=cv2.resize(mx,(W,H)); my=cv2.resize(my,(W,H)); im=cv2.remap(im,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); im=cv2.convertScaleAbs(im,alpha=1-ease((k-.55)/.42))
        return im
    return f
SC=dict(map=map_,robot=robot_,wall=wall,dot=dot,move=move,kitchen=kitchen,run=run,race=race,mia=mia,table=table_,mine=mine,final=final)
