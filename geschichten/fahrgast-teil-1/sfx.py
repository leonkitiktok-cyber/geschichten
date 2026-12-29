lerp=lambda a,b,k:a+(b-a)*k
def ix(n): return [l[0] for l in LN].index(n)
def beep(q,g=.12,f=1046.5): z=tt(.16); add((np.sin(2*np.pi*f*z)+.25*np.sin(4*np.pi*f*z))*np.minimum(1,np.minimum(z*200,(.16-z)*60)),q,g)
def noise_(a,b,lo,hi,g,fade=.4):
    z=tt(b-a); add(bp(rg.normal(0,1,len(z)),lo,hi)*np.minimum(1,np.minimum(z/fade,(b-a-z)/fade)),a,g)
def splash(q,g): z=tt(.55); add(bp(rg.normal(0,1,len(z)),500,5200)*np.exp(-z*9)*np.minimum(1,z*120),q,.5*g); add(thud(),q,.45*g)
def breath_(q,g=.16): z=tt(1.1); add(bp(rg.normal(0,1,len(z)),500,2600)*np.sin(np.pi*np.minimum(1,z/1.1))**2,q,g)
E1=T['end']
# Motor und Regen
noise_(0,E1-.2,1800,7000,.022); q=O['stop']
z=tt(q+.6); am=np.interp(z,[0,O['ext']-.01,O['ext'],sw('also')-.3,sw('also')-.2,O['neck'],O['neck']+1.3,q,q+.6],[1,1,.15,.15,1,1,1.6,1.4,0]); fr=np.interp(z,[0,O['neck'],O['neck']+1.3,q,q+.6],[52,52,78,72,30]); ph=2*np.pi*np.cumsum(fr)/SR; add((np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3*ph))*am,0,.05)
# Gurtwarner
q=sw('piept'); a_=q
while a_<O['mirror']+.2: beep(a_); a_+=.62
add(boom(),q,.4); a_=O['mirror']+.8
while a_<O['ext']-.3: beep(a_,.045); a_+=.62
add(boom(),sw('Rückbank'),.45); box_(O['ext']+.1,sw('also')-.4,.05)
q=sw('springt'); r=sw('rechten,')-.1
beep(O['seats']+.3); beep(O['seats']+.92); add(whoosh(.7),q-.1,.45)
for i in range(3): click(lerp(q,r,i/2),.5)
add(boom(),r,.7); add(thud(),r,.4); a_=r+.1
while a_<O['fog']-.3: beep(a_,.09,1174.7); a_+=.5
q=sw('beschlägt')-.15; a_=q
while a_<O['window']-.3: breath_(a_); a_+=1.55
heart(O['fog']+.5,O['neck'],1.05); shr(ls(ix('fog')+1),O['window'],.05)
q=sw('fährt'); click(q-.3,1.); z=tt(1.9); add(np.sin(2*np.pi*(150*z+6*z*z))*.5+np.sin(2*np.pi*(301*z+12*z*z))*.3,q+.1,.07); add(boom(),q+.1,.5); noise_(q+.6,O['neck'],300,2600,.13,.5)
q=sw('warme'); add(whoosh(.9),q-.4,.5); breath_(q-.1,.3); breath_(q+1.2,.3); add(boom(),q,.7); shr(q-1.,q+.8,.09)
q=sw('schaltet'); [click(q+i*.08,.5) for i in range(4)]; add(bell(660),q+.35,.09); add(bell(880),q+.5,.09)
q=ls(ix('navi')+1); add(bell(587),q-.25,.1); add(boom(),sw('Wir'),.5)
q=next(w[1] for w in T['words'] if w[0]=='sondern'); add(whoosh(.8),q-.2,.4); shr(q-.2,q+1.3,.08); add(boom(),q+1.2,.7)
q=sw('Abbrechen,')-.35
for h in(q,q+.55,q+1.1,q+1.55): click(h,.9); beep(h+.12,.07,311)
heart(O['voice'],O['stop'],.75); add(boom(),ls(ix('voice')+1),.7)
q=O['stop']; z=tt(.95); add(np.sin(2*np.pi*(1450*z-240*z*z)+3*np.sin(2*np.pi*37*z))*np.sin(np.pi*z/.95)**.6,q,.05); noise_(q,q+.95,900,4000,.12,.1); q=sw('springe'); add(bang(),q-.2,.45)
for i in range(7): splash(q+.35+i*.26,.16)
q=O['door']+.2; z=tt(2.6); add(sum(np.sin(2*np.pi*(f*z+14*np.sin(2*np.pi*.7*z)+.8*np.sin(2*np.pi*19*z)))*g for f,g in((420,.5),(840,.3),(1270,.2)))*np.sin(np.pi*z/2.6),q+.1,.055); add(boom(),q+.2,.5); shr(q,O['steps'],.07)
r=ls(ix('steps')+1); n_=7
for i in range(n_-1): splash(O['steps']+.35+i*(r-O['steps']-.45)/(n_-2),.45+.11*i)
heart(O['steps']-1,r+1.4,.8); shr(r-.6,r+1.7,.1); splash(r+1.75,1.4); add(boom(),r+1.75,.9)
