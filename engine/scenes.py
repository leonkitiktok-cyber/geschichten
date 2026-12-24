from art import *
import json
T=json.load(open('t.json')); LN=T['lines']
def ls(i): return LN[i][2]
order=[];
for i,l in enumerate(LN):
    if not order or order[-1][0]!=l[0]: order.append([l[0],l[2],l[3]])
    else: order[-1][2]=l[3]
order[0][1]=0
def sw(n):  # start time of nth word overall matching text
    return next(w[1] for w in T['words'] if w[0].startswith(n))
def room(l,wall1,wall2,fl1,fl2,fy=1240):
    l.grad(0,0,W,fy,wall1,wall2); l.grad(0,fy,W,H-fy,fl1,fl2); l.rect(0,fy-34,W,34,'#0c1a1e')
def lay(): return L()
def s_door():
    a=lay(); room(a,'#17343a','#285057','#3b3230','#0d0c0e'); 
    door(a,300,330,480,910); a.text('7',540,455,50,'#d8b06a','Poppins',1,1,'c')
    a.poly([(210,1300),(870,1300),(960,1410),(120,1410)],'#5a3f3a'); a.poly([(232,1310),(848,1310),(924,1398),(156,1398)],'#6d4d45')
    li=lay(); li.glow(540,120,1150,'#ffcf87',.42); li.glow(540,60,360,'#fff0cc',.75)
    A=cv2.add(a.rgb(),li.rgb()); boxes=[]
    for (x,y,w,h) in((540,1385,430,270),(490,1120,320,190),(560,935,230,140)):
        b=L(W,H); box(b,x,y,w,h,sh=(y>1300)); boxes.append(b.arr())
    ts=[.25,sw('jedes')-.1,sw('Nächstes')-.1]
    def f(t,d):
        im=A.copy(); s=0
        for b,q in zip(boxes,ts):
            k=(t-q)/.22
            if k>0: over(im,b,0,-900*(1-min(1,k)**1.7) if k<1 else 0)
            if 0<t-q-.22<.3: s=9*(1-(t-q-.22)/.3)*math.sin(t*90)
        return zoom(im,1+.10*ease(t/d),.5,.55,0,s)
    return f
def table(l,c='#ffcf87'):
    l.grad(0,0,W,1200,'#101f26','#1d3a42'); l.grad(0,1200,W,720,'#4a3126','#120c0b'); l.line([(0,1202),(W,1202)],'#7a5540',5)
    g=lay(); g.glow(540,760,900,c,.38); return cv2.add(l.rgb(),g.rgb())
def openscene(item,ih):
    B=table(lay()); bk,fr=lay(),lay(); obox(bk,fr,540,1330,640,380,1); over(B,bk.arr()); F=fr.arr(); I=item.arr()
    gl=lay(); gl.glow(540,720,520,'#ffd28a',.55); G=gl.rgb()
    def f(t,d):
        im=B.copy(); k=out((t-.15)/.7); y=(1-k)*430+8*math.sin(t*2.2)
        im=cv2.addWeighted(im,1,G,k*.9,0); over(im,I,0,y); over(im,F)
        return zoom(im,1.0+.09*ease(t/d),.5,.45)
    return f
def bulb(l,x,y,s=1,on=False):
    l.c.save(); l.c.translate(x,y); l.c.scale(s,s)
    l.circ(0,-60,130,'#ffe9b8' if on else '#dfe9e6',.95 if on else .38); l.poly([(-88,34),(88,34),(52,110),(-52,110)],'#ffe9b8' if on else '#dfe9e6',.95 if on else .38)
    l.line([(-34,110),(-34,0),(-52,-60),(-20,-30),(0,-66),(20,-30),(52,-60),(34,0),(34,110)],'#ff9d2e' if on else '#c07a2c',7)
    for i in range(4): l.rect(-54+i*3,110+i*26,108-i*6,20,'#a9a79d' if i%2 else '#c9c6ba',r=8)
    l.ell(0,218,24,12,'#333333'); l.ell(-52,-112,22,40,'#ffffff',.6); l.c.restore()
