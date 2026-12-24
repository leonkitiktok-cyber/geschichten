X*=.5
def pn(f,d=2.6): q=tt(d); return sum(np.sin(2*np.pi*f*k*q)*np.exp(-q*(1.3+.9*k))/k**1.6 for k in range(1,6))*np.minimum(1,q*250)
ch_=[(220,261.6,329.6),(174.6,220,261.6),(261.6,329.6,392),(196,246.9,293.7)]
a_=.3;k=0; stop=ls([l[0] for l in LN].index('shock'))+.6
while a_<T['end']+1:
    c_=ch_[(k//4)%4]; quiet=a_>stop and a_<O['last']
    if not quiet: add(pn(c_[[0,1,2,1][k%4]]*(2 if k%8>3 else 1)),a_,.10,.3*(-1)**k)
    if k%4==0: add(pn(c_[0]/2,4.),a_,.13)
    a_+=.72; k+=1
def ding(q,g=.16): add(bell(880),q,g*.6); add(bell(1174.7),q+.09,g)
def swp(q): z=tt(.18); add(np.sin(2*np.pi*(500*z+1500*z*z))*np.sin(np.pi*z/.18),q,.13)
ding(ls(1)-.1)
for i in range(9): ding(O['days']+.2+i*.45,.06)
i=[l[0] for l in LN].index('reply'); ding(ls(i+1)-.1); swp(ls(i+3)-.1)
for j in range(14): click(ls(i+2)+.7+j*.17,.12)
heart(O['shock'],O['last'],.95); add(boom(),O['shock']+.05,.45); add(boom(),sw('einziges'),.4)
z=tt(O['last']-O['scroll']); add(bp(rg.normal(0,1,len(z)),900,4000)*(z/z[-1])**2,O['scroll'],.06)
q=ls(len(LN)-1); ding(q-.1,.2); add(boom(),q-.1,.35)
