from scenes import *
def T0(n): return next(o[1] for o in order if o[0]==n)
def person(old,smile=0.,dark=0):
    l=L(W,3600); co='#1d2a30' if old else '#7a3038'
    l.rect(350,2300,170,1200,'#141a20'); l.rect(560,2300,170,1200,'#141a20'); l.rect(45,1828,990,640,co,r=40); l.rect(45,1820,990,60,co)
    if old: man(l,540,900,1.5); return l.arr()
    c=l.c; c.save(); c.translate(540,900); c.scale(1.5,1.5)
    c.move_to(-330,620); c.curve_to(-330,330,-230,265,-90,230); c.line_to(90,230); c.curve_to(230,265,330,330,330,620); c.close_path(); l.fill('#7a3038')
    l.poly([(-90,228),(0,268),(90,228),(60,190),(-60,190)],'#5c2229'); l.rect(-56,120,112,120,'#96694f')
    l.ell(-134,0,23,42,'#a5745a'); l.ell(134,0,23,42,'#a5745a')
    c.move_to(-133,-50); c.curve_to(-138,110,-80,192,0,196); c.curve_to(80,192,138,110,133,-50); c.curve_to(133,-190,-133,-190,-133,-50); l.fill('#c9926f')
    c.move_to(-146,-6); c.curve_to(-190,-250,190,-250,146,-6); c.curve_to(134,-84,96,-112,60,-100); c.curve_to(0,-84,-60,-120,-96,-92); c.curve_to(-130,-70,-134,-40,-146,-6); l.fill('#3a2720')
    for q in(-1,1):
        l.ell(q*54,-14,31,21,'#f4eee2'); l.circ(q*54,-13,13,'#0a0a0a'); l.circ(q*54+4,-18,3.5,'#ffffff'); l.line([(q*24,-52),(q*60,-60),(q*92,-46)],'#33221c',11)
    l.line([(0,-8),(-12,42),(12,46)],'#9c6a50',7)
    w=44+smile*52; u=smile*46
    c.move_to(-w,108-u); c.curve_to(-w*.5,108+u*.9,w*.5,108+u*.9,w,108-u)
    if smile>.25: c.curve_to(w*.5,108+u*.1,-w*.5,108+u*.1,-w,108-u); c.set_source_rgb(.96,.94,.88); c.fill_preserve()
    c.set_source_rgb(.36,.12,.11); c.set_line_width(7); c.set_line_cap(1); c.stroke()
    c.restore(); return l.arr()
def tint(a,k,rgb=(1,1,1)):       # darken a BGRA layer, keep alpha
    b=a.copy().astype(np.float32); 
    for i in range(3): b[:,:,i]*=k*rgb[2-i]
    return b.clip(0,255).astype(np.uint8)
def place(im,a,x,y,s,al=1.):     # layer drawn around (540,900) -> centre x,y scale s
    M=np.float32([[s,0,x-540*s],[0,s,y-900*s]]); over(im,cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA if s<.6 else cv2.INTER_LINEAR),0,0,al)
def hallbase(k,glow=None,ga=.3):
    a=lay(); corridor(a); b=cv2.convertScaleAbs(a.rgb(),alpha=k)
    if glow: m=lay(); m.glow(540,900,800,glow,ga); b=cv2.add(b,m.rgb())
    return b
def insidebase(k,gapk=1):
    a=lay(); room(a,'#1a3036','#22424a','#2c2322','#0a090a',1330); door(a,250,250,580,1080,False,'#4d3b33','#3a2c26'); boltdraw(a,650,700,.8,1); b=cv2.convertScaleAbs(a.rgb(),alpha=k)
    g=lay(); g.rect(250,1322,580,12,'#ffd48a'); g.glow(540,1335,560,'#ffb95e',.8,.35); g.circ(540,444,11,'#ffe0a0'); g.glow(540,444,150,'#ffc670',.8); return b,g.rgb()
def phonelay(mode):
    l=lay(); l.rect(270,300,540,960,'#1b1d21',r=70); l.rect(292,322,496,916,'#05070a',r=54)
    if mode!='off':
        l.c.save(); l.c.rectangle(292,322,496,916); l.c.clip(); l.grad(292,376,496,810,'#20333f','#0b1116')
        l.circ(540,560,84,'#33505f'); l.circ(540,536,30,'#8fb2c0'); l.ell(540,604,52,30,'#8fb2c0')
        l.text('Ich',540,745,96,'#ffffff','Poppins',1,1,'c')
        if mode=='ring': l.text('Eingehender Anruf',540,812,38,'#a9c0ca','Poppins',0,1,'c'); l.circ(410,1040,58,'#d8433a'); l.circ(670,1040,58,'#3fae5a')
        else: l.circ(540,1080,58,'#d8433a')
        l.c.restore()
    r=random.Random(8); cx,cy=650,470
    for i in range(13):
        a=i*math.tau/13+r.random()*.3; p=[(cx,cy)]; d=0
        while d<620:
            d+=r.randint(50,130); a+=r.uniform(-.22,.22); q=(cx+d*math.cos(a),cy+d*math.sin(a))
            if not(296<q[0]<784 and 326<q[1]<1234): break
            p.append(q)
        if len(p)>1: l.line(p,'#dfeaf0',2.6,.75)
    for rr in(34,78): l.c.new_sub_path(); l.c.arc(cx,cy,rr,0,5.4); l.c.set_source_rgba(.88,.93,.95,.5); l.c.set_line_width(2.2); l.c.stroke()
    return l.arr()
def darkbg(c='#3d6d86',a=.35): l=lay(); l.grad(0,0,W,H,'#0b1519','#050809'); l.glow(540,780,900,c,a); return l.rgb()
def notescene(rows,start,cols=None,size=112):
    B0=table(lay()); p=lay(); p.c.save(); p.c.translate(540,790); p.c.rotate(-.045); paper(p,-385,-400,770,790,'#f5ecd2')
    for i in range(8): p.line([(-385,-290+i*90),(385,-290+i*90)],'#8fb0b8',3,.6)
    p.line([(-310,-400),(-310,390)],'#d36a5e',3,.6); p.c.restore(); P=p.arr(); R=[]
    for j,(tx,q) in enumerate(rows):
        n=lay(); n.c.translate(540,790); n.c.rotate(-.045); n.text(tx,-280,-180+j*150,size,(cols or ['#16244f']*9)[j],'Caveat'); R.append((n.arr(),q-start))
    return B0,P,R
def drawnote(im,P,R,t):
    over(im,P,0,(1-out(t/.5))*700)
    for r,q in R:
        k=(t-q)/.5
        if k>0: over(im,r[:,:int(200+800*min(1,k))])