def s_bulb(): i=lay(); bulb(i,540,720,1.25); return openscene(i,0)
def s_candle():
    i=lay()
    for x,h,w in((400,330,92),(540,420,100),(680,290,92)):
        i.grad(x-w/2,980-h,w,h+60,'#f6e7c8','#cdb48a'); i.ell(x,980-h,w/2,13,'#fff6e0'); i.line([(x,980-h),(x+4,980-h-38)],'#2b2017',7)
    i.rect(340,890,400,60,'#8c3b2e'); i.line([(340,890),(740,890)],'#b9574a',4)
    return openscene(i,0)
def corridor(l,c1='#1c3a40',c2='#10262b'):
    l.rect(0,0,W,H,'#0b171b'); v=[(330,520),(750,520),(750,1090),(330,1090)]
    l.poly([(0,0),(W,0),v[1],v[0]],'#22424a'); l.poly([(0,0),v[0],v[3],(0,1640)],c1); l.poly([(W,0),v[1],v[2],(W,1640)],c2)
    l.poly([(0,1640),v[3],v[2],(W,1640),(W,H),(0,H)],'#4a3530'); l.poly(v,'#2a525a')
    l.poly([(250,1920),(450,1090),(630,1090),(830,1920)],'#7a3f36'); l.poly([(300,1920),(466,1090),(614,1090),(780,1920)],'#8d4b40')
    l.poly([(80,440),(230,560),(230,1235),(80,1495)],'#16292e'); l.poly([(1000,440),(850,560),(850,1235),(1000,1495)],'#0c1c20')
    l.rect(455,640,170,450,'#1b3338'); l.circ(600,870,9,'#d8b06a')
def s_lamp():
    a=lay(); corridor(a); base=a.rgb(); dark=cv2.convertScaleAbs(base,alpha=.3)
    g=lay(); g.glow(540,470,1050,'#ffc670',.75); lit=cv2.add(base,g.rgb())
    def lamp(on):
        l=lay(); l.line([(540,0),(540,330)],'#0a0a0a',8); bulb(l,540,0,.01); l.c.save(); l.c.translate(540,470); l.c.rotate(math.pi); l.c.translate(-540,-470); bulb(l,540,490,.62,on); l.c.restore(); return l.arr()
    on,off=lamp(True),lamp(False); over(lit,on); over(dark,off); q=sw('durch')-order[2][1]
    spark=lay(); spark.glow(540,500,700,'#fff3d0',1); SP=spark.rgb()
    def f(t,d):
        if t<q: k=1 if t<.5*q else (1 if (math.sin(t*41)+math.sin(t*67))>-.5 else .25); im=mix(dark,lit,k)
        else: im=cv2.addWeighted(dark,1,SP,max(0,1-(t-q)/.16),0)
        return zoom(im,1+.08*ease(t/d),.5,.4)
    return f
def s_city():
    r=random.Random(3); sky=lay(); sky.grad(0,0,W,1400,'#0a1526','#294257'); 
    for i in range(110): sky.circ(r.random()*W,r.random()*800,r.choice([1.5,2,3]),'#dfe8ef',r.random()*.7)
    sky.circ(830,330,74,'#efe6cc'); sky.glow(830,330,330,'#efe6cc',.35)
    dark=sky; groups=[lay() for _ in range(5)]; glows=[lay() for _ in range(5)]
    for row,(base,c) in enumerate(((1000,'#14242f'),(1250,'#0e1a23'),(1600,'#081118'))):
        x=-30
        while x<W:
            w=r.randint(130,230); h=r.randint(260,560)-row*20; y=base-h; dark.rect(x,y,w,H-y,c)
            if r.random()<.4: dark.rect(x+w*.4,y-50,8,50,c)
            g=min(4,int(max(0,x)/W*5)); s=26+row*6
            for wy in range(int(y+34),H if row==2 else base+150,int(s*2.1)):
                for wx in range(int(x+20),int(x+w-s-8),int(s*1.75)):
                    if r.random()<.55: groups[g].rect(wx,wy,s,s*1.2,r.choice(['#ffcf7a','#ffbb55','#ffe3ab']))
                    else: dark.rect(wx,wy,s,s*1.2,'#1b2c38',.6)
            glows[g].glow(x+w/2,base-120,320,'#ffb04a',.14); x+=w+r.randint(-6,12)
    D=dark.rgb(); GR=[g.arr() for g in groups]; GL=[g.rgb() for g in glows]; q=sw('Viertel')-order[4][1]-.15
    def f(t,d):
        im=D.copy()
        for i in range(5):
            tt=q+[2,0,3,1,4][i]*.2
            if t<tt or (tt+.07<t<tt+.11): im=cv2.add(im,GL[i]); over(im,GR[i])
        return zoom(im,1.1-.08*ease(t/d),.5,.45)
    return f
