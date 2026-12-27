// ---------- zaman çizelgesi, geçişler, kare çizimi ----------
const TR={ev:.8,psikolog:.7,yemek:.85,gelisim:.7,seans:.8,atolye:.7,referans:.72,veli:1.1,aksam:.85,kahraman:.85,son:.9};
let TL=null;
function buildTL(M,sure){ // sure: gerçek seslendirmeden [ [başla,bitir], ... ] cümle cümle; yoksa tahmin
  const cps=15.9,sg=.30,pg=.75;let T=1.0,n=0;const P=M.map(([k,txt],pi)=>{const re=/[^.…?!:]+[.…?!:]+[”"]?\s*/g;const ss=[];let m;while((m=re.exec(txt)))ss.push([m.index,m.index+m[0].trimEnd().length]);
    const sen=ss.map(([a,b],i)=>{let s,e,an=[];if(sure){[s,e,an]=sure[n]}else{s=T;e=T+(b-a)/cps;T=e+(i==ss.length-1?pg:sg)}n++;return{a,b,s,e,an:[[0,s,s],...(an||[]),[b-a,e,e]]}});return{k,txt,sen}});
  P.forEach((p,i)=>{p.start=i?p.sen[0].s-.5:0});P.forEach((p,i)=>{p.end=i<P.length-1?P[i+1].start:p.sen.at(-1).e+3.7});
  P.forEach(p=>{const at=i=>{for(const q of p.sen)if(i<q.b){const j=Math.max(0,i-q.a);for(let k=1;k<q.an.length;k++)if(j<q.an[k][0]||k==q.an.length-1){const A=q.an[k-1],B=q.an[k];return A[2]+(B[1]-A[2])*cl((j-A[0])/(B[0]-A[0]))}};return p.sen.at(-1).e};p.L=w=>{const i=p.txt.indexOf(w);if(i<0)throw Error('söz yok: '+w);return at(i)-p.start};p.L.dur=p.end-p.start;p.L.total=p.end-p.start});
  return{P,total:P.at(-1).end,n}}
const BUF=mk(W,H),bq=BUF.getContext('2d');
const jag=(x,s)=>Math.sin(x*.021+s)*13+Math.sin(x*.057+s*3)*8+(rnd(Math.floor(x/9)+s*77)-.5)*13;
const X={
 iris(g,p,A,B,cx,cy,sh){A(g);const r=ic(p)*0+io(p);g.save();g.beginPath();const s=lerp(.02,1,Math.pow(p,2.1));if(sh=='kapi'){const w=1500*s,h=2600*s;g.roundRect(cx-w/2,cy-h*.62,w,h,[w/2,w/2,0,0])}else g.arc(cx,cy,s*1500,0,TAU);g.clip();B(g);g.fillStyle=`rgba(255,226,150,${(1-p)*.9})`;g.fillRect(0,0,W,H);g.restore()},
 sayfa(g,p,A,B){B(g);bq.clearRect(0,0,W,H);A(bq);const th=io(p)*1.62,c=Math.cos(th),s=Math.sin(th),N=60;g.save();g.fillStyle=`rgba(20,16,30,${.45*(1-p)})`;g.fillRect(0,0,W,H);if(c>0)for(let i=0;i<N;i++){const u=i/N,x=u*W*c,z=1+u*s*.42,h=H*z,bend=Math.sin(u*Math.PI)*s*40;g.drawImage(BUF,u*W,0,W/N+1,H,x+bend*c,(H-h)/2,W/N*c+1.6,h)}g.fillStyle=`rgba(20,14,8,${.42*s})`;if(c>0)g.fillRect(0,0,W*c+30,H);g.restore()},
 yirt(g,p,A,B,yon){const q=io(p);B(g);g.save();const lim=yon=='yan'?lerp(-60,W+80,q):lerp(H+80,-80,q);const path=(o,sd)=>{g.beginPath();if(yon=='yan'){g.moveTo(W+200,-50);for(let y=-50;y<=H+50;y+=9)g.lineTo(lim+o+jag(y,sd),y);g.lineTo(W+200,H+50)}else{g.moveTo(-50,-200);for(let x=-50;x<=W+50;x+=9)g.lineTo(x,lim+o+jag(x,sd));g.lineTo(W+50,-200)}g.closePath()};
   g.shadowColor='rgba(20,24,40,.5)';g.shadowBlur=36;g.fillStyle='#FFFDF6';path(yon=='yan'?-24:24,2);g.fill();g.shadowColor='transparent';path(0,5);g.clip();A(g);g.restore()},
 perde(g,p,A,B,t){A(g);curtains(g,io(p),t)},
 isik(g,p,A,B){if(p<.5){A(g);const r=1250*(1-io(p/.5));g.save();g.fillStyle='#0D1024';g.beginPath();g.rect(0,0,W,H);g.arc(540,960,Math.max(0,r),0,TAU,true);g.fill();g.restore()}else{B(g);g.fillStyle=`rgba(13,16,36,${1-seg(p,.5,1)})`;g.fillRect(0,0,W,H)}}
};
const TY={ev:(g,p,A,B)=>X.iris(g,p,A,B,540,1200),psikolog:(g,p,A,B)=>X.iris(g,p,A,B,540,1390),yemek:(g,p,A,B)=>X.sayfa(g,p,A,B),gelisim:(g,p,A,B)=>X.yirt(g,p,A,B),seans:(g,p,A,B)=>X.iris(g,p,A,B,560,1400),atolye:(g,p,A,B)=>X.yirt(g,p,A,B,'yan'),referans:(g,p,A,B,t)=>X.perde(g,p,A,B,t),veli:(g,p,A,B)=>X.isik(g,p,A,B),aksam:(g,p,A,B)=>X.sayfa(g,p,A,B),kahraman:(g,p,A,B)=>X.sayfa(g,p,A,B),son:(g,p,A,B)=>X.iris(g,p,A,B,540,1330)};
const cv=document.getElementById('c'),G=cv.getContext('2d',{alpha:false});
function kare(T){const P=TL.P;let i=P.length-1;while(i>0&&T<P[i].start)i--;const p=P[i],t=T-p.start,d=TR[p.k]||0;G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;G.globalCompositeOperation='source-over';
  const D=(q,tt)=>g=>{g.save();S[q.k](g,tt,q.L);g.restore()};if(i&&t<d)TY[p.k](G,t/d,D(P[i-1],T-P[i-1].start),D(p,t),t);else D(p,t)(G)}
async function yukle(){const im=src=>new Promise((o,x)=>{const m=new Image;m.onload=()=>createImageBitmap(m).then(o);m.onerror=()=>x(Error(src));m.src=src});
  const names='ucurtma1 ucus yapim ekipmasa cikartma boya dans sahne kitap canta kurabiye celenk2 kalp masa selfi p2027 uclu kedi kart nisanekip agaclar yerde tepsi'.split(' ');
  await Promise.all(names.map(async n=>IMG[n]=await im(`/a/${n}.jpg`)));IMG.logo=await im('/a/logo.png');for(const n of ['gulsah','dilge','barbaros'])IMG[n]=await im(`/a/${n}-s.png`);
  for(const [k,n] of [['nisan',150],['yeniyil',150],['selam',198]])VID[k]=await Promise.all([...Array(n)].map((_,i)=>im(`/a/${k}/${String(i+1).padStart(3,'0')}.jpg`)));
  await Promise.all(['600 40px FredokaV','700 40px FredokaV','700 40px NunitoV','800 40px NunitoV','600 40px NunitoV','700 40px PlaypenV','600 40px PlaypenV'].map(f=>document.fonts.load(f,'Aşığ İıçöü')));
  const M=await(await fetch('/metin.json')).json();let sure=null;try{const r=await fetch('/sure.json');if(r.ok)sure=await r.json()}catch(e){}TL=buildTL(M,sure);return{total:TL.total,n:TL.n,p:TL.P.map(p=>[p.k,+p.start.toFixed(2),+p.end.toFixed(2),p.sen.map(s=>[+s.s.toFixed(2),+s.e.toFixed(2)])])}}

function olaylar(){const E=[],q={};TL.P.forEach(p=>q[p.k]=p);const a=(k,ty,t,g=1)=>E.push([+(q[k].start+t).toFixed(3),ty,g]);const L=k=>q[k].L;
 let l=L('kitap'),op=l('Her sabah')-.55;a('kitap','gum',.12,.7);a('kitap','sayfa',op+.1,1.1);a('kitap','pir',op+.8,.8);[0,1,2].forEach(i=>a('kitap','pop',l('anneler')-.3+i*.16,.6));[0,1,2].forEach(i=>a('kitap','pop',l('soru')-.45+i*.14,.7));
 l=L('ev');a('ev','pir',.05,.9);[.35,.7,.95].forEach(x=>a('ev','pop',x,.5));a('ev','vin',l('Burası')-.2,.8);['Bornova','bahçeli','sıcacık'].forEach(w=>a('ev','pop',l(w)-.05,.7));a('ev','vin',l.dur-.9,.9);
 l=L('psikolog');a('psikolog','pop',.6,.5);a('psikolog','pop',.75,.5);a('psikolog','vin',l('diğeri')-.3,1);[0,1,2].forEach(i=>a('psikolog','kagit',l('hep çocuk')+.3+i*.18,.7));a('psikolog','vin',l('Bahçemiz')-.2,.6);a('psikolog','pop',l('Bahçemiz')+.2,.8);
 l=L('yemek');a('yemek','sayfa',0,1);for(let i=0;i<4;i++)a('yemek','tik',.55+i*.32,.7);const k=l('Kahvaltı')-.62,o=l('öğle yemeği')-.08;a('yemek','vin',k-.05,.6);for(let i=0;i<8;i++)a('yemek','cin',k+.36+i*.05,.35);a('yemek','vin',o-.1,.7);for(let i=0;i<4;i++)a('yemek','cin',o+.36+i*.05,.4);a('yemek','gum',l('dahil')-.12,1.3);
 l=L('gelisim');a('gelisim','yirt',.05,1);a('gelisim','yuksel',l('İki')+.2,.6);['Hareketle','keşifle','oyunla'].forEach(w=>a('gelisim','vin',l(w)-.2,.8));
 l=L('seans');a('seans','pir',.05,.7);a('seans','pop',.5,.7);a('seans','yuksel',l('oyunla anlatır'),.6);[0,1,2,3].forEach(i=>a('seans','pop',l('Çocuğunuzun')+.2+i*.16,.5));a('seans','vin',l('psikologlarımız')-.25,.9);['oyun terapisi','birebir'].forEach(w=>a('seans','pop',l(w)-.05,.8));a('seans','pop',l('Üstelik')+.1,.8);
 l=L('atolye');a('atolye','yirt',.05,1);['uçurtma','şarkı','Boyuyor','dans','İngilizce','çocuk yogası'].forEach(w=>a('atolye','kagit',l(w)-.12,1.1));a('atolye','vin',l('Üstelik')-.2,1.2);for(let i=0;i<10;i++)a('atolye','pop',l('on kişilik')-.3+i*.1,.3);a('atolye','pop',l('Çünkü')+.05,.7);
 l=L('referans');a('referans','perde',.05,1);a('referans','perde',.8,1);['Bornova','iş birliğiyle','Yirmi','uçurtma'].forEach(w=>a('referans','vin',l(w)-.25,.8));for(let i=0;i<12;i++)a('referans','klik',l('Sahnede')-.28+i*.11,.55);
 l=L('veli');a('veli','pir',.6,.5);['“Gülşah','“Çok güzel','“Çocuklarımız'].forEach(w=>a('veli','kagit',l(w)-.3,.9));
 l=L('aksam');a('aksam','sayfa',0,1);a('aksam','kagit',l('Her ay')-.1,.8);a('aksam','pop',l('her cuma'),.8);for(let i=0;i<9;i++)a('aksam','tahta',l('psikologlarımızın')+i*.17,.7);a('aksam','pop',l('Konuşan'),.7);
 l=L('kahraman');a('kahraman','sayfa',0,1);a('kahraman','karala',l('Sizin')-.1,1);a('kahraman','pir',l('Sizin')+.25,1);
 l=L('son');a('son','pir',.05,.9);a('son','pop',.3,.6);a('son','pop',l('ön kayıt'),.8);a('son','vin',l('Ücretsiz')-.25,.9);a('son','pop',l('Ücretsiz')+.2,.8);a('son','konfeti',l('Gelin')+1.35,1);a('son','pir',l('Gelin')+1.4,1);return E.sort((x,y)=>x[0]-y[0])}
