def ix(n): return [l[0] for l in LN].index(n)
def sl(n): return [w[1] for w in T['words'] if w[0].startswith(n)][-1]
def beep(q,f=1568,g=.1,d=.12): z=tt(d); add(np.sin(2*np.pi*f*z)*np.sin(np.pi*z/d)**.5,q,g)
def motor(a,b,g=.05,f=118): z=tt(b-a); add((sg_(z,f)+.7*bp(rg.normal(0,1,len(z)),500,3000))*np.minimum(1,np.minimum(z*4,((b-a)-z)*4)),a,g)
def sg_(z,f): return np.sin(2*np.pi*f*z)+.5*np.sin(2*np.pi*2*f*z+.6*np.sin(2*np.pi*9*z))+.3*np.sin(2*np.pi*3*f*z)
def slurp(q,g=.25): z=tt(.3); add(np.sin(2*np.pi*(300*z+1500*z*z))*np.sin(np.pi*z/.3)+.5*bp(rg.normal(0,1,len(z)),800,4000)*np.sin(np.pi*z/.3),q,g)
def blips(a,b,st=.6):
    while a<b: beep(a,1046,.09,.1); a+=st
z_=next(w[1] for w in T['words'] if w[0]=='Zimmer')-.25
for i in range(6): beep(.15+i*.35,784+i*90,.06,.08)
box_(2.2,z_-.3,.05); add(boom(),z_,.8); add(thud(),z_,.5); beep(z_,392,.14,.35)
motor(O['robot'],O['wall'],.035); beep(O['robot']+.1,1318,.1); beep(O['robot']+.24,1760,.1)
q=sw('räumt')-.1
for i in range(3): slurp(q+i*.85,.16)
box_(O['wall'],ls(ix('wall')+1)-.5,.05); add(boom(),sw('Wand.'),.4)
q=sw('klopfe')-.05
for i in range(3): add(thud(),q+i*.28,1.); add(boom()*np.exp(-tt(2.6)*3),q+i*.28,.35)
q=sw('roter')-.1; beep(q,880,.14,.3); add(boom(),q,.6); blips(q+.9,O['move'],.9); q=sl('Unbekanntes')-.1; click(q); add(boom(),q,.4)
blips(O['move']+.3,O['kitchen'],.45); heart(O['move'],O['kitchen'],.95)
q=sw('stehen,'); shr(O['kitchen'],q+.8,.12); add(boom(),O['kitchen']+.1,.6); add(boom(),q,.6)
c_=sw('schlage')-.25; k=O['run']+.05
while k<c_: add(thud(),k,.45); k+=.21
add(whoosh(.5),c_,.5); q=sw('zu'); q=next(w[1] for w in T['words'] if w[0]=='zu' and w[1]>c_); add(bang(),q,.9); add(thud(),q,.8); heart(q+.5,O['race'],.75)
a_=sw('rennt')-.3; b_=sl('mitten')+.5; k=a_; s_=.32
while k<b_: beep(k,1174,.1,.08); k+=s_; s_=max(.12,s_*.9)
add(boom(),b_,.8); beep(b_,392,.12,.4); heart(b_,O['mia'],.8)
for i in range(6): add(thud(),O['mia']+.5+i*.98,.22)
motor(O['mia'],O['table'],.012); q=[w[1] for w in T['words'] if w[0]=='Wand'][-1]; add(boom(),q,.6); shr(q-1,q+.6,.07)
M2=[440,523.3,659.3,523.3,493.9,415.3,392,349.2]; a_=O['table']+.1; k=0
while a_<O['mine']+2.2: add(pl(M2[k%8]),a_,.08,.3*(-1)**k); a_+=.6; k+=1
q=ls(ix('mine')+1); add(boom(),q+.2,.8); beep(q+.2,880,.12,.4)
motor(O['final'],T['end']-.8,.03,96); shr(O['final']+.5,ls(ix('final')+1),.08); q=ls(ix('final')+1); beep(q-.35,660,.14,.14); beep(q-.18,660,.14,.14); add(boom(),q,.5)
q=sl('entfernt')+.8; z=tt(1.9); add(bp(rg.normal(0,1,len(z)),300,5000)*(z/1.9)**2,q-.1,.5); add(np.sin(2*np.pi*(90*z+320*z*z))*(z/1.9)**1.5,q-.1,.22); add(bang(),q+1.75,.7); add(boom(),q+1.75,.8)