def paper(l,x,y,w,h,c='#f3ecdc'): l.rect(x+16,y+20,w,h,'#000000',.35); l.rect(x,y,w,h,c)
def s_label():
    a=lay(); a.grad(0,0,W,H,CB,'#7d4f26')
    for i in range(0,H,26): a.line([(0,i),(W,i)],'#6d4522',2,.18)
    a.rect(0,150,W,130,CT,.75); paper(a,110,400,860,800); I='#1c1a18'
    a.text('ABSENDER',165,490,40,'#8a8172'); a.text('Jonas Weber',165,580,82,I); a.text('Lindenweg 7, 3. Stock',165,655,50,I,'Poppins',0)
    a.line([(165,705),(915,705)],I,4); a.text('EMPFÄNGER',165,775,40,'#8a8172'); a.text('Jonas Weber',165,850,60,I); a.text('Lindenweg 7, 3. Stock',165,912,42,I,'Poppins',0)
    a.line([(165,955),(915,955)],I,4); a.text('VERSANDT AM',165,1020,36,'#8a8172'); a.text('14.01.2037',165,1122,92,I)
    r=random.Random(5); x=690
    while x<910: w=r.choice([4,7,11]); a.rect(x,1000,w,130,I); x+=w+r.choice([5,8])
    B=a.rgb(); t0=order[5][1]; q1=ls(8)-t0; q2=ls(9)-t0; q3=ls(10)-t0
    sh=lay(); sh.glow(420,560,900,'#ffffff',1); M=cv2.convertScaleAbs(sh.rgb(),alpha=.55,beta=115)
    def f(t,d):
        im=B.copy(); s=0
        n=lay()
        if t>q1: k=out((t-q1)/.35); n.line([(165,600),(165+545*k,600)],'#d33a2c',12)
        if t>q2:
            k=out((t-q2)/.5); n.c.save(); n.c.translate(428,1088); n.c.scale(310,78); n.c.arc(0,0,1,-2,-2+6.5*k); n.c.restore(); n.c.set_source_rgba(*hx('#d33a2c')); n.c.set_line_width(12); n.c.stroke()
        if t>q1: over(im,n.arr())
        im=cv2.multiply(im,M,scale=1/255)
        z=1+.06*t/d+.42*ease((t-q3+.1)/1.0); return zoom(im,z,.36,.5)
    return f
def boltdraw(l,x,y,s=1,closed=0.,sh=True):
    l.c.save(); l.c.translate(x,y); l.c.scale(s,s)
    if sh: l.rect(-262,-82,540,190,'#000000',.35,r=20)
    l.rect(-270,-95,400,190,'#7d868a',r=18); l.rect(-262,-88,384,176,'#9aa4a8',r=14); l.rect(170,-95,100,190,'#7d868a',r=18); l.rect(177,-88,86,176,'#9aa4a8',r=14)
    b=-300+closed*120
    l.rect(b,-32,430,64,'#4e575b',r=30); l.rect(b+6,-26,418,22,'#c9d2d5',.8,r=11); l.rect(b+130,-70,44,140,'#5c666a',r=20); 
    for p in(-190,70): l.rect(p,-66,46,132,'#87918f',r=10); 
    for p,q in((-240,-66),(-240,66),(100,-66),(100,66),(246,-66),(246,66)): l.circ(p,q,11,'#4e575b'); l.line([(p-6,q-6),(p+6,q+6)],'#242a2c',3)
    l.c.restore()
