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
out=[np.zeros(int(.3*SR),np.float32)];n=len(out[0]);L=[];W=[]
for sid,pause,ls in B:
    tx=' '.join(l[1] for l in ls); best=None
    for k in range(14):
        a,w=take(tx,sid); b=np.pad(sg.resample_poly(a,320,441),(4000,8000)).astype('float32'); q=R.create_stream(); q.accept_waveform(16000,b); R.decode_stream(q)
        r=difflib.SequenceMatcher(None,norm(tx),norm(q.result.text)).ratio()
        if best is None or r>best[0]: best=(r,a,w,q.result.text)
        if r>.992: break
    r,a,w,h=best; print(round(r,2),round(len(a)/SR,1),len(w),len(tx.split()),h)
    i0=max(0,int(w[0][0]-.03*SR)); i1=min(len(a),int(w[-1][1]+.12*SR)); a=a[i0:i1].copy(); a[-1500:]*=np.linspace(1,0,1500); a[:200]*=np.linspace(0,1,200)
    a*=.13/np.sqrt((a[np.abs(a)>.02]**2).mean())
    if sid==7: a=sg.sosfilt(sg.butter(2,[120,6500],'bp',fs=SR,output='sos'),a)*1.1
    ws_=tx.split()
    while len(w)<len(ws_):      # espeak glued two words: split where durations fit best
        bs=None
        for i in range(len(w)):
            f=len(ws_[i])/(len(ws_[i])+len(ws_[i+1])); mid=w[i][0]+(w[i][1]-w[i][0])*f; c=w[:i]+[[w[i][0],mid],[mid,w[i][1]]]+w[i+1:]
            tot=sum(b-a_ for a_,b in c); ch_=sum(len(x) for x in ws_[:len(c)]); e=sum(abs((b-a_)/tot-len(x)/ch_) for (a_,b),x in zip(c,ws_))
            if bs is None or e<bs[0]: bs=(e,c,ws_[i:i+2])
        w=bs[1]; print('split',bs[2])
    assert len(w)==len(tx.split()),(len(w),tx); c=0
    for j,(sc,l) in enumerate(ls):
        ws=l.split(); s=(n+w[c][0]-i0)/SR
        if sc!='+':
            if L: L[-1][3]=s if j else L[-1][3]
            L.append([sc,l,s if j else n/SR,0]); k=0
        else: L[-1][1]+=' '+l; k=1
        for x,(p,q) in zip(ws,w[c:c+len(ws)]): W.append([x,round((n+p-i0)/SR,3),round((n+q-i0)/SR,3),len(L)-1,k])
        c+=len(ws)
    out+=[a.astype(np.float32),np.zeros(int(pause*SR),np.float32)]; n+=len(a)+int(pause*SR); L[-1][3]=n/SR
a=np.concatenate(out); a/=np.abs(a).max()*1.05; sf.write('voice.wav',a,SR)
# contiguous scenes
for i in range(1,len(L)): L[i-1][3]=L[i][2]
json.dump({'lines':L,'words':W,'end':n/SR},open('t.json','w'),ensure_ascii=False); print('end',n/SR,'lines',len(L)); 
for i,l in enumerate(L): print(i,l[0],round(l[2],2),l[1])
