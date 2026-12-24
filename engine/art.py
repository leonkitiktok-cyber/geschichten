import cairocffi as C, numpy as np, cv2, math, random
W,H=1080,1920
def hx(s): s=s.lstrip('#'); return tuple(int(s[i:i+2],16)/255 for i in (0,2,4))
class L:
    def __init__(s,w=W,h=H): s.s=C.ImageSurface(C.FORMAT_ARGB32,w,h); s.c=C.Context(s.s); s.w=w;s.h=h
    def fill(s,c,a=1): s.c.set_source_rgba(*hx(c),a); s.c.fill()
    def rect(s,x,y,w,h,c,a=1,r=0):
        k=s.c
        if r:
            k.new_sub_path()
            for cx,cy,q in((x+w-r,y+r,-1),(x+w-r,y+h-r,0),(x+r,y+h-r,1),(x+r,y+r,2)): k.arc(cx,cy,r,q*math.pi/2,(q+1)*math.pi/2)
            k.close_path()
        else: k.rectangle(x,y,w,h)
        s.fill(c,a)
    def poly(s,p,c,a=1):
        s.c.move_to(*p[0]); [s.c.line_to(*q) for q in p[1:]]; s.c.close_path(); s.fill(c,a)
    def circ(s,x,y,r,c,a=1): s.c.new_sub_path(); s.c.arc(x,y,r,0,7); s.fill(c,a)
    def ell(s,x,y,rx,ry,c,a=1):
        s.c.save(); s.c.translate(x,y); s.c.scale(rx,ry); s.c.arc(0,0,1,0,7); s.c.restore(); s.fill(c,a)
    def line(s,p,c,w,a=1):
        s.c.move_to(*p[0]); [s.c.line_to(*q) for q in p[1:]]; s.c.set_source_rgba(*hx(c),a); s.c.set_line_width(w); s.c.set_line_cap(1); s.c.set_line_join(1); s.c.stroke()
    def grad(s,x,y,w,h,c1,c2,a1=1,a2=1):
        g=C.LinearGradient(0,y,0,y+h); g.add_color_stop_rgba(0,*hx(c1),a1); g.add_color_stop_rgba(1,*hx(c2),a2); s.c.set_source(g); s.c.rectangle(x,y,w,h); s.c.fill()
    def glow(s,x,y,r,c,a=1,sy=1):
        s.c.save(); s.c.translate(x,y); s.c.scale(1,sy); g=C.RadialGradient(0,0,0,0,0,r)
        for q in range(9): z=q/8; g.add_color_stop_rgba(z,*hx(c),a*(1-z)**2)
        s.c.set_source(g); s.c.arc(0,0,r,0,7); s.c.fill(); s.c.restore()
    def text(s,t,x,y,size,c,font='Poppins',bold=1,a=1,al='l'):
        s.c.select_font_face(font,0,bold); s.c.set_font_size(size); e=s.c.text_extents(t)
        if al=='c': x-=e[4]/2
        s.c.move_to(x,y); s.c.set_source_rgba(*hx(c),a); s.c.show_text(t); return e[4]
    def arr(s):
        s.s.flush(); return np.frombuffer(s.s.get_data(),np.uint8).reshape(s.h,s.w,4).copy()   # BGRA premult
    def rgb(s): return cv2.cvtColor(s.arr(),cv2.COLOR_BGRA2RGB)
CB,CM,CD,CT='#c98d4e','#a87038','#6d4522','#e6c794'
def box(l,x,y,w,h,label=True,sh=True):          # closed, x centre, y bottom
    d=h*.34; X=x-w/2; Y=y-h
    l.ell(x,y+4 if sh else y-4,w*(.62 if sh else .49),26 if sh else 8,'#000000',.55)
    l.poly([(X,Y),(X+w,Y),(X+w-w*.09,Y-d),(X+w*.09,Y-d)],'#d9a263')
    l.grad(X,Y,w,h,CB,CM); 
    l.poly([(x-w*.07,Y),(x+w*.07,Y),(x+w*.057,Y-d),(x-w*.057,Y-d)],CT); l.rect(x-w*.07,Y,w*.14,h*.3,CT)
    l.line([(X,Y),(X+w,Y)],CD,3,.6)
    if label:
        a,b=X+w*.6,Y+h*.45; l.rect(a,b,w*.32,h*.4,'#f4efe4')
        for i in range(3): l.rect(a+w*.03,b+h*(.05+.06*i),w*(.2-.04*i),h*.025,'#444444')
        for i in range(16): l.rect(a+w*.03+i*w*.016,b+h*.25,w*(.004+.006*((i*7)%3)/2),h*.1,'#222222')
