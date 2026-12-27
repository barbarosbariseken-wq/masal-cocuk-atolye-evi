import wave,numpy as np,json
from scipy.signal import butter,sosfilt,sosfiltfilt,lfilter
sr=44100;rng=np.random.default_rng(5)
def rd(f):
    w=wave.open(f);a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float64)/32768;return a.reshape(-1,w.getnchannels())
D=json.load(open('tl.json'))['total'];N=int(D*sr)
T=lambda d:np.arange(int(d*sr))/sr
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def sweep(d,f0,f1,q=.35):
    n=int(d*sr);x=rng.normal(size=n);o=np.zeros(n);K=24;e=np.linspace(0,1,K+1)
    for k in range(K):
        f=f0*(f1/f0)**((k+.5)/K);w=np.interp(np.arange(n)/n,[e[max(0,k-1)],(e[k]+e[k+1])/2,e[min(K,k+2)]],[0,1,0],0,0);o+=bp(x,f*(1-q),min(f*(1+q),20000))*w
    return o/np.abs(o).max()
def bell(f,d=1.4,g=1):t=T(d);return g*(np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*7)+.15*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*14))*np.exp(-t*4)*np.minimum(1,t/.002)
def mix(d,*p):
    o=np.zeros(int(d*sr))
    for t,x in p:i=int(t*sr);k=min(len(x),len(o)-i);o[i:i+k]+=x[:k]
    return o
t=T(.13);pop=np.sin(2*np.pi*np.cumsum(420+900*np.exp(-((t-.05)/.035)**2)*1.0)/sr)*np.exp(-t*34)*np.minimum(1,t/.003)
t=T(.5);gum=np.sin(2*np.pi*np.cumsum(55+120*np.exp(-t*38))/sr)*np.exp(-t*11)+.35*bp(rng.normal(size=len(t)),200,1800)*np.exp(-t*45)
n=int(.62*sr);e=np.linspace(0,1,n);sayfa=sweep(.62,900,5200)*np.sin(np.pi*e**.7)**1.5*(1+.35*np.sin(e*70));sayfa+=.5*np.pad(bp(rng.normal(size=int(.06*sr)),1200,6000)*np.exp(-T(.06)*60),(int(.5*sr),n-int(.5*sr)-int(.06*sr)))
yirt=bp(rng.normal(size=int(.62*sr)),1400,9000)*(rng.random(int(.62*sr))**6*4+.25)*np.sin(np.pi*np.linspace(0,1,int(.62*sr)))**.6
x=np.linspace(0,1,int(.5*sr));vin=sweep(.5,350,2600)*np.sin(np.pi*x)**2
perde=sweep(.95,250,900,.5)*np.sin(np.pi*np.linspace(0,1,int(.95*sr)))**1.2
pir=mix(2.2,*[(i*.055,bell(f,1.6,.5)) for i,f in enumerate([1047,1319,1568,2093,2637,3136])])
t=T(.12);kagit=bp(rng.normal(size=len(t)),900,7000)*np.exp(-t*42)+.5*np.sin(2*np.pi*150*t)*np.exp(-t*50)
t=T(.05);tik=bp(rng.normal(size=len(t)),2200,5200)*np.exp(-t*160)+.4*np.sin(2*np.pi*1900*t)*np.exp(-t*130)
cin=bell(2350,.5,.6)+.4*bell(3570,.5,.6)
t=T(.16);tahta=(np.sin(2*np.pi*520*t)+.6*np.sin(2*np.pi*1210*t)*np.exp(-t*30))*np.exp(-t*38)+.3*bp(rng.normal(size=len(t)),500,3000)*np.exp(-t*90)
klik=mix(.12,(0,tik),(.045,tik*.7))
t=T(1.15);karala=bp(rng.normal(size=len(t)),1800,6500)*np.abs(np.sin(2*np.pi*4.6*t))**.7*np.minimum(1,(1.15-t)*6)*.7
yuksel=mix(2.4,*[(i*.16,bell(f,.7,.5)) for i,f in enumerate([523,587,659,784,880,1047,1175,1319,1568])])
konfeti=mix(1.6,(0,gum*.5),(0,sweep(.35,3000,900)*np.linspace(1,0,int(.35*sr))**2),*[(.1+rng.random()*1.1,bell(rng.choice([2093,2637,3136,3520]),.4,.16)) for _ in range(16)])
B=dict(pop=pop,gum=gum,sayfa=sayfa,yirt=yirt,vin=vin,perde=perde,pir=pir,kagit=kagit,tik=tik,cin=cin,tahta=tahta,klik=klik,karala=karala,yuksel=yuksel,konfeti=konfeti)
G=dict(pop=.20,gum=.42,sayfa=.16,yirt=.17,vin=.10,perde=.17,pir=.10,kagit=.20,tik=.16,cin=.10,tahta=.22,klik=.12,karala=.09,yuksel=.09,konfeti=.22)
fx=np.zeros((N,2))
for i,(t0,k,g) in enumerate(json.load(open('olay.json'))):
    b=B[k]/np.abs(B[k]).max()*G[k]*g;s=max(0,int((t0-(.12 if k=='vin' else 0))*sr));m=min(len(b),N-s);pan=((i*37)%7-3)/9
    if m>0: fx[s:s+m,0]+=b[:m]*(1-max(0,pan));fx[s:s+m,1]+=b[:m]*(1+min(0,pan))
