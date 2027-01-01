lerp=lambda a,b,k:a+(b-a)*k
def ix(n): return [l[0] for l in LN].index(n)
def beep(q,g=.12,f=1046.5): z=tt(.16); add((np.sin(2*np.pi*f*z)+.25*np.sin(4*np.pi*f*z))*np.minimum(1,np.minimum(z*200,(.16-z)*60)),q,g)
def noise_(a,b,lo,hi,g,fade=.4):
    z=tt(b-a); add(bp(rg.normal(0,1,len(z)),lo,hi)*np.minimum(1,np.minimum(z/fade,(b-a-z)/fade)),a,g)
def splash(q,g): z=tt(.55); add(bp(rg.normal(0,1,len(z)),500,5200)*np.exp(-z*9)*np.minimum(1,z*120),q,.5*g); add(thud(),q,.45*g)
def breath_(q,g=.16): z=tt(1.1); add(bp(rg.normal(0,1,len(z)),500,2600)*np.sin(np.pi*np.minimum(1,z/1.1))**2,q,g)

E1=T['end']
# Die duestere Musik endet beim Foto, danach wird es warm
q=sw('Hund'); X*=np.interp(t,[0,O['photo']-.5,q-.4,tot],[1,1,.05,.0])[:,None]
w_=np.interp(t,[q-.6,q+2,T['end']+.3,tot],[0,1,1,0])
for f,g in((65.4,1),(98,.6),(130.8,.45),(164.8,.35),(196,.2)):
    X[:,0]+=pad(f,1.002)*g*w_*.06; X[:,1]+=pad(f,.998)*g*w_*.06
mel=[523.3,659.3,784,659.3,587.3,784,880,784,659.3,523.3]; a_=q-.1; k=0
while a_<E1-.3: add(pl(mel[k%10]),a_,.07,.4*(-1)**k); a_+=.72; k+=1
# Regen
noise_(0,O['prints'],1500,7000,.024); noise_(O['prints'],O['ambu'],1500,5000,.008); noise_(O['ambu'],O['ask'],1500,7000,.024); noise_(O['bruno'],E1,1800,6000,.012)
# Schritte
n_=7; a=sw('steigt'); D=O['sleeve']; 
for i in range(n_): splash(a+.1+i*(D-.35-a)/(n_-1),.4+.11*i)
beep(.35); beep(.97); heart(.3,sw('zieht'),.85); add(boom(),a,.5); shr(a,D,.08)
splash(D+.15,.9); splash(D+.5,.7); q=sw('zieht')-.1; add(boom(),q,.9); add(rust(1.9),q,.35); add(whoosh(.5),q-.2,.6); [splash(O['back']-1.5+i*.35,.25) for i in range(4)]
# Auto
q=O['back']; add(bang(),q+.15,.5); h=next(w[1] for w in T['words'] if w[0]=='hinten' and w[1]>q); a_=h-.05; add(boom(),a_,.6)
while a_<O['please']+.1: beep(a_,.09,1174.7); a_+=.5
z=tt(O['house']-h+1.); ph=2*np.pi*np.cumsum(np.interp(z,[0,2,z[-1]],[45,74,40]))/SR; add((np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3*ph))*np.interp(z,[0,.6,z[-1]-.8,z[-1]],[0,1,1,0]),h,.05)
q=ls(ix('please')+1); add(bell(587),q-.25,.1); heart(q-1,O['house'],.6)
# Haus, Flur
add(whoosh(1.),O['house']-.2,.35)
for i in range(11): add(thud(),O['house']+.3+i*.34,.11)
q=sw('Haustür'); z=tt(2.); add(sum(np.sin(2*np.pi*(f*z+14*np.sin(2*np.pi*.7*z)+.8*np.sin(2*np.pi*19*z)))*g for f,g in((420,.5),(840,.3),(1270,.2)))*np.sin(np.pi*z/2.),q,.045)
a=sw('erscheinen')-.3; e=sw('Küchentür'); 
for i in range(9): h=a+i*(e-a)/8; add(thud(),h,.22); click(h+.03,.25)
heart(O['prints'],e,.9); shr(a,e+.3,.1)
for i in range(4): z=tt(.2); add(bp(rg.normal(0,1,len(z)),900,4200)*np.sin(np.pi*z/.2),e+i*.24,.5)
# Kueche
add(bang(),O['kitchen']+.02,.8); add(boom(),sw('liegt'),.6); add(whoosh(.7),O['flash']-.35,.55); box_(O['flash']+.1,O['weak']-.4,.05); add(boom(),O['weak'],.35)
# Martinshorn, kommt naeher und verstummt
z=tt(2.5); f_=np.where((z%1.)<.5,440,587.); ph=2*np.pi*np.cumsum(f_)/SR; add((np.sin(ph)+.35*np.sin(3*ph)+.15*np.sin(5*ph))*np.interp(z,[0,.9,1.9,2.5],[.25,1,.9,0]),O['ambu']-.1,.07); noise_(O['ambu']+.2,O['ambu']+1.5,300,2000,.08)
add(bell(523.3),sw('Hund')-.05,.14); add(bell(784),sw('Hund')+.1,.11); add(whoosh(.8),O['bruno']-.3,.35)
# Bruno hechelt leise
def hechel(a,b,g):
    while a<b: z=tt(.17); add(bp(rg.normal(0,1,len(z)),900,3800)*np.sin(np.pi*z/.17)**2,a,g); a+=.29
hechel(O['bruno']+.5,sw('gestorben.'),.045)
# Heimfahrt
q=O['empty']; z=tt(E1-q); ph=2*np.pi*48*z; add((np.sin(ph)+.5*np.sin(2*ph))*np.interp(z,[0,.6,z[-1]-.5,z[-1]],[0,1,1,0]),q,.03)
q=sw('piept'); beep(q-.05); beep(q+.57); beep(q+1.19,.06); q=sw('neben'); add(bell(523.3),q+.2,.12); add(bell(659.3),q+.4,.1); add(bell(784),q+.6,.1); hechel(q+.4,E1+.2,.08)