def obox(back,front,x,y,w,h,op=1.0):    # open box; flaps angle op 0..1
    X=x-w/2;Y=y-h; d=h*.32
    back.ell(x,y+4,w*.62,30,'#000000',.55)
    back.poly([(X,Y),(X+w,Y),(X+w*.91,Y-d),(X+w*.09,Y-d)],'#2a1809')
    back.poly([(X+w*.09,Y-d),(X+w*.91,Y-d),(X+w*.94,Y-d-h*.32*op),(X+w*.06,Y-d-h*.32*op)],CM)
    front.grad(X,Y,w,h,CB,CM)
    th=math.pi*(op*.78); fl=w*.36
    for s in(-1,1):
        bx=x+s*w/2; tx=bx-s*fl*math.cos(th); ty=Y-fl*.62*math.sin(th)
        front.poly([(bx,Y),(bx-s*w*.09,Y-d),(tx-s*w*.05,ty-d*.8),(tx,ty)],'#dba566' if s<0 else '#b97d42')
    front.line([(X,Y),(X+w,Y)],CD,3,.5); front.rect(x-w*.07,Y,w*.14,h*.26,CT)
def door(l,x,y,w,h,outside=True,col='#2f5a5e',dk='#234548'):
    l.rect(x-26,y-26,w+52,h+26,'#15282c'); l.rect(x,y,w,h,col)
    for (a,b,c,d) in((.12,.3,.76,.24),(.12,.6,.76,.33)):
        l.rect(x+w*a,y+h*b,w*c,h*d,dk,r=8); l.rect(x+w*a+8,y+h*b+8,w*c-8,h*d-8,col,.55,r=8)
    l.circ(x+w/2,y+h*.18,19,'#b48a4a'); l.circ(x+w/2,y+h*.18,11,'#0a0f12')
    hxp=x+w*.9 if outside else x+w*.1
    l.rect(hxp-15,y+h*.5,30,110,'#b48a4a',r=14); s=-1 if outside else 1
    l.rect(min(hxp,hxp+s*90),y+h*.5+24,90,20,'#d8b06a',r=10)
def noise():
    n=np.random.default_rng(4).normal(0,1,(H+64,W+64)).astype(np.float32); n=cv2.GaussianBlur(n,(3,3),.7)*2*5
    return n
VIG=None
def vig():
    y,x=np.mgrid[0:H,0:W].astype(np.float32); r=np.sqrt(((x-W/2)/(W*.78))**2+((y-H*.46)/(H*.66))**2)
    v=np.clip(1.08-r**2.4*.62,0.25,1); return cv2.merge([(v*255/1.0).clip(0,255).astype(np.uint8)]*3)
def over(img,la,dx=0,dy=0,al=1.0):      # composite BGRA premult onto RGB crop
    h,w=la.shape[:2]; x0,y0=int(dx),int(dy); X0,Y0=max(0,x0),max(0,y0); X1,Y1=min(W,x0+w),min(H,y0+h)
    if X1<=X0 or Y1<=Y0: return
    p=la[Y0-y0:Y1-y0,X0-x0:X1-x0]; r=img[Y0:Y1,X0:X1]
    rgb=cv2.cvtColor(p,cv2.COLOR_BGRA2RGB); a=cv2.merge([p[:,:,3]]*3)
    if al<1: rgb=cv2.convertScaleAbs(rgb,alpha=al); a=cv2.convertScaleAbs(a,alpha=al)
    img[Y0:Y1,X0:X1]=cv2.add(cv2.multiply(r,255-a,scale=1/255),rgb)
def zoom(img,z,cx=.5,cy=.42,dx=0,dy=0):
    M=np.float32([[z,0,cx*W*(1-z)+dx],[0,z,cy*H*(1-z)+dy]]); return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
def out(t): t=min(1,max(0,t)); return 1-(1-t)**3
def mix(a,b,k): k=min(1,max(0,k)); return cv2.addWeighted(a,1-k,b,k,0)
