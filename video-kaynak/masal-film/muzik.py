import wave,numpy as np,json
from scipy.signal import stft,istft,resample_poly,butter,sosfilt
sr=44100
def rd(f):
    w=wave.open(f);a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768;return a.reshape(-1,w.getnchannels())
j=rd('jingle.wav'); D=json.load(open('tl.json'))['total']
# --- döngü noktası: kromagram + vuruş benzerliği
m=j.mean(1);f,t,Z=stft(m,sr,nperseg=4096,noverlap=4096-441);A=np.abs(Z);fr=t[1]-t[0]
flux=np.maximum(0,np.diff(np.log1p(50*A[(f>60)&(f<6000)]),axis=1)).sum(0);flux=(flux-flux.mean())/flux.std()
ch=np.zeros((12,A.shape[1]))
for k in range(12):
    idx=[i for i in range(len(f)) if 80<f[i]<2000 and int(round(12*np.log2(f[i]/440)))%12==k];ch[k]=np.log1p(20*A[idx]).sum(0)
ch=(ch-ch.mean(0))/(ch.std(0)+1e-6)
ac=np.array([np.dot(flux[:-l],flux[l:])/len(flux[l:]) for l in range(30,120)]);beat=(30+ac.argmax())*fr;print('vuruş',round(beat,3),'bpm',round(60/beat,1))
n=int(4/fr);nb=int(1/fr)
def skor(o,i):
    a=int((o-1)/fr);b=int((i-1)/fr)
    if b<0 or a<0 or a+n+nb>ch.shape[1]: return -9
    return float((ch[:,a:a+n+nb:3]*ch[:,b:b+n+nb:3]).mean()+.6*(flux[a:a+n+nb]*flux[b:b+n+nb]).mean())
b1=sorted(((skor(o,i),o,i) for o in np.arange(44,52.6,.05) for i in np.arange(1,8,.05)),reverse=True)[0]
o1,i1=max(((o,b1[2]+d) for o in np.arange(b1[1]-.06,b1[1]+.06,.01) for d in np.arange(-.06,.06,.01)),key=lambda x:skor(*x))
b2=sorted(((skor(o,o-st),o,o-st) for st in np.arange(7.6,10,.02) for o in np.arange(20,44,.25)),reverse=True)[0]
print('uzun döngü',b1,(o1,i1),'kısa döngü',b2)
END=57.2;xf=.12
def join(a,b):
    n=int(xf*sr);w=np.linspace(0,1,n)[:,None];a=a.copy();a[-n:]=a[-n:]*np.cos(w*np.pi/2)+b[:n]*np.sin(w*np.pi/2);return np.concatenate([a,b[n:]])
cut=lambda x,y:j[int((x)*sr):int((y)*sr)]
ks=b2[1]-b2[2];h=xf/2
total=END+(o1-i1)+2*ks;st=total-D
p=[cut(max(0,st),b2[1]+h),cut(b2[2]-h,o1+h),cut(i1-h,b2[1]+h),cut(b2[2]-h,END)]
if st<0: n0=int(.9*sr);p[0]=p[0].copy();p[0][:n0]*=np.linspace(0,1,n0)[:,None];p[0]=np.concatenate([np.zeros((int(-st*sr),2)),p[0]])
out=p[0]
for q in p[1:]: out=join(out,q)
out=out[:int(D*sr)];out=np.pad(out,((0,int(D*sr)-len(out)),(0,0)))
j1=b2[1]-st;j2=j1+o1-b2[2];j3=j2+b2[1]-i1;print('müzik',round(len(out)/sr,2),'baş',round(st,2),'ek yerleri',[round(x,1) for x in(j1,j2,j3)])
# --- sözleri geri plana al: ortadaki (vokal) bileşeni 220-6000 Hz'te kıs
f,t,Lz=stft(out[:,0],sr,nperseg=2048);_,_,Rz=stft(out[:,1],sr,nperseg=2048)
sim=2*np.abs(Lz*np.conj(Rz))/(np.abs(Lz)**2+np.abs(Rz)**2+1e-9);ph=np.cos(np.angle(Lz)-np.angle(Rz));c=np.clip((sim*np.maximum(ph,0)-.62)/.26,0,1)
band=np.interp(f,[150,300,5500,8000],[0,1,1,0])[:,None];gn=1-c*band*.8
_,l=istft(Lz*gn,sr,nperseg=2048);_,r=istft(Rz*gn,sr,nperseg=2048);inst=np.stack([l,r],1)[:len(out)]
def sv(n,a):
    w=wave.open(n,'w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(a,-1,1)*32767).astype(np.int16).tobytes());w.close()
sv('muzik_tam.wav',out);sv('muzik_geri.wav',inst);print('oran dB',20*np.log10(np.sqrt((inst**2).mean())/np.sqrt((out**2).mean())))
