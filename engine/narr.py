import os; E=os.path.dirname(os.path.abspath(__file__))
import json,re,difflib,numpy as np,soundfile as sf,scipy.signal as sg
from piper import PiperVoice,SynthesisConfig
import sherpa_onnx as so
v=PiperVoice.load(E+'/modelle/v.onnx',config_path=E+'/modelle/v.onnx.json'); SR=22050
m=E+'/modelle/sherpa-onnx-whisper-base/base-'; R=so.OfflineRecognizer.from_whisper(encoder=m+'encoder.int8.onnx',decoder=m+'decoder.int8.onnx',tokens=m+'tokens.txt',language='de')
import sys; sys.path.insert(0,'.'); from script import B
norm=lambda x: re.sub('[^a-zäöüß0-9]','',x.lower())
def take(tx,sid):
    ph=[]
    for s in v.phonemize(tx): ph+=([' '] if ph else [])+s
    a,al=v.phoneme_ids_to_audio(v.phonemes_to_ids(ph),SynthesisConfig(length_scale=1.06 if sid==4 else 1.18,speaker_id=sid,noise_scale=.62,noise_w_scale=.7),include_alignments=True)
    st=np.concatenate([[0],np.cumsum(al)]); w=[];cur=None
    for i,p in enumerate(ph):
        s,e=st[2+2*i],st[4+2*i]
        if p==' ': cur=None; continue
        if p in ',.:!?;': continue
        if cur is None: cur=[s,e]; w.append(cur)
        cur[1]=e
    return a,w
# --- Sprecher: Supertonic 3. Kennung 4 = Erzaehler (Stimme 1 der Hoerprobe), 7 = leise tiefe zweite Stimme.
# Piper laeuft nur noch stumm mit, um die genauen Wortzeiten fuer die Untertitel zu bestimmen.
D=E+'/modelle/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
ST=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(num_threads=2,supertonic=so.OfflineTtsSupertonicModelConfig(**{k:D+k+'.int8.onnx' for k in('duration_predictor','text_encoder','vector_estimator','vocoder')},tts_json=D+'tts.json',unicode_indexer=D+'unicode_indexer.bin',voice_style=D+'voice.bin'))))
VO={4:(5,1.05),7:(6,.92)}; PR=SR; SR=44100
def speak(tx,sid,lead=''):
    g=so.GenerationConfig(); g.sid,g.speed=VO[sid]; g.num_steps=16; g.extra['lang']='de'
    r=ST.generate(tx,g); assert r.sample_rate==SR; return np.array(r.samples,np.float32)
def hear(a):
    b=np.pad(sg.resample_poly(a,160,441),(4000,8000)).astype('float32'); q=R.create_stream(); q.accept_waveform(16000,b); R.decode_stream(q); return q.result.text
def ref(tx,sid):            # Piper-Fassung eines Absatzes mit einer Wortspanne je geschriebenem Wort
    a,w=take(tx,4); w=[list(x) for x in w]; ws=tx.split()
    while len(w)<len(ws):
        bs=None
        for i in range(len(w)):
            f=len(ws[i])/(len(ws[i])+len(ws[i+1])); mid=w[i][0]+(w[i][1]-w[i][0])*f; c=w[:i]+[[w[i][0],mid],[mid,w[i][1]]]+w[i+1:]
            tot=sum(q-p for p,q in c); n_=sum(len(x) for x in ws[:len(c)]); e=sum(abs((q-p)/tot-len(x)/n_) for (p,q),x in zip(c,ws))
            if bs is None or e<bs[0]: bs=(e,c)
        w=bs[1]
    assert len(w)==len(ws),(len(w),tx); return a,w
