def ix(n): return [l[0] for l in LN].index(n)
def sl(n): return [w[1] for w in T['words'] if w[0].startswith(n)][-1]
def wind(a,b,g=.05):
    z=tt(b-a); w=bp(rg.normal(0,1,len(z)),220,750)*(.55+.45*np.sin(2*np.pi*.17*z+1)*np.sin(2*np.pi*.07*z)); w*=np.minimum(1,np.minimum(z,(b-a)-z)*2); add(w,a,g*2.2)
def crunch(q,g=.4,low=1): z=tt(.34); add((bp(rg.normal(0,1,len(z)),700,4200)*(rg.random(len(z))>.5)*np.exp(-z*9)*np.minimum(1,z*60)*.5+low*np.sin(2*np.pi*46*z)*np.exp(-z*13)),q,g)
def creak(q,d=1.1,g=.1): z=tt(d); f=210+90*np.sin(z*2.6)+25*np.sin(z*31); add(S.sosfilt(S.butter(2,[300,2600],'bp',fs=SR,output='sos'),np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)))*np.sin(np.pi*z/d)*(.4+.6*(np.sin(2*np.pi*17*z)>0)),q,g)
wind(0,O['film'],.05); wind(O['truth'],T['end'],.045)
box_(.4,O['two'],.05); add(boom(),sw('Schneemann,')-.1,.4); add(boom(),ls(2)+.2,.3)
q=sw('plötzlich')-.25; add(whoosh(1.2),q-1.1,.35); add(boom(),q+.1,.6); box_(q+1,O['three'],.045)
q=sw('direkt')-.35; add(whoosh(1.2),q-1.1,.4); add(bang(),q,.5); add(boom(),q,.7); heart(q+1.2,O['melt']-.3,1.05)
add(boom(),ls(ix('three')+1)+.6,.35)
q=sl('immer')-.2; shr(q-.3,O['melt'],.07); add(boom(),q+.5,.6)
a_=sw('kippe')-.35; b_=ls(ix('melt')+1)+1.2
z=tt(b_-a_); add(bp(rg.normal(0,1,len(z)),900,5200)*np.minimum(1,np.minimum(z*4,((b_-a_)-z)*3)),a_,.09); add(bp(rg.normal(0,1,len(z)),4500,11000)*np.minimum(1,z)*np.minimum(1,((b_-a_)-z)*2),a_,.07)
crunch(b_,.5); add(thud(),b_+.1,.35)
click(sw('Video')-.1,.7)
z=tt(O['truth']-O['film']); add(np.sin(2*np.pi*50*z)*.5+np.sin(2*np.pi*100*z)*.3+.12*rg.normal(0,1,len(z)),O['film'],.05)
q=sw('kommt')-.2; click(q-.25,.6); add(boom(),q+.1,.7); k=q+.6; g_=.3
while k<O['shield']+.3: crunch(k,g_*1.5); add(thud(),k,g_); g_=min(.7,g_+.07); k+=.98
heart(q+1,O['shield'],.8); shr(ls(ix('beast')+1)-.6,O['shield']+.3,.08)
q=sw('hebt')-.25; add(whoosh(.4),q,.6); add(bang(),q+.3,.65); add(boom(),q+.3,.6)
q=sw('weicht')-.1; down(q)
for i in range(4): crunch(q+.3+i*.42,.4-.08*i)
M2=[523.3,659.3,784,659.3,587.3,698.5,880,784]; a_=O['truth']+.1; k=0
while a_<O['gone']: add(pl(M2[k%8]),a_,.075,.3*(-1)**k); a_+=.55; k+=1
add(pl(220),O['gone']+.2,.12); add(pl(261.6),O['gone']+.2,.1); add(boom(),O['gone']+.4,.35)
q=sw('Licht')-.05; click(q,1.); add(boom(),q,.7); z=tt(T['end']-q); add((np.sin(2*np.pi*100*z)+.4*np.sin(2*np.pi*300*z)),q,.012)
r_=ls(ix('light')+1); heart(r_,sl('zurück'),1.); 
for i in range(4): add(thud(),r_+.5+i*.75,.25)
creak(O['final']-.1,1.2,.1); q=sl('zurück'); shr(q-.8,q+1.7,.13); add(boom(),q+.2,.9); add(thud(),q+1.,.7); add(thud(),q+1.75,.9); creak(q+.5,.9,.06)
