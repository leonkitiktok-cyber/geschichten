from more import *
ENDC=('Gänsehaut?','Folge für die nächste Geschichte')
BG='#0f1a22'
def bub(l,y,lines,mine=False,time='20:00',size=62):
    l.c.select_font_face('Poppins',0,0); l.c.set_font_size(size); w=max(l.c.text_extents(x)[4] for x in lines)+90; w=max(w,300); h=len(lines)*size*1.3+84; x=1010-w if mine else 70
    l.rect(x,y,w,h,'#1f6f5c' if mine else '#26353f',r=38)
    for i,t in enumerate(lines): l.text(t,x+45,y+size*1.12+20+i*size*1.3,size,'#ffffff','Poppins',0)
    l.text(time,x+w-40-88,y+h-22,32,'#9fb4be','Poppins',0); return h
def chrome(l,name='Unbekannt'):
    l.rect(0,0,W,330,'#17252e'); l.circ(130,235,56,'#3d5563'); l.circ(130,219,20,'#9fb8c4'); l.ell(130,264,34,20,'#9fb8c4'); l.text(name,215,232,56,'#ffffff'); l.text('+49 ···· ··· 418',215,286,36,'#8fa5b0','Poppins',0)
def base(name='Unbekannt'): l=lay(); l.rect(0,0,W,H,BG); l.glow(540,900,1100,'#2c5a6b',.35); return l
def layer(fn): l=lay(); fn(l); return l.arr()
def pop(im,a,k,cx,cy):      # bubble pops in
    if k<=0: return
    s=out(k); M=np.float32([[s,0,cx*(1-s)],[0,s,cy*(1-s)]]); over(im,cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR) if s<.999 else a)
def day(l,t,y): l.c.select_font_face('Poppins',0,0); l.c.set_font_size(36); w=l.c.text_extents(t)[4]+56; l.rect(540-w/2,y,w,58,'#1b2b35',r=29); l.text(t,540,y+42,36,'#9fb4be','Poppins',0,1,'c')
hd=layer(chrome)
def _b():
    l=lay(); l.grad(0,1110,W,110,'#0b151b','#0b151b',0,.9); l.rect(0,1220,W,260,'#0b151b',.9); l.grad(0,1480,W,110,'#0b151b','#0b151b',.9,0); return l.arr()
BAND=_b()
def chat():
    b=base(); day(b,'Heute',480); B0=b.rgb(); over(B0,hd); a=layer(lambda l:bub(l,600,['Gute Nacht, Papa.'],size=80)); q=ls(1)-.15
    def f(t,d):
        im=B0.copy()
        if t<q:
            l=L(W,140); l.rect(70,10,220,110,'#26353f',r=50)
            for i in range(3): l.circ(130+i*50,65-10*max(0,math.sin(t*7-i*.8)),14,'#9fb4be')
            over(im,l.arr(),0,600)
        pop(im,a,(t-q)/.25,90,640); return zoom(im,1+.05*t/d+.1*ease((t-q)/1.5),.4,.38)
    return f
def days():
    N=12; T=L(W,N*330+400)
    for i in range(N): day(T,['Montag','Dienstag','Mittwoch','Donnerstag','Freitag','Samstag','Sonntag'][i%7],i*330+20); bub(T,i*330+100,['Gute Nacht, Papa.'],size=70)
    A=T.arr(); B0=base().rgb()
    def f(t,d): im=B0.copy(); over(im,A,0,420-(N*330-1100)*ease(t/(d*.92))); over(im,BAND); over(im,hd); return im
    return f
def reply():
    B0=base().rgb(); over(B0,layer(lambda l:day(l,'Gestern',390))); a0=layer(lambda l:bub(l,470,['Gute Nacht, Papa.'])); a=layer(lambda l:bub(l,660,['Papa, bist du','böse auf mich?'],size=74)); m=layer(lambda l:bub(l,960,['Nein, mein Schatz.','Schlaf gut.'],True,'20:04',68)); i0=[l[0] for l in LN].index('reply'); t0=T0('reply'); q=ls(i0+1)-t0-.1; z=ls(i0+3)-t0-.1
    over(B0,a0); over(B0,hd)
    def f(t,d): im=B0.copy(); pop(im,a,(t-q)/.25,90,700); pop(im,m,(t-z)/.25,990,1000); return zoom(im,1+.05*t/d+.07*ease((t-q)/1.5),.5,.42)
    return f