HOP=.01
def feat(a,sr):
    x=sg.resample_poly(a,16000//50,sr//50).astype(float); f,t,Z=sg.stft(x,16000,nperseg=400,noverlap=240,nfft=512,boundary='zeros'); P=np.abs(Z)**2
    mel=lambda f:2595*np.log10(1+f/700); e=np.linspace(mel(80),mel(7000),30); M=np.array([np.clip(np.minimum((mel(f)-e[i])/(e[i+1]-e[i]),(e[i+2]-mel(f))/(e[i+2]-e[i+1])),0,None) for i in range(28)])
    F=np.log(M@P+1e-7*P.max()*10); en=F.mean(0); F=(F-F.mean(1,keepdims=True))/F.std(1,keepdims=True); en=(en-en.mean())/en.std(); return np.vstack([F,3*en]).T
def warp(a,b):              # DTW: Zeit in a -> Zeit in b (Sekunden)
    from scipy.spatial.distance import cdist
    C=cdist(feat(a,PR),feat(b,SR)); n,m=C.shape; A=np.full((n+1,m+1),np.inf); A[0,0]=0; pen=.15*np.median(C)
    for d in range(2,n+m+1):
        i=np.arange(max(1,d-m),min(n,d-1)+1); j=d-i; A[i,j]=C[i-1,j-1]+np.minimum(A[i-1,j-1],np.minimum(A[i-1,j],A[i,j-1])+pen)
    i,j=n,m; I=[];J=[]
    while i>0 and j>0:
        I.append(i-1);J.append(j-1); k=np.argmin([A[i-1,j-1],A[i-1,j]+pen,A[i,j-1]+pen]); i,j=(i-1,j-1) if k==0 else (i-1,j) if k==1 else (i,j-1)
    I=np.array(I[::-1]);J=np.array(J[::-1]); u=np.unique(I); return lambda t: float(np.interp(t/HOP,u,[J[I==x].mean() for x in u]))*HOP
# Zeilen gleicher Stimme zu Absaetzen verbinden, damit die Betonung durchlaeuft
G=[]
for sid,pause,ls in B:
    if G and G[-1][0]==sid and sum(len(l[1])+1 for r in G[-1][1] for l in r[1])+sum(len(l[1]) for l in ls)<230: G[-1][1].append((pause,ls))
    else: G.append((sid,[(pause,ls)]))
out=[np.zeros(int(.3*SR),np.float32)];n=len(out[0]);L=[];W=[]
for sid,rows in G:
    txs=[' '.join(l[1] for l in ls) for _,ls in rows]; tx=' '.join(txs); best=None
    for k in range(6):
        a=speak(tx,sid); h=hear(a); r=difflib.SequenceMatcher(None,norm(tx),norm(h)).ratio()
        if best is None or r>best[0]: best=(r,a,h)
        if r>.985: break
    r,a,h=best; print('Verstanden',round(r,2),'|',round(len(a)/SR,1),'s |',h)
    ra=[];rw=[];c=0
    for x in txs:
        p,w=ref(x,sid); rw+=[[s/PR+c/PR,e/PR+c/PR] for s,e in w]; p=np.concatenate([p,np.zeros(int(.25*PR),np.float32)]); ra.append(p); c+=len(p)
    f=warp(np.concatenate(ra),a); w=[[f(s),f(e)] for s,e in rw]
    env=np.sqrt(np.convolve(a**2,np.ones(882)/882,'same')); loud=np.flatnonzero(env>.02*env.max())
    w[0][0]=min(w[0][0],loud[0]/SR+.02); a_end=min(len(a),loud[-1]+int(.1*SR))
    # Pausen zwischen den Zeilen auf die Laenge aus script.py bringen
    ins=[];c=0
    for (pause,_),x in zip(rows[:-1],txs[:-1]):
        c+=len(x.split()); mid=(w[c-1][1]+w[c][0])/2; lo=int(max(w[c-1][0]+.05,mid-.35)*SR); hi=int(min(w[c][1]-.05,mid+.35)*SR); q=env[lo:hi]<.02*env.max()
        run=(0,0);s0=None
        for i,z in enumerate(np.append(q,False)):
            if z and s0 is None: s0=i
            if not z and s0 is not None:
                if i-s0>run[1]-run[0]: run=(s0,i)
                s0=None
        gap=(run[1]-run[0])/SR
        if gap<.04: print('! keine Pause vor',x[-25:]); continue
        cut=lo+(run[0]+run[1])//2; w[c-1][1]=min(w[c-1][1],(lo+run[0])/SR+.02); w[c][0]=(lo+run[1])/SR
        ins.append((cut,max(0,int((pause-gap)*SR)),c))
    b=[];p0=0;sh=0
    for cut,x,c in ins:
        b+=[a[p0:cut],np.zeros(x,np.float32)]; p0=cut
        for z in w[c:]: z[0]+=x/SR; z[1]+=x/SR
        sh+=x
    b.append(a[p0:a_end]); i0=max(0,loud[0]-int(.03*SR)); a=np.concatenate(b)[i0:].copy(); w=[[s-i0/SR,e-i0/SR] for s,e in w]
    a[:400]*=np.linspace(0,1,400); a[-3000:]*=np.linspace(1,0,3000); a*=.13/np.sqrt((a[np.abs(a)>.02]**2).mean())
    if sid==7: a=sg.sosfilt(sg.butter(2,[110,6500],'bp',fs=SR,output='sos'),a)*.85
    c=0; ws_=tx.split()
    for ri,(pause,ls) in enumerate(rows):
        for j,(sc,l) in enumerate(ls):
            ws=l.split(); s=n/SR+max(0,w[c][0])
            if sc!='+':
                s=n/SR if c==0 else s
                if L: L[-1][3]=s
                L.append([sc,l,s,0]); k=0
            else: L[-1][1]+=' '+l; k=1
            for x,(p,q) in zip(ws,w[c:c+len(ws)]): W.append([x,round(n/SR+max(0,p),3),round(n/SR+max(p+.05,q),3),len(L)-1,k])
            c+=len(ws)
    pause=rows[-1][0]; out+=[a.astype(np.float32),np.zeros(int(pause*SR),np.float32)]; n+=len(a)+int(pause*SR); L[-1][3]=n/SR
a=np.concatenate(out); a/=np.abs(a).max()*1.05; sf.write('voice.wav',a,SR)
# contiguous scenes
for i in range(1,len(L)): L[i-1][3]=L[i][2]
json.dump({'lines':L,'words':W,'end':n/SR},open('t.json','w'),ensure_ascii=False); print('end',n/SR,'lines',len(L)); 
for i,l in enumerate(L): print(i,l[0],round(l[2],2),l[1])