def s_bolt(): i=lay(); boltdraw(i,545,800,1.12,0,False); return openscene(i,0)
def s_note():
    B=table(lay()); p=lay(); p.c.save(); p.c.translate(540,790); p.c.rotate(-.045); paper(p,-385,-400,770,790,'#f5ecd2')
    for i in range(8): p.line([(-385,-290+i*90),(385,-290+i*90)],'#8fb0b8',3,.6)
    p.line([(-310,-400),(-310,390)],'#d36a5e',3,.6); p.c.restore(); P=p.arr(); t0=order[7][1]
    rows=[('Bau ihn heute',ls(13)),('noch ein.',sw('noch')),('Mach nachts',sw('mach')),('nicht auf.',sw('auf,')),('EGAL, wer klingelt.',sw('egal,'))]
    R=[]
    for j,(tx,q) in enumerate(rows):
        n=lay(); n.c.translate(540,790); n.c.rotate(-.045); n.text(tx,-275,-212+j*125,122 if j<4 else 88,'#16244f' if j<4 else '#b32a20','Caveat')
        R.append((n.arr(),q-t0))
    def f(t,d):
        im=B.copy(); y=(1-out(t/.5))*700; over(im,P,0,y)
        for r,q in R:
            k=(t-q)/.45
            if k>0:
                x=int(200+800*min(1,k)); over(im,r[:,:x],0,0)
        return zoom(im,1+.1*ease(t/d),.5,.42)
    return f
def s_inside():
    a=lay(); room(a,'#1a3036','#22424a','#2c2322','#0a090a',1330); door(a,250,250,580,1080,False,'#4d3b33','#3a2c26')
    base=a.rgb(); B=cv2.convertScaleAbs(base,alpha=.62); b1=lay(); boltdraw(b1,650,700,.8,1); BO=b1.arr()
    m=lay(); m.glow(650,640,900,'#6fa6c4',.3); B=cv2.add(B,m.rgb())
    gap=lay(); gap.rect(250,1322,580,12,'#ffd48a'); gap.glow(540,1335,520,'#ffb95e',.7,.35); gap.circ(540,444,11,'#ffe0a0'); gap.glow(540,444,130,'#ffc670',.8); G=gap.rgb()
    clk=lay(); clk.rect(330,110,420,150,'#07090a',r=26); clk.text('03:00',540,226,120,'#ff5340','Poppins',1,1,'c'); clk.glow(540,185,330,'#ff3a28',.35); CK=clk.arr()
    t0=order[8][1]; q=ls(15)-t0; ring=[LN[15][3]-t0-1.75,LN[15][3]-t0-.85]
    def f(t,d):
        im=B.copy()
        over(im,BO,(1-out(t/.35))*500,0)
        s=0
        if t>q: im=cv2.convertScaleAbs(im,alpha=.6); over(im,CK,0,30)
        for r in ring:
            if t>r: s+=8*math.exp(-(t-r)*7)*math.sin(t*95)
        if t>ring[0]-.05: im=cv2.add(im,G)
        return zoom(im,1+.05*t/d+.12*ease((t-ring[0])/1.6),.5,.24,s,0)
    return f
def man(l,x,y,s):
    l.c.save(); l.c.translate(x,y); l.c.scale(s,s); c=l.c
    c.move_to(-330,620); c.curve_to(-330,330,-230,265,-90,230); c.line_to(90,230); c.curve_to(230,265,330,330,330,620); c.close_path(); l.fill('#1d2a30')
    l.poly([(-90,228),(0,330),(90,228),(60,190),(-60,190)],'#0f181c'); l.rect(-58,120,116,130,'#8a6048')
    l.ell(-136,0,24,44,'#94684e'); l.ell(136,0,24,44,'#94684e')
    c.move_to(-135,-50); c.curve_to(-140,110,-85,190,0,194); c.curve_to(85,190,140,110,135,-50); c.curve_to(135,-190,-135,-190,-135,-50); l.fill('#b98261')
    c.move_to(-137,20); c.curve_to(-135,130,-85,212,0,216); c.curve_to(85,212,135,130,137,20); c.curve_to(110,70,70,72,0,68); c.curve_to(-70,72,-110,70,-137,20); l.fill('#8d8a86')
    l.ell(0,118,46,20,'#3a1c1a')
    c.move_to(-148,-10); c.curve_to(-190,-240,190,-240,148,-10); c.curve_to(130,-100,60,-120,10,-104); c.curve_to(-60,-124,-120,-90,-148,-10); l.fill('#a5a29d')
    for q in(-1,1):
        l.ell(q*56,-16,35,20,'#8a5b45'); l.ell(q*56,-14,29,19,'#f4eee2'); l.circ(q*54,-12,11,'#1a1a1a'); l.circ(q*54+4,-16,4,'#ffffff')
        l.line([(q*26,-52),(q*62,-66),(q*94,-50)],'#77736e',12); l.line([(q*30,14),(q*60,24),(q*84,14)],'#7e523e',5,.8)
    l.line([(0,-8),(-14,42),(12,46)],'#8a5b45',7); l.line([(-50,-88),(50,-88)],'#8a5b45',5,.7); l.line([(74,24),(100,66)],'#7a2f26',8)
    c.restore()