# kısa oda yankısı
ir=rng.normal(size=(int(.5*sr),2))*np.exp(-np.arange(int(.5*sr))/sr*11)[:,None];from scipy.signal import fftconvolve
fx=fx*.9+np.stack([fftconvolve(fx[:,c],ir[:,c])[:N] for c in (0,1)],1)*.012
v=rd('anlatim.wav')[:,0];v=np.pad(v,(0,max(0,N-len(v))))[:N];v=sosfilt(butter(2,75,'high',fs=sr,output='sos'),v)
# zarf ve kısma
e=np.sqrt(np.convolve(v**2,np.ones(2205)/2205,'same'));act=(e>.012).astype(float)
hold=int(.45*sr);from scipy.ndimage import maximum_filter1d,gaussian_filter1d
act=maximum_filter1d(act[::100],int(2*hold/100));act=gaussian_filter1d(act,sr/100*.16);act=np.repeat(act,100)[:N];act=np.pad(act,(0,N-len(act)))
tam=rd('muzik_tam.wav')[:N];ger=rd('muzik_geri.wav')[:N];tam=np.pad(tam,((0,N-len(tam)),(0,0)));ger=np.pad(ger,((0,N-len(ger)),(0,0)))
# konuşma altında 1-4 kHz çukuru
F=np.fft.rfftfreq(N,1/sr);dip=1-.55*np.exp(-(np.log2(np.maximum(F,1)/2200)/1.0)**2);ger=np.stack([np.fft.irfft(np.fft.rfft(ger[:,c])*dip,N) for c in (0,1)],1)
rms=lambda x:np.sqrt((x**2).mean());V=v/ (np.sqrt((v[np.abs(e)>.012]**2).mean()))*10**(-19/20)
M=ger/rms(ger)*10**(-35.5/20)*act[:,None]+tam/rms(tam)*10**(-26/20)*(1-act)[:,None]
tt=np.arange(N)/sr;M*=np.minimum(1,tt/.35)[:,None]*np.clip((D-tt)/1.6,0,1)[:,None]
def sv(n,a):
    a=np.tanh(a*1.0)if False else a;w=wave.open(n,'w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(a,-.97,.97)*32767).astype(np.int16).tobytes());w.close()
sv('karisim_ham.wav',V[:,None]*np.ones((1,2))+M+fx*.62)
print('konuşma sırasında ses/müzik farkı dB',round(20*np.log10(rms(V[act>.9])/rms(M[act>.9])),1),'efekt',round(20*np.log10(rms(fx*.62)),1))
