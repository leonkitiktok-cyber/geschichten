import sys
import os
sys.path[:0]=['.',os.path.dirname(os.path.abspath(__file__))]
from scenes import *
import numpy as np, scipy.signal as S, soundfile as sf
SR=48000; tot=T['end']+END; n=int(tot*SR); rg=np.random.default_rng(1)
v,r=sf.read('voice.wav'); v=S.resample_poly(v,SR,r); V=np.zeros(n); V[:len(v)]=v[:n]
V=S.sosfilt(S.butter(2,75,'hp',fs=SR,output='sos'),V)
rv=np.sqrt((V[abs(V)>.02]**2).mean()); V=np.tanh(V*(.2/rv)/.8)*.8
X=np.zeros((n,2)); t=np.arange(n)/SR
O={o[0]:o[1] for o in order}
def add(s,at,g=1,pan=0):
    i=int(at*SR); m=min(len(s),n-i); X[i:i+m,0]+=s[:m]*g*(1-max(0,pan)); X[i:i+m,1]+=s[:m]*g*(1+min(0,pan))
def tt(d): return np.arange(int(d*SR))/SR
def bp(x,a,b): return S.sosfilt(S.butter(2,[a,b],'bp',fs=SR,output='sos'),x)
def thud(): q=tt(.5); return np.sin(2*np.pi*(55*q+28*(1-np.exp(-q*22))/22*3))*np.exp(-q*11)+bp(rg.normal(0,1,len(q)),200,1600)*np.exp(-q*45)*.7
def boom(): q=tt(2.6); return np.sin(2*np.pi*(38*q+30*(1-np.exp(-q*7))/7))*np.exp(-q*1.9)*np.minimum(1,q*200)
def whoosh(d=.45): q=tt(d); return bp(rg.normal(0,1,len(q)),400,3500)*np.sin(np.pi*q/d)**3
def bell(f): q=tt(1.6); return sum(a*np.sin(2*np.pi*f*k*q)*np.exp(-q*dd) for k,a,dd in((1,1,2.6),(2.76,.35,5),(5.4,.15,9)))*np.minimum(1,q*400)
def rust(d): q=tt(d); e=np.repeat(rg.random(int(d*28)+2)**3,SR//28)[:len(q)]; e=S.sosfiltfilt(S.butter(1,30,fs=SR,output='sos'),e); return bp(rg.normal(0,1,len(q)),900,6000)*e
# bed: slow minor pads, tension rising
def pad(f,det): return sum(np.sin(2*np.pi*f*h*det*t+h)/h**1.7 for h in range(1,6))

cut=LN[-1][3]-1.45 if os.path.basename(os.getcwd())=='paket-teil-3' else T['end']-.1
env=np.interp(t,[0,1,tot*.35,tot*.8,cut,cut+.05,tot],[.5,.6,.75,1.,1.35 if cut>50 else 1,0,0]); trem=.8+.2*np.sin(2*np.pi*.13*t)
def pad(f,det): return sum(np.sin(2*np.pi*f*h*det*t+h)/h**1.7 for h in range(1,6))
for f,g in((55,1),(82.4,.5),(130.8,.28),(155.6,.18)):
    X[:,0]+=pad(f,1.002)*g*env*trem*.10; X[:,1]+=pad(f,.998)*g*env*trem*.10
def pl(f): q=tt(2.2); return (np.sin(2*np.pi*f*q)+.3*np.sin(2*np.pi*f*3*q)*np.exp(-q*8))*np.exp(-q*2.4)*np.minimum(1,q*300)
mot=[440,523.3,659.3,622.3,523.3,440,493.9,415.3]
def box_(a,b,g=.05):
    k=0
    while a<b: add(pl(mot[k%8]),a,g,.4*(-1)**k); a+=1.15; k+=1
def heart(a,b,st=1.):
    while a<b:
        for o,g in((0,.42),(.2,.28)): z=tt(.25); add(np.sin(2*np.pi*48*z)*np.exp(-z*16)*np.minimum(1,z*150),a+o,g)
        a+=st; st=max(.55,st*.965)
def shr(a,b,g=.09):
    z=tt(b-a); add((np.sin(2*np.pi*1244*z)+np.sin(2*np.pi*1318*z+np.sin(2*np.pi*5*z)))*np.linspace(0,1,len(z))**1.5,a,g*.4)
for n_ in list(O)[1:]: add(whoosh(),O[n_]-.2,.2)
def click(q,g=.7): c=bp(rg.normal(0,1,5000),1200,5000)*np.exp(-np.arange(5000)/500); add(c,q,g)
def bang(): return thud()+.8*bp(rg.normal(0,1,24000),90,900)*np.exp(-np.arange(24000)/3000)
def pop(q): add(bp(rg.normal(0,1,12000),1500,9000)*np.exp(-np.arange(12000)/900),q,.8)
def down(q): z=tt(1.6); add(np.sin(2*np.pi*(180*z-50*z*z))*np.exp(-z*1.6),q,.16); add(boom(),q+.1,.45)
exec(open('sfx.py').read())
# ducking
en=S.sosfiltfilt(S.butter(1,4,fs=SR,output='sos'),np.abs(V)); duck=1-.6*np.clip(en/.08,0,1)
ir=rg.normal(0,1,(int(.5*SR),2))*np.exp(-np.arange(int(.5*SR))/SR*11)[:,None]; wet=np.stack([S.fftconvolve(V,ir[:,k])[:n] for k in(0,1)],1); wet*=.05*np.abs(V).max()/np.abs(wet).max()*2
M=V[:,None]*.95+wet+X*.5*duck[:,None]
fo=np.interp(t,[0,tot-.5,tot],[1,1,0]); M*=fo[:,None]; M/=np.abs(M).max()*1.05
print('voice/bed rms dB',20*np.log10(np.sqrt((V[abs(V)>.02]**2).mean())/np.sqrt(((X*.5*duck[:,None])**2).mean())))
sf.write('mix.wav',M,SR)
