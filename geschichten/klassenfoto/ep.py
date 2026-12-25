from more import *
from functools import lru_cache
ENDC=('Wer fehlt bei dir?','Folge für die nächste Geschichte')
ROWS=(7,6,6,6); RY=(455,600,752,912)
def pos(r,i): return 540+(i-(ROWS[r]-1)/2)*(130 if r==0 else 142),RY[r]
SK=['#f0c4a0','#e3ad86','#c98c66','#f5d2b4','#9c6746','#d9a079']; HA=['#3a2720','#6b4426','#c99a4e','#1f1a1c','#8a5a34','#e0bd74']
SH=['#3f7fb0','#e0a63a','#4f9a6a','#8a62a8','#d9775a','#5fb0b8','#e6d9c0','#39567d','#b8587a','#7ea34a']
def kid(l,x,y,skin,hair,st,shirt,mouth='smile',stripe=False,boy=False,seed=0):
    c=l.c; c.save(); c.translate(x,y); dk=lambda h,k:'#%02x%02x%02x'%tuple(int(255*v*k) for v in hx(h))
    if st in('long','tails'):
        if st=='long': l.rect(-54,-40,108,122,dk(hair,.85),r=40)
        else: l.ell(-60,20,17,42,hair); l.ell(60,20,17,42,hair)
    # Koerper
    c.move_to(-74,240); c.curve_to(-78,110,-62,74,-24,64); c.line_to(24,64); c.curve_to(62,74,78,110,74,240); c.close_path()
    g=C.LinearGradient(-74,0,74,0); g.add_color_stop_rgb(0,*hx(shirt)); g.add_color_stop_rgb(1,*hx(dk(shirt,.66))); c.set_source(g); c.fill_preserve()
    if stripe:
        c.save(); c.clip()
        for q in range(5): l.rect(-90,100+q*34,180,13,'#ffffff',.35)
        c.restore()
    c.new_path(); l.line([(-49,140),(-52,240)],dk(shirt,.5),3,.6); l.line([(49,140),(52,240)],dk(shirt,.5),3,.6)
    l.rect(-15,34,30,36,dk(skin,.78),r=8); l.ell(0,68,25,11,dk(skin,.85)); l.line([(-27,64),(-12,77),(12,77),(27,64)],dk(shirt,.55),7)
    l.ell(-45,4,9,13,dk(skin,.88)); l.ell(45,4,9,13,dk(skin,.88))
    c.move_to(-44,-12); c.curve_to(-46,34,-26,54,0,54); c.curve_to(26,54,46,34,44,-12); c.curve_to(44,-66,-44,-66,-44,-12)
    g=C.LinearGradient(-44,0,44,0); g.add_color_stop_rgb(0,*hx(skin)); g.add_color_stop_rgb(1,*hx(dk(skin,.86))); c.set_source(g); c.fill()
    # Haare
    if st=='curly':
        for a in range(11): th=math.pi*(1.02+.96*a/10); l.circ(47*math.cos(th),-16+42*math.sin(th),18,hair if a%2 else dk(hair,.88))
        l.ell(0,-44,38,17,hair)
    elif st=='bowl':
        c.move_to(-49,8); c.curve_to(-58,-82,58,-82,49,8); c.line_to(41,8); c.line_to(39,-19); c.line_to(-39,-19); c.line_to(-41,8); c.close_path(); l.fill(hair); l.line([(-28,-46),(-6,-54)],'#ffffff',4,.12)
    else:
        c.move_to(-48,2); c.curve_to(-60,-80,60,-80,48,2); c.curve_to(43,-22,30,-34,8 if seed%2 else -8,-32); c.curve_to(-22,-30,-42,-24,-48,2); l.fill(hair); l.line([(-26,-47),(-4,-54)],'#ffffff',4,.16)
        if st=='tails': l.circ(-53,-14,7,'#e2574c'); l.circ(53,-14,7,'#e2574c')
    # Gesicht
    for q in(-1,1):
        l.ell(q*18,1,8.5,7.5 if not boy else 8.5,'#ffffff' if not boy else '#e9e6e2'); l.circ(q*18,1.5,5 if not boy else 6.6,'#2a1c18' if not boy else '#08080a'); l.circ(q*18+1.8,-.5,1.5,'#ffffff')
        l.line([(q*10,-13+(2 if boy else 0)),(q*18,-16),(q*27,-13)],dk(hair,.8) if hair!='#e0bd74' else '#a9813f',3.2)
        if not boy and mouth=='smile': l.ell(q*28,19,8,5,'#e8705f',.28)
        if boy: l.ell(q*18,11,10,4,'#3a3a55',.25)
    l.line([(-1,8),(-4,18),(3,20)],dk(skin,.72),2.6)
    if mouth=='smile':
        c.move_to(-16,27); c.curve_to(-8,31,8,31,16,27); c.curve_to(11,43,-11,43,-16,27); c.set_source_rgb(.55,.16,.16); c.fill(); c.move_to(-13,28.5); c.curve_to(-6,31.5,6,31.5,13,28.5); c.curve_to(9,35,-9,35,-13,28.5); c.set_source_rgb(1,.99,.96); c.fill()
    elif mouth=='wide':
        c.move_to(-31,19); c.curve_to(-14,33,14,33,31,19); c.curve_to(22,49,-22,49,-31,19); c.set_source_rgb(.2,.04,.06); c.fill(); c.move_to(-27,23); c.curve_to(-12,34,12,34,27,23); c.curve_to(18,43,-18,43,-27,23); c.set_source_rgb(.98,.97,.93); c.fill()
        for q in range(-3,4): l.line([(q*7,28),(q*7,39)],'#b9b2a6',1.1,.8)
    elif mouth=='sad': c.move_to(-11,35); c.curve_to(-5,31.5,5,31.5,11,35); c.set_source_rgb(*hx('#7a3a34')); c.set_line_width(3.4); c.set_line_cap(1); c.stroke()
    else: l.line([(-12,33),(12,33)],'#6e4440',3.4)
    c.restore()
