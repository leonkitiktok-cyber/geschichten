def ix(n): return [l[0] for l in LN].index(n)
def sl(n): return [w[1] for w in T['words'] if w[0].startswith(n)][-1]
def aft(n,q): return next(w[1] for w in T['words'] if w[0].startswith(n) and w[1]>=q-.01)
def wind(a,b,g=.05):
    z=tt(b-a); w=bp(rg.normal(0,1,len(z)),220,750)*(.55+.45*np.sin(2*np.pi*.17*z+1)*np.sin(2*np.pi*.07*z)); w*=np.minimum(1,np.minimum(z,(b-a)-z)*2); add(w,a,g*2.2)
def glit(a,b,g=.05,st=.07):        # Glitzern in der Kugel
    while a<b: f=rg.choice([2093,2349,2637,3136,3520]); z=tt(.5); add(np.sin(2*np.pi*f*z)*np.exp(-z*11)*np.minimum(1,z*300),a,g*rg.random(),rg.uniform(-.6,.6)); a+=st*rg.uniform(.5,1.6)
def crackle(q,d,g=.35):
    for i in range(int(d*26)): x=q+rg.random()*d; c=bp(rg.normal(0,1,2400),2200,11000)*np.exp(-np.arange(2400)/rg.uniform(80,420)); add(c,x,g*rg.uniform(.3,1),rg.uniform(-.4,.4))
def glass(q,g=.3):
    for f in(1870,2610,3390,4720): z=tt(.9); add(np.sin(2*np.pi*f*z)*np.exp(-z*7)*np.minimum(1,z*800),q,g*.3)
def creak(q,d=1.1,g=.1): z=tt(d); f=210+90*np.sin(z*2.6)+25*np.sin(z*31); add(S.sosfilt(S.butter(2,[300,2600],'bp',fs=SR,output='sos'),np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)))*np.sin(np.pi*z/d)*(.4+.6*(np.sin(2*np.pi*17*z)>0)),q,g)
def rumble(a,d,g=.4): z=tt(d); add(S.sosfilt(S.butter(2,[28,140],'bp',fs=SR,output='sos'),rg.normal(0,1,len(z)))*np.sin(np.pi*z/d)**.5,a,g*2)
MB=[659.3,784,987.8,880,784,659.3,587.3,659.3]      # Spieluhr
def spiel(a,b,g=.07,st=.5,k=0):
    while a<b: add(pl(MB[k%8]*2),a,g*.5,.3*(-1)**k); add(pl(MB[k%8]),a,g); a+=st; k+=1
spiel(.2,O['shake']-.3); q=sw('hinter')-.1; add(boom(),q+.5,.45)
q=aft('Bitte',O['note']); add(boom(),q,.4); add(bell(1318),q,.06)
a=O['shake']; 
for i in range(9): add(whoosh(.26),a+.08+i*.19,.4,.3*(-1)**i)
glit(a,O['tilt'],.07); add(boom(),O['snow']+.1,.5); wind(O['snow'],O['tilt'],.06)
creak(O['tilt']+.4,1.9,.10); glit(O['tilt'],O['shelf'],.03,.15)
q=sw('rutschen')-.45
for i in range(30): add(thud()*np.exp(-tt(.5)*6),q+.45+i*.065+rg.random()*.05,.16+.3*rg.random(),rg.uniform(-.5,.5))
rumble(O['shelf'],2.8,.15); add(boom(),q+.3,.5)
box_(O['lupe'],O['man'],.05); add(whoosh(.5),O['lupe']+.3,.3); add(boom(),O['man'],.5)
q=aft('hebt',O['man']+3)-.2; heart(O['man']+1.5,O['fall'],1.); shr(q-.2,O['fall']+.1,.11); add(boom(),q+.5,.7)
q=sw('fallen,')+.15; add(whoosh(.8),q-.8,.6); add(bang(),q,1.); add(boom(),q,.9); rumble(q,2.6,.5); glass(q,.35)
for i in range(9): add(thud(),q+.35+i*.2,.22*rg.random()+.08,rg.uniform(-.5,.5))
c_=aft('plötzlich',O['fall'])-.05; crackle(c_,.8,.5); glass(c_+.1,.25); add(boom(),c_+.7,.5)
wind(O['sky'],O['tape'],.07); q=sw('derselbe')-.1; crackle(q,1.5,.7); rumble(q,2.2,.45); add(boom(),q,.9); glass(q+.2,.2)
def rip(a,d,g,lo=900,hi=7000): z=tt(d); add(bp(rg.normal(0,1,len(z)),lo,hi)*(.4+.6*(np.sin(2*np.pi*43*z)>0))*np.minimum(1,np.minimum(z*12,(d-z)*12)),a,g)
heart(O['tape'],O['skytape'],.95); rip(sw('klebe')-.1,1.9,.13)
q=sw('legt')-.15; rip(q,1.9,.2,250,3200); rumble(q,2.1,.4); add(thud(),q+1.9,.9); add(boom(),q+1.9,.7); wind(O['skytape'],O['closet'],.05)
q=aft('Schrank',O['closet'])-.3; creak(q,.7,.09); add(bang(),q+.72,.6); click(q+1.1,.9); click(q+1.28,.7)
wind(O['face'],O['last'],.06); q=sw('dunkel,')-.35; down(q); r=sw('erscheint')-.5; rumble(r,2.8,.6); shr(r,r+2.2,.09); add(boom(),r+1.6,1.)
heart(r+1,O['last']+1,1.); add(boom(),O['mine']+.2,.7); q=sw('Dabei')-.15; add(boom(),q,.5)
spiel(O['last'],ls(len(LN)-1)-.2,.05,.62); add(thud(),O['last']+1.,.8); add(thud(),O['last']+1.15,.7); rumble(O['last']+.35,1.2,.4)
e=next(x[2] for x in T['words'][::-1] if x[0].startswith('schütteln'))+.1; add(boom(),e,.6); shr(e-.6,e+.6,.1)
d_=T['end']-e-.55; rumble(e+.5,d_+.3,1.); glit(e+.5,T['end'],.12,.03)
for i in range(int(d_/.17)): add(whoosh(.26),e+.5+i*.17,.7,.5*(-1)**i); add(thud(),e+.55+i*.17,.35)
