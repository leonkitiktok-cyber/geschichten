q=ls(1); heart(.3,O['note3']); add(boom(),q+1.3,.7); shr(q,O['face'],.06)
q=ls(3); shr(q-.3,O['step'],.1); add(boom(),q,.6)
for i in range(1,4): add(thud(),O['step']+i*(ls(5)-O['step'])/3.7+.05,.75); add(boom(),O['step']+i*(ls(5)-O['step'])/3.7+.05,.3)
q=ls([l[0] for l in LN].index('door3')+1)
for i in range(7): 
    if O['door3']+.15+i*.3<q-.2: click(O['door3']+.15+i*.3,.6); add(bang(),O['door3']+.17+i*.3,.18)
add(rust(.9),q+.7,.5)
box_(O['note3'],O['match'],.05); heart(O['match'],O['empty']-.2,.75)
click(sw('bricht'),1.); q=ls([l[0] for l in LN].index('match')+1)+.45
z=tt(.9); add(bp(rg.normal(0,1,len(z)),1200,9000)*(np.exp(-z*4)+.25*np.exp(-z*1.2)),q-.1,.55)
z=tt(1.4); add(bp(rg.normal(0,1,len(z)),200,1500)*np.exp(-z*2),O['empty']-.9,.35)
add(boom(),O['empty']+.2,.55); add(whoosh(1.1),O['empty']+.1,.5)
click(O['open']+.35,1.); add(bang(),O['open']+.4,.35)
z=tt(1.0); add(np.sin(2*np.pi*(300*z+90*np.sin(5*z)))*bp(rg.normal(0,1,len(z)),2,30)*3*np.sin(np.pi*z),O['open']+.7,.05)
M2=[523.3,659.3,784,659.3,587.3,523.3,440,523.3]
a_=O['open']; k=0
while a_<sw('heute')-.3: add(pl(M2[k%8]),a_,.06,.3*(-1)**k); a_+=.95; k+=1
add(thud(),sw('heute')+.22,.7); add(boom(),sw('heute')+.22,.4)
box_(O['note4'],cut-.3,.055); q=ls(len(LN)-1); shr(q,cut,.09); add(bp(rg.normal(0,1,16000),400,3000)*np.exp(-np.arange(16000)/3500),cut,.45); add(boom(),cut+.1,.9)
