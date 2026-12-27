import json,re,wave,numpy as np
M=json.load(open('metin.json')); S=[]
for k,t in M:
    for m in re.finditer(r'[^.…?!:]+[.…?!:]+[”"]?\s*',t): S.append((k,m.group().strip()))
w=wave.open('ses.wav');sr=44100;a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
h=441;n=len(a)//h;e=np.sqrt((a[:n*h].reshape(n,h)**2).mean(1));e=np.convolve(e,np.ones(3)/3,'same');q=e<10**(-37/20)
sil=[];i=0
while i<n:
    if q[i]:
        j=i
        while j<n and q[j]: j+=1
        if j-i>=9: sil.append((i/100,j/100))
        i=j
    else: i+=1
start=sil[0][1] if sil[0][0]<.05 else 0; end=sil[-1][0] if sil[-1][1]>n/100-.05 else n/100
c=[s for s in sil if s[0]>start+.2 and s[1]<end-.1]
N=len(S);L=[len(s)+3 for k,s in S]; last=[i==N-1 or S[i][0]!=S[i+1][0] for i in range(N)]
speech=lambda x,y:sum(max(0,min(y,s1)-max(x,s0)) for s0,s1 in seg)
seg=[];p=start
for s in c: seg.append((p,s[0]));p=s[1]
seg.append((p,end)); tot=sum(y-x for x,y in seg); r=tot/sum(L); print('konuşma',round(tot,1),'aday',len(c),'cümle',N,'kar/sn',round(1/r,1))
K=len(seg);INF=1e9;D=np.full((N+1,K+1),INF);B=np.zeros((N+1,K+1),int);D[0,0]=0;cs=np.concatenate([[0],np.cumsum([y-x for x,y in seg])])
for i in range(1,N+1):
    for j in range(i,K+1):
        gap=(c[j-1][1]-c[j-1][0]) if j<K else 1
        pen=-(min(gap,1.0)*2.2) + (0 if not last[i-1] or gap>.45 else 1.5)
        for m in range(i-1,j):
            if D[i-1,m]>=INF: continue
            d=cs[j]-cs[m];x=L[i-1]*r;v=D[i-1,m]+((d-x)/(.25*x+.18))**2+pen
            if v<D[i,j]: D[i,j]=v;B[i,j]=m
j=K;R=[]
for i in range(N,0,-1): m=B[i,j];R.append([seg[m][0],seg[j-1][1]]);j=m
R=R[::-1]
for (k,s),(x,y) in zip(S,R): print(f'{x:6.2f} {y:6.2f} {len(s)/(y-x):5.1f}  {k:9} {s[:70]}')
json.dump(R,open('sure_ham.json','w'))
# virgül çapaları + paragraf aralarına nefes
A=[]
for (k,s),(x,y) in zip(S,R):
    an=[]
    for m in re.finditer(r'[,;]|gruplarla',s):
        i=m.end(); ex=x+(y-x)*i/len(s); cand=[(abs((g0+g1)/2-ex),g0,g1) for g0,g1 in sil if x<g0 and g1<y and abs((g0+g1)/2-ex)<.55]
        if cand: _,g0,g1=min(cand); 
        if cand and (not an or g0>an[-1][1]): an.append([i,g0,g1])
    A.append(an)
LEAD=.75;ex=LEAD;cuts=[];shift=[]
EXTRA={'ev':.2,'psikolog':.2,'yemek':.25,'gelisim':.25,'seans':.25,'atolye':.3,'referans':.5,'veli':.55,'aksam':.35,'kahraman':.5,'son':.95}
for i,(k,s) in enumerate(S):
    if i and S[i-1][0]!=k: cuts.append(((R[i-1][1]+R[i][0])/2,EXTRA[k])); ex+=EXTRA[k]
    if s=='Sizin çocuğunuz.': cuts.append(((R[i-1][1]+R[i][0])/2,.35)); ex+=.35
    shift.append(ex)
out=[np.zeros(int(LEAD*sr))];p=0
for t,d in cuts: out+= [a[int(p*sr):int(t*sr)],np.zeros(int(d*sr))]; p=t
out.append(a[int(p*sr):]); v=np.concatenate(out)
vw=wave.open('anlatim.wav','w');vw.setnchannels(1);vw.setsampwidth(2);vw.setframerate(sr);vw.writeframes((v*32767).astype(np.int16).tobytes());vw.close()
json.dump([[x+d,y+d,[[i,g0+d,g1+d] for i,g0,g1 in an]] for (x,y),d,an in zip(R,shift,A)],open('sure.json','w'))
print('anlatım',len(v)/sr,[len(x) for x in A])