_r=random.Random(11); MATES=[dict(skin=_r.choice(SK),hair=HA[(k*5+k//3)%6],st=['short','long','tails','short','curly','long'][(k*7+k//4)%6],shirt=SH[(k*3+k//5)%10],stripe=k%4==1,seed=k) for k in range(23)]
ME=dict(skin='#f5d2b4',hair='#d9692a',st='curly',seed=1); BOY=dict(skin='#d5d3d6',hair='#141318',st='bowl',boy=True)
RED='#d42a2a'; GREY='#59616c'
P0=(0,4); PM=(3,2); P2=(1,4); P3=(3,3)   # Platz des Jungen, mein Platz, zweite und dritte Position
SS=3
@lru_cache(None)
def photo(v,mouth='flat',dark=0,label=False):
    where={'a':P0,'b':P2,'c':P3,'d':PM}[v]; cast={}; it=iter(MATES)
    for r in range(4):
        for i in range(ROWS[r]):
            if (r,i) not in(P0,PM): cast[(r,i)]=dict(next(it))
    if v in'bc': cast[P0]=cast[where]
    cast[PM]=dict(ME,shirt=RED); cast[where]=dict(BOY,shirt=RED if v=='d' else GREY,mouth=mouth)
    if v=='d': cast[P0]=dict(ME,shirt=GREY,mouth='sad')
    l=L(W*SS,H*SS); c=l.c; c.scale(SS,SS); l.grad(0,0,W,H,'#1d2b36','#0b1116'); l.glow(540,740,1000,'#7fa6b8',.35)
    l.rect(38,322,1010,890,'#000000',.45,r=10); l.rect(30,304,1010,890,'#f6f1e6',r=8); c.save(); c.rectangle(54,328,962,780); c.clip()
    l.grad(54,328,962,470,'#d8b48c','#c59a70')
    for q in range(16):
        l.line([(54,328+q*30),(1016,328+q*30)],'#a87d56',2,.5)
        for k in range(18): l.line([(54+k*60+(q%2)*30,328+q*30),(54+k*60+(q%2)*30,358+q*30)],'#a87d56',2,.4)
    for x in(110,790): l.rect(x,318,180,130,'#f3ead8'); l.grad(x+10,318,160,120,'#7fa9bd','#b9d6de'); l.rect(x+86,318,8,120,'#f3ead8')
    l.grad(54,700,962,420,'#8d9c6a','#5f7048')
    for r in range(4):
        for i in range(ROWS[r]):
            kid(l,*pos(r,i),**cast[(r,i)])
        if r<3: l.grad(54,RY[r]+40,962,130,'#2a1a10','#2a1a10',0,.22)
    l.glow(200,380,900,'#fff0c4',.32); c.restore()
    if label: l.text('Klasse 4b  ·  24 Kinder',535,1168,46,'#4a4238','Caveat',1,1,'c'); 
    im=l.rgb(); im=cv2.convertScaleAbs(im,alpha=1-dark) if dark else im
    return [(1,cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA)),(1.7,cv2.resize(im,(int(W*1.7),int(H*1.7)),interpolation=cv2.INTER_AREA)),(SS,im)]
def cam(P,cx,cy,z,ty=740,rot=0,dx=0,dy=0):      # Bildpunkt (cx,cy) landet bei (540,ty) mit Vergroesserung z
    s,im=next((q for q in P if q[0]>=z*.95),P[-1]); k=z/s; co,si=k*math.cos(rot),k*math.sin(rot); X,Y=cx*s,cy*s
    return cv2.warpAffine(im,np.float32([[co,-si,540-co*X+si*Y+dx],[si,co,ty-si*X-co*Y+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def cold(im,k): 
    if k<=0: return im
    g=cv2.cvtColor(im,cv2.COLOR_RGB2GRAY); return cv2.addWeighted(im,1-k,cv2.merge([cv2.convertScaleAbs(g,alpha=.62),cv2.convertScaleAbs(g,alpha=.78),cv2.convertScaleAbs(g,alpha=.95)]),k,0)
def lerp(a,b,k): return a+(b-a)*k
def path(t,keys):       # keys: (Zeit, x, y, Zoom, Dauer)
    x,y,z=keys[0][1:4]
    for q,a,b,c,du in keys[1:]: k=ease((t-q)/du); x,y,z=lerp(x,a,k),lerp(y,b,k),z*(c/z)**k
    return x,y,z
bx,by=pos(*P0); mx,my=pos(*PM)
def idx(n): return [l[0] for l in LN].index(n)
def ring(im,x,y,r,k,col='#ffc845'):
    if k<=0: return
    l=L(int(2*r+60),int(2*r+60)); l.c.new_sub_path(); l.c.arc(r+30,r+30,r,-1.6,-1.6+6.3*out(k)); l.c.set_source_rgb(*hx(col)); l.c.set_line_width(12); l.c.set_line_cap(1); l.c.stroke(); over(im,l.arr(),x-r-30,y-r-30)
def photo1():
    P=photo('a'); a=sw('Junge')-.35; q=ls(1); r=ls(2); w=sw('lacht') 
    def f(t,d):
        x,y,z=path(t,[(0,540,740,1.),(a,bx,by,2.5,1.1),(q-.2,mx,my,2.5,.9),(r-.1,bx,by,3.4,1.0),(w,bx,by,4.4,2.)]); im=cam(P,x,y,z)
        if a+.7<t<q-.1: ring(im,540,740,190,(t-a-.7)/.5)
        return cold(im,.45*ease((t-r)/1.2))
    return f
def count():
    P=photo('a',label=True); t0=T0('count'); q=ls(idx('count')+1)-t0; order_=[(r,i) for r in(3,2,1,0) for i in range(ROWS[r]) if (r,i)!=P0]+[P0]; en=sw('fünfundzwanzig')-t0+.15
    def f(t,d):
        if t<q-.1:
            x,y,z=path(t,[(0,540,1000,1.25),(.1,535,1150,1.9,1.)]); return cam(P,x,y,z,850)
        n=min(25,1+int(24*((t-q)/(en-q)))) if t<en else 25; z=1.+.03*ease((t-q)/2); im=cam(P,540,740,z)
        for r,i in order_[:n]:
            x,y=pos(r,i); x=540+(x-540)*z; y=740+(y-740)*z; l=L(130,130); l.c.new_sub_path(); l.c.arc(65,65,54,0,7); l.c.set_source_rgba(*hx('#ff5a48' if (r,i)==P0 else '#ffc845'),.95); l.c.set_line_width(9 if (r,i)==P0 else 5); l.c.stroke(); over(im,l.arr(),x-65,y-65)
        l=L(360,170); l.rect(10,10,340,150,'#d43a30' if n==25 else '#101a22',.95,r=44); l.text(str(n),180,122,120,'#ffffff','Poppins',1,1,'c'); over(im,l.arr(),360,120); return im
    return f
BG='#101b23'
def bub(l,y,lines,mine=False,who=None,col='#7fd0c0',size=58):
    l.c.select_font_face('Poppins',0,0); l.c.set_font_size(size); w=max([l.c.text_extents(x)[4] for x in lines]+[180])+84; top=52 if who else 0; h=len(lines)*size*1.3+56+top; x=1010-w if mine else 60
    l.rect(x+4,y+7,w,h,'#000000',.3,r=36); l.rect(x,y,w,h,'#1f7a64' if mine else '#2a3a45',r=36)
    if who: l.text(who,x+42,y+54,36,col,'Poppins',1)
    for i,t in enumerate(lines): l.text(t,x+42,y+top+size*1.12+14+i*size*1.3,size,'#ffffff','Poppins',0)
    return h
def head(l,name,sub,cols):
    l.rect(0,0,W,320,'#1a2a34'); 
    for k,co in enumerate(cols): l.circ(112+k*34,228,50,'#1a2a34'); l.circ(112+k*34,228,45,co); l.circ(112+k*34,216,15,'#ffffff',.85); l.ell(112+k*34,250,26,14,'#ffffff',.85)
    x=190+34*(len(cols)-1); l.text(name,x,226,54,'#ffffff'); l.text(sub,x,278,34,'#8fa5b0','Poppins',0)
def layer(fn): l=lay(); fn(l); return l.arr()
def pop(im,a,k,cx,cy,dy=0):
    if k<=0: return
    s=out(k); over(im,cv2.warpAffine(a,np.float32([[s,0,cx*(1-s)],[0,s,cy*(1-s)+dy]]),(W,H),flags=cv2.INTER_LINEAR) if s<.999 or dy else a)
def chatbase(fn): l=lay(); l.rect(0,0,W,H,BG); l.glow(540,800,1100,'#2f6478',.45); B0=l.rgb(); return B0,layer(fn)
def thumb(im,P,y,s=.36): 
    a=P[0][1][304:1194,30:1040]; a=cv2.resize(a,(int(1010*s),int(890*s)),interpolation=cv2.INTER_AREA); h,w=a.shape[:2]; b=np.dstack([a[:,:,::-1],np.full((h,w),255,np.uint8)]); return b
G4=lambda l:head(l,'Klasse 4b','Mia, Tim, Sarah, Jonas …',['#c9705a','#5a9ac9','#c9a45a'])
JO=lambda l:head(l,'Jonas','online',['#5f7fae'])
def group():
    B0,HD=chatbase(G4); th=thumb(None,photo('a',label=True),0); t0=T0('group'); q=ls(idx('group')+1)-t0; h=th.shape[0]
    m=lay(); m.rect(1010-th.shape[1]-32,350,th.shape[1]+32,h+118,'#1f7a64',r=30); m.text('Wer ist das?',1010-th.shape[1]+6,350+h+82,54,'#ffffff','Poppins',0); M=m.arr(); over_=M; b=th
    M[366:366+h,1010-th.shape[1]-16:1010-16]=b
    A=[(layer(lambda l:bub(l,790,['Keine Ahnung.'],who='Mia',col='#ff9f8a')),.0),(layer(lambda l:bub(l,995,['Nie gesehen.'],who='Tim',col='#8ac6ff')),.9),(layer(lambda l:bub(l,1200,['War der bei uns?'],who='Sarah',col='#ffd98a')),1.8)]; t1=sw('Keine')-t0-.1
    def f(t,d):
        im=B0.copy(); up=-(200*ease((t-t1-.8)/.4)); pop(im,M,(t-.15)/.3,990,600,up)
        for a,z in A: pop(im,a,(t-t1-z)/.25,80,1000,up)
        over(im,HD); return zoom(im,1.02+.05*ease(t/d),.5,.45)
    return f
def jonas():
    B0,HD=chatbase(JO); t0=T0('jonas'); q=ls(idx('jonas')+1)-t0; a=layer(lambda l:bub(l,470,['Lösch das Foto,'],size=86)); b=layer(lambda l:bub(l,690,['bevor er merkt,','dass du ihn siehst.'],size=78)); z=sw('bevor')-t0-.1; rd=lay(); rd.glow(540,760,900,'#c23a2a',.4); RD=rd.rgb()
    def f(t,d):
        im=cv2.addWeighted(B0,1,RD,.9*ease((t-q)/1.2),0)
        if t<q-.1:
            l=L(W,140); l.rect(60,10,220,110,'#2a3a45',r=50)
            for i in range(3): l.circ(120+i*50,65-10*max(0,math.sin(t*8-i*.8)),14,'#9fb4be')
            over(im,l.arr(),0,470)
        pop(im,a,(t-q+.1)/.22,80,520); pop(im,b,(t-z)/.22,80,740); over(im,HD); return zoom(im,1.+.14*ease((t-q)/2.6),.35,.4)
    return f
def move():
    A,B_=photo('a'),photo('b'); q=sw('jetzt',)-T0('move') if 0 else ls(idx('move')+1)-T0('move')+.12; x2,y2=pos(*P2)
    def f(t,d):
        if t<q-.16: return cam(A,*path(t,[(0,540,740,1.02),(.8,bx,by+60,2.1,1.6)]))
        if t<q: return np.zeros((H,W,3),np.uint8) if int(t*30)%2 else cold(cam(A,bx,by+60,2.2,dx=30),.8)
        im=cam(B_,*path(t,[(0,(bx+x2)/2,by+90,2.1),(q+.3,x2,y2,3.3,1.5)]),dx=14*math.exp(-(t-q)*7)*math.sin(t*80)); im=cold(im,.45)
        ring(im,540+(x2-540)*0,740,200,(t-q-1.3)/.5,'#ff5a48'); return im
    return f
def lids(im,k):         # Augenlider, 0 offen .. 1 zu
    if k<=0: return im
    l=lay(); y=int(H*.5*k)
    for s in(0,1): l.c.save(); l.c.translate(0,H if s else 0); l.c.scale(1,-1 if s else 1); l.c.move_to(0,0); l.c.line_to(W,0); l.c.line_to(W,y*.75); l.c.curve_to(W*.7,y*1.12+20*k,W*.3,y*1.12+20*k,0,y*.75); l.c.close_path(); l.c.restore(); l.fill('#050303')
    over(im,l.arr()); return im
def blink():
    B_,C1,C2=photo('b'),photo('c'),photo('c','wide'); t0=T0('blink'); q=sw('plötzlich')-t0-.1; s=ls(idx('blink')+1)-t0+.3; x2,y2=pos(*P2); x3,y3=pos(*P3)
    def f(t,d):
        k=max(0,1-abs(t-q)/.22)*1.15; k=min(1,k)
        if t<q: im=cam(B_,x2,y2+80,1.7+.1*t)
        else:
            x,y,z=path(t,[(q,(x3+mx)/2,y3-20,2.2),(q+.9,x3,y3,4.2,1.5),(s,x3,y3+6,5.6,1.4)]); im=cam(C1,x,y,z)
            if t>s: im=mix(im,cam(C2,x,y,z),(t-s)/.35)
        im=cold(im,.35+.35*ease((t-s)/.8)); return lids(im,k)
    return f
def delete():
    P=photo('c','wide'); F=P[0][1]; x3,y3=pos(*P3); l=lay(); l.rect(130,560,820,420,'#000000',.4,r=54); l.rect(120,545,840,420,'#f4f5f7',r=54); l.text('Foto löschen?',540,665,64,'#17202a','Poppins',1,1,'c'); l.rect(165,750,350,140,'#d5dae0',r=40); l.text('Zurück',340,840,52,'#3a4652','Poppins',1,1,'c'); l.rect(565,750,350,140,'#d8362c',r=40); l.text('Löschen',740,840,52,'#ffffff','Poppins',1,1,'c'); D=l.arr(); dkb=darkbg('#8a3a30',.35); t0=T0('delete'); 
    def f(t,d):
        per=max(.75,d/5.2); n=int(t/per); u=t-n*per; z=1.+.42*min(n,5); 
        x=lerp(540,x3,min(1,n*.3)); y=lerp(740,y3,min(1,n*.3)); im0=cold(cam(P,x,y,z,dx=6*math.sin(t*50)*(n/5)),.3+.1*min(n,4)); g=.34*per/.75
        if u<g+.1:
            im=cv2.convertScaleAbs(im0,alpha=.75); over(im,D); k=(u-g*.55)/.18
            if k>0: q=L(300,300); q.circ(150,150,40+90*out(k),'#ffffff',.6*(1-min(1,k))); over(im,q.arr(),590,670)
            return im
        k=(u-g-.1)/(per-g-.1)
        if k<.45: s=1-out(k/.45); a=zoom(im0,max(.02,s),.5,.45); a[:]=0 if s<.05 else a; m=dkb.copy(); hh=int(H*s); ww=int(W*s); y0=int(H*.45*(1-s)); x0=int(W*.5*(1-s)); 
        else: s=out((k-.45)/.4); m=dkb.copy(); hh=int(H*s); ww=int(W*s); y0=int(H*.45*(1-s)); x0=int(W*.5*(1-s))
        if ww>8 and hh>8: r=cv2.resize(im0,(ww,hh),interpolation=cv2.INTER_AREA); m[y0:y0+hh,x0:x0+ww]=r
        return m
    return f
def jonas2():
    B0,HD=chatbase(JO); t0=T0('jonas2'); q=sw('Dann')-t0-.1; m=layer(lambda l:bub(l,440,['Er lächelt.','Was soll ich tun?'],True,size=66)); a=layer(lambda l:bub(l,780,['Dann ist es','zu spät.'],size=104)); rd=lay(); rd.glow(420,900,900,'#c23a2a',.5); RD=rd.rgb(); m0=sw('lächelt,')-t0-.8
    def f(t,d):
        im=cv2.addWeighted(B0,1,RD,ease((t-q)/.8),0); pop(im,m,(t-m0)/.25,990,520)
        if m0+.9<t<q:
            l=L(W,140); l.rect(60,10,220,110,'#2a3a45',r=50)
            for i in range(3): l.circ(120+i*50,65-10*max(0,math.sin(t*8-i*.8)),14,'#9fb4be')
            over(im,l.arr(),0,780)
        pop(im,a,(t-q)/.2,80,860); over(im,HD); return zoom(im,1.+.02*t/d+.05*ease((t-q)/1.5),.45,.45)
    return f
def morning():
    P=photo('d','smile'); t0=T0('morning'); q=ls(idx('morning')+1)-t0; g=lay(); g.glow(150,150,1300,'#ffd98a',.4); G=g.rgb()
    def f(t,d):
        im=cam(P,*path(t,[(0,540,740,1.18),(.1,540,740,1.02,2.2),(q,mx,my+20,3.1,1.6),(q+1.8,mx,my+30,3.8,2.4)])); return cv2.addWeighted(im,1,G,.8*(1-.6*ease((t-q)/1.5)),0)
    return f
def group2():
    B0,HD=chatbase(G4); t0=T0('group2'); q=ls(idx('group2')+1)-t0-.1; th=thumb(None,photo('d','smile',label=True),0,.42); h,w=th.shape[:2]; m=lay(); m.rect(60,360,w+32,h+70,'#2a3a45',r=30); m.text('Mia',84,408,38,'#ff9f8a'); M=m.arr(); M[424:424+h-10,76:76+w]=th[:h-10]; a=layer(lambda l:bub(l,850,['Wer ist eigentlich','das Kind ganz hinten?'],who='Mia',col='#ff9f8a',size=70))
    def f(t,d): im=B0.copy(); pop(im,M,(t-.4)/.3,80,560); pop(im,a,(t-q)/.25,80,960); over(im,HD); return zoom(im,1.+.1*ease((t-q)/2),.4,.45)
    return f
def final():
    P=photo('d','smile'); t0=T0('final'); q=ls(idx('final')+1)-t0; z_=sw('bin')-t0
    def f(t,d):
        x,y,z=path(t,[(0,540,760,1.05),(.2,bx,by+120,2.2,2.4),(q-.1,bx,by+4,4.6,1.7),(z_+.3,bx,by+2,6.,2.6)]); im=cold(cam(P,x,y,z,dx=3*math.sin(t*31)*(t>z_)),.75*ease((t-q+.6)/1.5)); return cv2.convertScaleAbs(im,alpha=max(0,1-.9*ease((t-d+.7)/.7)))
    return f
SC=dict(photo=photo1,count=count,group=group,jonas=jonas,move=move,blink=blink,delete=delete,jonas2=jonas2,morning=morning,group2=group2,final=final)