def ph(mode,name,warm=False):
    b=darkbg('#c98a4a' if warm else '#3d6d86',.4); l=lay(); l.rect(270,300,540,960,'#1b1d21',r=70); l.rect(292,322,496,916,'#111c24',r=54); l.circ(540,560,84,'#4a5f6b'); l.circ(540,536,30,'#a9c0ca'); l.ell(540,604,52,30,'#a9c0ca'); l.text(name,540,745,62,'#ffffff','Poppins',1,1,'c'); l.circ(540,1080,58,'#d8433a'); P=l.arr(); s0=6 if mode==1 else 21
    def f(t,d):
        im=b.copy(); over(im,P); wave_(im,t); x=L(W,80); x.text(f'00:{int(t)+s0:02d}',540,55,40,'#a9c0ca','Poppins',0,1,'c'); over(im,x.arr(),0,945); return zoom(im,1+.12*ease(t/d),.5,.42)
    return f
def wave_(im,t):
    l=L(W,260)
    for i in range(25): h=6+70*abs(math.sin(t*6+i*1.7)*math.sin(t*3.7+i*.6))*(1-abs(i-12)/14); l.rect(328+i*17.2,130-h,9,2*h,'#ffc98a',r=4)
    over(im,l.arr(),0,740)
def frame():
    a=lay(); a.grad(0,0,W,1240,'#2a3a40','#3a4d52'); a.grad(0,1240,W,680,'#5a3d2c','#1c120d'); a.line([(0,1240),(W,1240)],'#86603f',6); a.rect(238,318,624,824,'#000000',.4); a.rect(220,300,624,824,'#a5793f'); a.rect(236,316,592,792,'#c99a58'); a.rect(272,352,520,720,'#f4ead4')
    c=a.c; c.save(); c.rectangle(312,392,440,640); c.clip(); a.grad(312,392,440,460,'#f3a35c','#ffd9a0'); a.circ(532,740,92,'#fff1cf'); a.grad(312,790,440,250,'#6f8f95','#3f5a62'); k='#22292d'
    a.circ(480,610,42,k); a.poly([(432,668),(528,668),(544,860),(416,860)],k); a.rect(430,850,40,170,k); a.rect(490,850,40,170,k); a.line([(530,690),(575,800),(606,836)],k,26)
    a.circ(640,772,34,k); a.poly([(622,806),(658,806),(688,930),(592,930)],k); a.rect(616,925,18,95,k); a.rect(646,925,18,95,k); a.line([(626,826),(604,838)],k,18); a.line([(612,752),(596,790)],k,14); a.line([(668,752),(684,790)],k,14); c.restore()
    cndl=[]; a.grad(890,1090,80,200,'#f6e7c8','#bfa67c'); a.ell(930,1090,40,12,'#fff6e0'); a.line([(930,1090),(933,1058)],'#2b2017',6); B0=cv2.convertScaleAbs(a.rgb(),alpha=.72); g=lay(); g.glow(930,1000,900,'#ffb95e',.45); G=g.rgb()
    q=ls([l[0] for l in LN].index('frame')+1)-T0('frame')
    def flame(im,x,y,t):
        l=L(160,220); c=l.c; w=5*math.sin(t*6); l.glow(80,130,80,'#ff9d2e',.5)
        for k,col in((.8,'#ff9a2e'),(.5,'#ffe08a')): c.move_to(80,190); c.curve_to(80-46*k,150,80-20*k+w,190-90*k,80+w*1.6,190-150*k); c.curve_to(80+22*k+w,190-90*k,80+46*k,150,80,190); l.fill(col)
        over(im,l.arr(),x-80,y-186)
    def f(t,d): im=cv2.addWeighted(B0,1,G,.85+.1*math.sin(t*8),0); flame(im,933,1064,t); return zoom(im,1+.16*ease(t/d),.47,.38)
    return f
