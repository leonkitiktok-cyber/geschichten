import sys,subprocess,os
ENDC=('Teil 2?','Was ist im Paket?'); PV_=(.2,.6,.95)
sys.path[:0]=['.',os.path.dirname(os.path.abspath(__file__))]
from scenes import *
if os.path.exists('ep.py'): from ep import *
FPS=60; VG=vig(); N=np.clip(noise(),-14,14); NP=np.clip(N,0,255).astype(np.uint8); NM=np.clip(-N,0,255).astype(np.uint8)
# caption chunks
ch=[];cur=[]
for w in T['words']:
    if cur and (cur[-1][3:]!=w[3:] or len(cur)>=3 or sum(len(x[0])+1 for x in cur)+len(w[0])>17): ch.append(cur);cur=[]
    cur.append(w)
ch.append(cur); CAP=[]
def cap(words,act):
    l=L(W,340); size=92; c=l.c; c.select_font_face('Poppins',0,1); c.set_font_size(size); ln=[[]];
    ww=[c.text_extents(w[0])[4] for w in words]; sp=26; tot=0
    for i,w in enumerate(ww):
        if tot+w>850 and ln[-1]: ln.append([]);tot=0
        ln[-1].append(i);tot+=w+sp
    for r,row in enumerate(ln):
        x=(W-(sum(ww[i] for i in row)+sp*(len(row)-1)))/2; y=130+r*112
        for i in row:
            c.move_to(x,y); c.text_path(words[i][0]); c.set_line_join(1); c.set_line_width(20); c.set_source_rgba(0,0,0,.92); c.stroke_preserve()
            c.set_source_rgba(*hx('#ffc845' if i==act else '#ffffff')); c.fill(); x+=ww[i]+sp
    return l.arr()
for i,k in enumerate(ch):
    e=ch[i+1][0][1] if i+1<len(ch) else k[-1][2]+.25
    e=min(e,k[-1][2]+.3)
    for j,w in enumerate(k): CAP.append((w[1],k[j+1][1] if j+1<len(k) else e,k,j,k[0][1]))
cache={}
e=L()
def fit(t,y,s,c):
    e.c.select_font_face('Poppins',0,1); e.c.set_font_size(s); w=e.c.text_extents(t)[4]; e.text(t,540,y,s*min(1,860/w),c,'Poppins',1,1,'c')
fit(ENDC[0],860,170,'#ffffff'); fit(ENDC[1],980,66,'#ffc845'); EC=e.arr()
def finish(im,t,fi):
    im=cv2.multiply(im,VG,scale=1/255); r=random.Random(fi//4); a,b=r.randrange(64),r.randrange(64)
    n=NP[a:a+H,b:b+W]; m=NM[a:a+H,b:b+W]; im=cv2.subtract(cv2.add(im,cv2.merge([n]*3)),cv2.merge([m]*3))
    for q,(s,e,k,j,c0) in enumerate(CAP):
        if s<=t<e:
            if q not in cache: cache.clear(); cache[q]=cap(k,j)
            over(im,cache[q],0,1215+14*(1-out((t-c0)/.12))); break
    return im
total=T['end']+END
def frame(name,fn,s,d,fi):
    t=fi/FPS
    if name=='end': im=np.zeros((H,W,3),np.uint8); over(im,EC,0,0,out((t-s)/.4)); return im
    return finish(fn(t-s,d),t,fi)
segs=[(n,s,(order[i+1][1] if i+1<len(order) else T['end'])) for i,(n,s,_) in enumerate(order)]+[('end',T['end'],total)]
if __name__=='__main__':
    if sys.argv[1]=='still':
        ims=[]
        for n,s,en in segs[:-1]:
            fn=SC[n]()
            for p in PV_:
                fi=int((s+(en-s)*p)*FPS); ims.append(cv2.resize(frame(n,fn,s,en-s,fi),(360,640),interpolation=cv2.INTER_AREA))
        while len(ims)%6: ims.append(ims[0]*0)
        for z in range(0,len(ims),12):
            g=ims[z:z+12]; g=np.vstack([np.hstack(g[i:i+6]) for i in range(0,len(g),6)]); cv2.imwrite(f'st{z//12}.jpg',g[:,:,::-1])
    else:
        w=int(sys.argv[2])
        for i,(n,s,en) in enumerate(segs):
            if i%2!=w or (len(sys.argv)>3 and n not in sys.argv[3:]): continue
            cv2.setNumThreads(1)
            fn=SC[n]() if n!='end' else None; a,b=round(s*FPS),round(en*FPS); tmp=f'seg{i:02d}.tmp.mp4'
            p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 60 -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -crf 19 -preset veryfast -threads 1 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {tmp}'.split(),stdin=subprocess.PIPE)
            for fi in range(a,b): p.stdin.write(frame(n,fn,s,en-s,fi).tobytes())
            p.stdin.close(); assert p.wait()==0; os.rename(tmp,f'seg{i:02d}.mp4'); print(n,b-a,flush=True)