def peep(close):
    a=lay(); a.grad(0,0,W,H,'#7a7452','#2c2a22'); 
    for k in range(9): a.line([(540,760),(540+1500*math.cos(k*.7),760+1500*math.sin(k*.7))],'#1f1d17',5,.35)
    a.rect(430,560,220,330,'#3b4a42'); a.rect(446,576,188,314,'#2a3631'); a.poly([(0,1920),(400,890),(680,890),(1080,1920)],'#4b4334'); a.glow(540,330,560,'#fff0b8',.95)
    raw=a.rgb(); m=lay(); man(m,540,900 if not close else 905,1.0 if not close else 1.5); MA=m.arr()
    R=455; y,x=np.mgrid[0:H,0:W].astype(np.float32); dx,dy=(x-540)/R,(y-760)/R; r=np.sqrt(dx*dx+dy*dy); k=(.72+.5*r*r); mx,my=540+dx*R*k*1.0,760+dy*R*k
    mask=(np.clip((1.0-r)*28,0,1)*np.clip(1.25-r**3*.95,0,1)*255).clip(0,255).astype(np.uint8); MK=cv2.merge([mask]*3)
    ringl=lay(); ringl.rect(0,0,W,H,'#070a0c'); ringl.circ(540,760,520,'#4a3a1e'); ringl.circ(540,760,500,'#b48a4a'); ringl.circ(540,760,478,'#5d4522'); ringl.circ(540,760,458,'#000000'); RG=ringl.rgb()
    def f(t,d):
        im=raw.copy(); br=10*math.sin(t*7.5); lean=(ease((t)/1.0)*30 if close else (1-ease((t-1.2)/.7))*760)
        over(im,MA,3*math.sin(t*23) if close else 0,br+lean)
        im=cv2.remap(im,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        if math.sin(t*31)+math.sin(t*13)>1.75: im=cv2.convertScaleAbs(im,alpha=.6)
        im=cv2.add(cv2.multiply(im,MK,scale=1/255),RG)
        return zoom(im,1+(.12 if close else .08)*ease(t/d),.5,.396)
    return f
def s_hall():
    a=lay(); corridor(a); base=cv2.convertScaleAbs(a.rgb(),alpha=.3); m=lay(); m.glow(540,900,700,'#4f86a8',.28); base=cv2.add(base,m.rgb())
    fr=[]
    for i in range(24):
        l=lay(); bk,ft=lay(),lay(); obox(bk,ft,540,1200,360,220,.02+.98*i/23); b=bk.arr(); f_=ft.arr(); fr.append((b,f_))
    g=lay(); g.glow(540,930,560,'#ff5a36',.95); g.glow(540,960,230,'#ffd0a0',.8); G=g.rgb()
    t0=order[-1][1]; q=ls(len(LN)-1)-t0; cut=LN[-1][3]-t0-1.15
    def f(t,d):
        if t>cut:return np.zeros((H,W,3),np.uint8)
        k=ease((t-q-.1)/(cut-q-.1)); im=cv2.addWeighted(base,1,G,k*(.85+.15*math.sin(t*17)),0)
        b,fo=fr[min(23,int(k*23.99))]; dim=im
        over(im,b); im=cv2.addWeighted(im,1,G,k*.35,0); over(im,fo,2*math.sin(t*60)*k)
        return zoom(im,1+.5*ease(t/cut),.5,.56)
    return f
SC={'door':s_door,'bulb':s_bulb,'lamp':s_lamp,'candle':s_candle,'city':s_city,'label':s_label,'bolt':s_bolt,'note':s_note,'inside':s_inside,'peep':lambda:peep(0),'peep2':lambda:peep(1),'hall':s_hall}
END=2.2