def window():
    r=random.Random(5); a=lay(); a.grad(0,0,W,H,'#0a1526','#22384c')
    for i in range(90): a.circ(r.random()*W,r.random()*700,r.choice([1.5,2,3]),'#dfe8ef',r.random()*.8)
    a.circ(860,220,64,'#efe6cc'); a.glow(860,220,300,'#efe6cc',.35); a.poly([(60,560),(540,250),(1020,560)],'#0d1820'); a.rect(120,550,840,H,'#16252f'); a.rect(300,630,480,520,'#0b141a'); a.grad(320,650,440,480,'#ffd48a','#e8954a'); 
    k='#2b2230'; a.circ(540,930,64,k); a.poly([(500,990),(580,990),(640,1130),(440,1130)],k); a.ell(478,950,20,46,k); a.ell(602,950,20,46,k); a.rect(500,1040,80,56,'#0b0d12',r=8); a.rect(507,1047,66,42,'#bfe6ff',r=5); a.glow(540,1060,120,'#bfe6ff',.5)
    a.poly([(320,650),(420,650),(370,900),(320,1130)],'#c25a4a',.85); a.poly([(760,650),(660,650),(710,900),(760,1130)],'#c25a4a',.85); a.rect(280,1130,520,34,'#0b141a'); a.glow(540,880,640,'#ffb95e',.3); B0=a.rgb()
    return lambda t,d: zoom(B0,1+.22*ease(t/d),.5,.5)
def shock():
    b=cv2.GaussianBlur(table(lay()),(0,0),6); b=cv2.convertScaleAbs(b,alpha=.7); P=tint(person(False,0.),.85,(.95,.96,1)); q=sw('einziges')-T0('shock')
    def f(t,d): im=b.copy(); over(im,P,0,-60+4*math.sin(t*1.6)); return zoom(cv2.convertScaleAbs(im,alpha=1-.35*ease((t-q+1)/1.2)),1+.1*t/d+.14*ease((t-q)/1.2),.5,.44)
    return f
def scroll():
    A_=['Gute Nacht, meine Kleine.','Träum was Schönes.','Papa hat dich lieb.','Schlaf gut, mein Schatz.','Ich pass auf dich auf.','Bis morgen, Prinzessin.']; N=18; T=L(W,N*420+300)
    for i in range(N): bub(T,i*420,['Gute Nacht, Papa.'],size=62); bub(T,i*420+190,[A_[i%6]],True,'20:01',58)
    A=T.arr(); B0=base().rgb(); h2=layer(lambda l:chrome(l,'Papa'))
    def f(t,d): im=B0.copy(); over(im,A,0,400-(N*420-1500)*(t/d)**2.1); over(im,BAND); over(im,h2); return im
    return f
def last():
    B0=base().rgb(); over(B0,layer(lambda l:day(l,'Gestern',380))); 
    over(B0,layer(lambda l:bub(l,460,['Papa, bist du','böse auf mich?'],size=58))); over(B0,layer(lambda l:bub(l,710,['Nein, mein Schatz.','Schlaf gut.'],True,'20:04',58))); over(B0,layer(lambda l:chrome(l,'Papa')))
    q=ls(len(LN)-1)-T0('last')-.1; a=layer(lambda l:bub(l,965,['Danke, dass du','jetzt da bist.'],True,'20:05',74)); g=lay(); g.glow(700,1070,700,'#ffd28a',.35); G=g.rgb()
    def f(t,d):
        im=cv2.convertScaleAbs(B0,alpha=1-.45*ease((t-q)/1)); im=cv2.addWeighted(im,1,G,ease((t-q)/1.2),0)
        pop(im,a,(t-q)/.3,990,1040); return zoom(im,1+.05*t/d+.1*ease((t-q)/2.),.8,.52)
    return f
SC=dict(chat=chat,days=days,reply=reply,call=lambda:ph(1,'Unbekannt'),frame=frame,call2=lambda:ph(2,'Unbekannt',True),window=window,shock=shock,scroll=scroll,last=last)
