add(rust(1.6),.2,.5); add(boom(),.1,.5)
q=ls(1)
def buzz(d): z=tt(d); return np.sign(np.sin(2*np.pi*155*z))*.4*np.minimum(1,z*40)*np.minimum(1,(d-z)*40)
def ring(): 
    z=tt(1.0); return sum(np.where((z>=i*.16)&(z<i*.16+.13),np.sin(2*np.pi*f*z),0) for i,f in enumerate((988,1319,988,1319,1568)))*np.exp(-z*.6)
r_=q
while r_<O['call']-.3: add(buzz(.8),r_,.10); add(ring(),r_,.10); r_+=1.55
click(O['call']+.1,.5)
z=tt(O['knock']-O['call']); add(bp(rg.normal(0,1,len(z)),500,3000),O['call'],.012)
box_(O['call']+1,O['knock'],.04)
i=0
while O['knock']+.35+.42*i<O['lamp2']-.1: add(bang(),O['knock']+.35+.42*i,.42); i+=1
box_(O['lamp2'],O['mirror']-1,.045)
q=ls([l[1].startswith('Er hat die Lampe') for l in LN].index(True))+1.35; pop(q)
click(O['fuse']+.85,1.); add(thud(),O['fuse']+.85,.6); down(O['fuse']+.95)
q=ls([l[0] for l in LN].index('boltc')+1); click(q+.1,1.); add(bang(),q+.14,.6)
heart(O['mirror']+.3,T['end']-.4); q=ls(len(LN)-1); shr(q-2.5,q+1.4); add(boom(),q,.7); add(boom(),q+1.0,.7)
env_i=int((T['end']-.1)*SR)
