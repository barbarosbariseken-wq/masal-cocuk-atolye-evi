// ---------- temel ----------
const W=1080,H=1920,TAU=Math.PI*2;
const C={navy:'#1F3A5F',deep:'#132440',ink:'#1B2B3A',cream:'#FFF6E6',paper:'#FFFBF2',coral:'#E8735F',yel:'#FFD27A',grn:'#2F6F62',mint:'#CFE6DE',pink:'#F3A6C0',sky:'#BFE0F2',tan:'#D9A86C',red:'#B5283A',gold:'#E9B44C'};
const cl=(x,a=0,b=1)=>x<a?a:x>b?b:x, lerp=(a,b,p)=>a+(b-a)*p, seg=(t,a,b)=>cl((t-a)/(b-a));
const oc=p=>1-Math.pow(1-p,3), ic=p=>p*p*p, io=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2, os=p=>1-Math.pow(1-p,5);
const ob=(p,k=1.7)=>p<=0?0:p>=1?1:1+(k+1)*Math.pow(p-1,3)+k*Math.pow(p-1,2);
const el=p=>p<=0?0:p>=1?1:Math.pow(2,-9*p)*Math.sin((p*8-.75)*TAU/3)+1;
const sw=(t,f=3,d=3)=>t<0?0:Math.exp(-t*d)*Math.sin(t*f*TAU);        // sönen salınım
const rnd=s=>{let x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const F={h:'FredokaV',b:'NunitoV',w:'PlaypenV'};
const font=(g,s,w=600,f='h')=>{g.font=`${w} ${s}px ${F[f]}`};
function mk(w,h){const c=document.createElement('canvas');c.width=Math.ceil(w);c.height=Math.ceil(h);return c}
// kâğıt dokusu
const NOISE=(()=>{const c=mk(512,512),g=c.getContext('2d'),d=g.createImageData(512,512);let s=7;const R=()=>(s=(s*16807)%2147483647)/2147483647;
  for(let i=0;i<d.data.length;i+=4){const v=R();const k=v<.5?0:255;d.data[i]=d.data[i+1]=d.data[i+2]=k;d.data[i+3]=R()*26}
  g.putImageData(d,0,0);g.globalAlpha=.10;g.lineWidth=1;for(let i=0;i<420;i++){g.strokeStyle=R()<.5?'#000':'#fff';g.beginPath();const x=R()*512,y=R()*512,a=R()*6;g.moveTo(x,y);g.quadraticCurveTo(x+Math.cos(a)*9,y+Math.sin(a)*9,x+Math.cos(a+.8)*18,y+Math.sin(a+.8)*18);g.stroke()}
  return c})();
const SP={};
// sprite: draw(g) w×h alana çizer; gölge ve doku bir kez pişirilir
function spr(key,w,h,draw,o={}){
  if(SP[key])return SP[key];
  const pad=o.pad??54,c1=mk(w+pad*2,h+pad*2),g=c1.getContext('2d');g.translate(pad,pad);draw(g);
  if(o.grain!==0){g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-atop';g.globalAlpha=o.grain??.8;g.fillStyle=g.createPattern(NOISE,'repeat');g.fillRect(0,0,c1.width,c1.height)}
  if(o.sh===0){c1.pad=pad;c1.w=w;c1.h=h;return SP[key]=c1}
  const c=mk(c1.width,c1.height),q=c.getContext('2d');q.shadowColor=o.shc||'rgba(20,28,48,.36)';q.shadowBlur=o.blur??22;q.shadowOffsetY=o.sy??11;q.shadowOffsetX=o.sx??4;q.drawImage(c1,0,0);
  c.pad=pad;c.w=w;c.h=h;return SP[key]=c;
}
function put(g,s,x,y,o={}){
  const a=o.a??1;if(a<=.003)return;const sx=(o.s??1)*(o.sx??1),sy=(o.s??1)*(o.sy??1);if(Math.abs(sx)<.002||Math.abs(sy)<.002)return;
  g.save();g.globalAlpha*=a;g.translate(x,y);if(o.r)g.rotate(o.r);if(o.k)g.transform(1,0,o.k,1,0,0);g.scale(sx,sy);
  g.drawImage(s,-s.pad-(o.ax??.5)*s.w,-s.pad-(o.ay??.5)*s.h);g.restore();
}
const rr=(g,x,y,w,h,r)=>{g.beginPath();g.roundRect(x,y,w,h,r)};
const circ=(g,x,y,r)=>{g.beginPath();g.arc(x,y,r,0,TAU)};
function blob(g,pts){ // yumuşak kapalı eğri
  g.beginPath();const n=pts.length;for(let i=0;i<n;i++){const a=pts[i],b=pts[(i+1)%n],mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2;if(!i)g.moveTo(mx,my);else g.quadraticCurveTo(a[0],a[1],mx,my)}
  g.quadraticCurveTo(pts[0][0],pts[0][1],(pts[0][0]+pts[1][0])/2,(pts[0][1]+pts[1][1])/2);g.closePath()}
function star(g,x,y,r,k=.5,n=5,a=-Math.PI/2){g.beginPath();for(let i=0;i<n*2;i++){const q=i%2?r*k:r,t=a+i*Math.PI/n;g[i?'lineTo':'moveTo'](x+Math.cos(t)*q,y+Math.sin(t)*q)}g.closePath()}
function heart(g,x,y,s){g.beginPath();g.moveTo(x,y+s*.9);g.bezierCurveTo(x-s*1.5,y-s*.1,x-s*.85,y-s*1.15,x,y-s*.42);g.bezierCurveTo(x+s*.85,y-s*1.15,x+s*1.5,y-s*.1,x,y+s*.9);g.closePath()}
function cover(g,im,x,y,w,h,fx=.5,fy=.5,z=1){const iw=im.width,ih=im.height,s=Math.max(w/iw,h/ih)*z,sw=w/s,sh=h/s;g.drawImage(im,(iw-sw)*fx,(ih-sh)*fy,sw,sh,x,y,w,h)}
// ---------- yazı ----------
// lines: ['Günün her anında','bir *psikolog*'] ; kelimeler sırayla zıplar
function head(g,lines,x,y,size,t,o={}){
  const lh=o.lh??1.12,step=o.step??.07;g.save();font(g,size,o.w??600,o.f);g.textBaseline='alphabetic';let n=0;const out=o.out!=null?ic(seg(t,o.out,o.out+.3)):0;if(out>=1){g.restore();return}
  g.globalAlpha*=1-out;const sp=size*.25;
  lines.forEach((L,li)=>{const ws=L.split(' ').map(w=>{const h=/\*/.test(w);w=w.replace(/\*/g,'').replace(/_/g,' ');return{w,h,wd:g.measureText(w).width}});
    const pads=ws.reduce((a,w)=>a+(w.h?size*.34:0),0),tot=ws.reduce((a,w)=>a+w.wd,0)+sp*(ws.length-1)+pads;let cx=o.al==='l'?x:x-tot/2;const by=y+li*size*lh-out*40;
    ws.forEach(w=>{const st=(o.at||0)+(o.times?o.times[n]??n*step:n*step),p=seg(t,st,st+.42),q=ob(p,2);const ww=w.wd+(w.h?size*.34:0);
      if(p>0){g.save();g.translate(cx+ww/2,by-size*.33);g.translate(0,(1-oc(p))*size*.75);g.rotate((1-q)*.14*(n%2?-1:1));g.scale(.6+.4*q,.6+.4*q);g.globalAlpha*=cl(p*3);
        if(w.h){const hp=os(seg(t,st-.05,st+.28));g.save();g.rotate(-.018);g.fillStyle=o.hl||C.yel;rr(g,-ww/2,-size*.56,ww*hp,size*1.1,size*.2);g.fill();g.restore();g.fillStyle=o.hc||C.ink}
        else{g.fillStyle=o.c||C.ink;if(o.sh){g.shadowColor=o.sh;g.shadowBlur=18;g.shadowOffsetY=4}}
        g.textAlign='center';g.fillText(w.w,0,size*.33);g.restore()}
      cx+=ww+sp;n++})});g.restore()}
function pill(key,txt,o={}){const s=o.s||38,c=mk(4,4).getContext('2d');font(c,s,o.w??700,o.f||'b');const tw=c.measureText(txt).width+(o.ic?s*1.5:0),w=tw+s*1.5,h=s*1.75;
  return spr('pill'+key,w,h,g=>{rr(g,0,0,w,h,h/2);g.fillStyle=o.bg||C.paper;g.fill();if(o.bd){g.lineWidth=4;g.strokeStyle=o.bd;rr(g,4,4,w-8,h-8,h/2);g.stroke()}font(g,s,o.w??700,o.f||'b');g.fillStyle=o.c||C.ink;g.textBaseline='middle';if(o.ic){g.save();g.translate(s*.75+s*.55,h/2);o.ic(g,s*.55);g.restore()}g.fillText(txt,s*.75+(o.ic?s*1.5:0),h/2+s*.06)},{blur:16,sy:7})}
function wrapT(g,txt,maxW){const ws=txt.split(' '),L=[];let cur=[],w=0;const sp=g.measureText(' ').width;let ci=0;ws.forEach(x=>{const ww=g.measureText(x).width;if(w+ww>maxW&&cur.length){L.push(cur);cur=[];w=0}cur.push({t:x,x:w,w:ww,i:ci});ci+=x.length+1;w+=ww+sp});L.push(cur);return L}
// ---------- fotoğraf ----------
function photo(key,im,w,h,o={}){ // beyaz kenarlı baskı
  const b=o.b??18,bb=o.cap?(o.capH??92):b;
  return spr('ph'+key,w+b*2,h+b+bb,g=>{rr(g,0,0,w+b*2,h+b+bb,o.rad??10);g.fillStyle=o.bg||'#fffdf8';g.fill();g.save();rr(g,b,b,w,h,5);g.clip();cover(g,im,b,b,w,h,o.fx??.5,o.fy??.5,o.z??1);g.restore();
    if(o.cap){font(g,o.capS??50,700,'w');g.fillStyle=o.capC||C.ink;g.textAlign='center';g.textBaseline='middle';g.fillText(o.cap,b+w/2,h+b+bb/2+2)}
    if(o.tape){g.save();g.translate((w+b*2)/2,2);g.rotate(o.tapeR??-.05);g.globalAlpha=.86;g.fillStyle=o.tape;g.beginPath();g.moveTo(-80,-20);for(let i=0;i<=5;i++)g.lineTo(-80+(i%2?7:0),-20+i*8);g.lineTo(80,20);for(let i=5;i>=0;i--)g.lineTo(80-(i%2?7:0),-20+i*8);g.closePath();g.fill();g.restore()}
  },{grain:.35,blur:30,sy:14})}
// ---------- kâğıt parçalar ----------
function hill(key,col,amp,seed,h=900){return spr('hill'+key,1400,h,g=>{g.beginPath();g.moveTo(0,h);for(let x=0;x<=1400;x+=20)g.lineTo(x,amp+Math.sin(x*.0042+seed)*amp*.62+Math.sin(x*.0113+seed*2.3)*amp*.3);g.lineTo(1400,h);g.closePath();const l=g.createLinearGradient(0,0,0,h);l.addColorStop(0,col[0]);l.addColorStop(1,col[1]||col[0]);g.fillStyle=l;g.fill();g.globalAlpha=.28;g.strokeStyle='#fff';g.lineWidth=4;g.stroke()},{sy:-7,sx:0,blur:26,shc:'rgba(16,28,44,.32)'})}
function cloud(key,col='#fff'){return spr('cl'+key,340,150,g=>{g.fillStyle=col;[[80,100,50],[150,70,66],[235,82,56],[290,108,40]].forEach(a=>{circ(g,...a);g.fill()});rr(g,40,92,280,56,28);g.fill()},{blur:18,sy:9})}
function tree(key,c1,c2){return spr('tr'+key,200,320,g=>{g.fillStyle='#8C5B3A';rr(g,88,180,26,140,8);g.fill();g.fillStyle=c1;circ(g,100,110,96);g.fill();g.fillStyle=c2;circ(g,74,86,46);g.fill();circ(g,132,132,30);g.fill()})}
function pine(key,c1,c2){return spr('pn'+key,190,340,g=>{g.fillStyle='#8C5B3A';rr(g,84,280,22,60,6);g.fill();[[40,150],[110,226],[190,300]].forEach((a,i)=>{g.fillStyle=i%2?c2:c1;g.beginPath();g.moveTo(95,a[0]-40);g.lineTo(95+42+i*22,a[1]);g.lineTo(95-42-i*22,a[1]);g.closePath();g.fill()})})}
function moon(){return spr('moon',220,220,g=>{g.fillStyle='#FFE9B0';circ(g,110,110,100);g.fill();g.globalCompositeOperation='destination-out';circ(g,152,84,84);g.fill();g.globalCompositeOperation='source-over'},{shc:'rgba(255,226,150,.55)',blur:50,sy:0,sx:0})}
function sun(){return spr('sun',300,300,g=>{g.fillStyle='#FFC95C';circ(g,150,150,140);g.fill();g.fillStyle='#FFD982';circ(g,150,150,108);g.fill()},{shc:'rgba(255,200,90,.7)',blur:52,sy:0,sx:0})}
function rays(g,x,y,r,t,n=16,col='rgba(255,236,170,.42)'){g.save();g.translate(x,y);g.rotate(t*.12);g.fillStyle=col;for(let i=0;i<n;i++){g.rotate(TAU/n);g.beginPath();g.moveTo(0,0);g.lineTo(r,-r*.085);g.lineTo(r,r*.085);g.closePath();g.fill()}g.restore()}
function stars(g,t,n=70,ymax=H,seed=0){for(let i=0;i<n;i++){const x=rnd(i+seed)*W,y=rnd(i+seed+99)*ymax,r=1.6+rnd(i+seed+7)*3.4,a=.35+.6*Math.abs(Math.sin(t*(1+rnd(i)*1.7)+i));g.globalAlpha=a;g.fillStyle=i%7?'#FFF4D2':'#FFD27A';if(i%6==0){star(g,x,y,r*2.6,.36,4);g.fill()}else{circ(g,x,y,r);g.fill()}}g.globalAlpha=1}
// insan figürü (kâğıt bebek), ayak ortası (100,400)
function kid(key,o,K=1){return spr('kid'+key,200*K,410*K,g=>{g.scale(K,K);const sk=o.skin||'#F2C6A0',cc=o.c||C.coral,hr=o.hair||'#5A3A28';g.lineCap='round';
  g.strokeStyle=o.pant||'#35506E';g.lineWidth=30;g.beginPath();g.moveTo(80,280);g.lineTo(78,372);g.moveTo(120,280);g.lineTo(122,372);g.stroke();
  g.fillStyle='#fff';rr(g,58,372,38,24,12);g.fill();rr(g,104,372,38,24,12);g.fill();
  if(o.arms!=='tree'){g.strokeStyle=cc;g.lineWidth=26;g.beginPath();const up=o.arms==='up'?-46:o.arms==='hold'?18:46;g.moveTo(66,190);g.quadraticCurveTo(36,200+up*.4,12,200+up);g.moveTo(134,190);g.quadraticCurveTo(164,200+up*.4,188,200+up);g.stroke();g.fillStyle=sk;circ(g,12,200+up,15);g.fill();circ(g,188,200+up,15);g.fill()}
  g.fillStyle=cc;g.beginPath();g.moveTo(68,166);g.lineTo(132,166);g.quadraticCurveTo(148,230,o.dress?168:146,300);g.lineTo(o.dress?32:54,300);g.quadraticCurveTo(52,230,68,166);g.closePath();g.fill();
  if(o.dot){g.fillStyle='rgba(255,255,255,.6)';for(let i=0;i<9;i++){circ(g,78+(i%3)*22,196+(i/3|0)*30,5);g.fill()}}else{g.fillStyle='rgba(255,255,255,.45)';g.fillRect(56,232,88,12)}
  g.fillStyle=hr;if(o.style==='long'){rr(g,38,60,124,130,52);g.fill()}if(o.style==='pig'){circ(g,28,110,24);g.fill();circ(g,172,110,24);g.fill()}if(o.style==='bun'){circ(g,100,22,26);g.fill()}
  g.fillStyle=sk;g.fillRect(88,150,24,22);circ(g,100,104,58);g.fill();
  g.fillStyle=hr;g.beginPath();g.arc(100,98,62,Math.PI*1.02,Math.PI*1.98);g.quadraticCurveTo(120,66,96,68);g.quadraticCurveTo(66,70,40,104);g.closePath();g.fill();if(o.style==='curl')for(let i=0;i<7;i++){circ(g,48+i*17,56-Math.sin(i/6*Math.PI)*20,18);g.fill()}
  g.fillStyle='#2A2A35';circ(g,80,110,5.5);g.fill();circ(g,120,110,5.5);g.fill();g.fillStyle='rgba(232,115,95,.42)';circ(g,68,126,10);g.fill();circ(g,132,126,10);g.fill();
  g.strokeStyle='#2A2A35';g.lineWidth=4;g.beginPath();if(o.mood==='worry')g.arc(100,140,9,Math.PI*1.15,Math.PI*1.85);else g.arc(100,122,13,.15*Math.PI,.85*Math.PI);g.stroke();
 },{blur:16,sy:8})}
const KIDS=[{c:'#E8735F',hair:'#5A3A28',style:'pig',dress:1,dot:1},{c:'#4F8FD6',hair:'#2E2320',style:'short'},{c:'#FFD27A',hair:'#A5642F',style:'long',dress:1},{c:'#5BAE8C',hair:'#3A2A22',style:'curl',skin:'#D9A273'},{c:'#F3A6C0',hair:'#C98A3E',style:'bun',dress:1,dot:1},{c:'#8C6BC2',hair:'#4A2F22',style:'short',skin:'#EBB98F'},{c:'#E9B44C',hair:'#2B211E',style:'pig',dress:1},{c:'#2F6F62',hair:'#7A4A2A',style:'curl'},{c:'#EF8E5B',hair:'#33241D',style:'long',dress:1,skin:'#E3B088'},{c:'#4FA6B8',hair:'#8A5A34',style:'short'}];
// ev
function houseBody(){return spr('hb',620,430,g=>{g.fillStyle='#FFF1D8';rr(g,30,0,560,430,14);g.fill();g.fillStyle='#F3DDB8';g.fillRect(30,392,560,38);
  [[86,80],[404,80]].forEach(a=>{g.fillStyle='#fff';rr(g,a[0],a[1],130,130,14);g.fill();g.fillStyle='#FFD27A';rr(g,a[0]+12,a[1]+12,106,106,8);g.fill();g.fillStyle='rgba(255,255,255,.5)';g.beginPath();g.moveTo(a[0]+12,a[1]+80);g.lineTo(a[0]+80,a[1]+12);g.lineTo(a[0]+106,a[1]+12);g.lineTo(a[0]+12,a[1]+106);g.fill();g.fillStyle='#fff';g.fillRect(a[0]+59,a[1]+12,10,106);g.fillRect(a[0]+12,a[1]+59,106,10);
    g.fillStyle='#C7714B';rr(g,a[0]-10,a[1]+136,150,30,8);g.fill();for(let i=0;i<5;i++){g.fillStyle=[C.coral,C.pink,C.yel,C.coral,C.pink][i];circ(g,a[0]+8+i*29,a[1]+130,13);g.fill();g.fillStyle='#fff';circ(g,a[0]+8+i*29,a[1]+130,4.5);g.fill()}})})}
function houseRoof(){return spr('hr',760,330,g=>{g.fillStyle='#A5573B';rr(g,540,40,74,170,8);g.fill();g.fillStyle='#8C4630';rr(g,530,28,94,26,6);g.fill();g.fillStyle='#D9774F';g.beginPath();g.moveTo(380,0);g.lineTo(748,286);g.quadraticCurveTo(764,322,724,322);g.lineTo(36,322);g.quadraticCurveTo(-4,322,12,286);g.closePath();g.fill();g.strokeStyle='rgba(120,50,30,.25)';g.lineWidth=5;for(let r=0;r<4;r++)for(let i=0;i<14;i++){const y=110+r*56,hw=(y/322)*350,x=380-hw+((i+(r%2)*.5)*56);if(x<380+hw-30&&x>380-hw+4){g.beginPath();g.arc(x+20,y,24,0,Math.PI);g.stroke()}}
  g.fillStyle='#FFF6E6';circ(g,380,196,56);g.fill();g.fillStyle=C.coral;heart(g,380,196,30);g.fill()})}
function houseDoor(){return spr('hd',150,240,g=>{g.fillStyle=C.grn;g.beginPath();g.moveTo(0,240);g.lineTo(0,75);g.arc(75,75,75,Math.PI,0);g.lineTo(150,240);g.closePath();g.fill();g.fillStyle='#3F8676';rr(g,24,120,102,98,12);g.fill();g.fillStyle='#FFE4A3';g.beginPath();g.arc(75,78,44,Math.PI,0);g.closePath();g.fill();g.fillStyle='#FFD27A';circ(g,124,158,9);g.fill()},{blur:12,sy:5})}
function house(g,x,y,s,b=1,door=0){ // (x,y) zemin ortası
  const p1=ob(seg(b,0,.45),1.2),p2=ob(seg(b,.35,.8),1.5),p3=ob(seg(b,.6,1),1.6);g.save();g.translate(x,y);g.scale(s,s);
  put(g,houseBody(),0,0,{ay:1,sy:p1,sx:.9+.1*p1});
  if(p3>0){g.save();g.scale(1,p3);const gl=g.createLinearGradient(0,-250,0,0);gl.addColorStop(0,'#FFE9AE');gl.addColorStop(1,'#FFC861');g.fillStyle='#fff';g.beginPath();g.moveTo(-87,0);g.lineTo(-87,-168);g.arc(0,-168,87,Math.PI,0);g.lineTo(87,0);g.closePath();g.fill();g.fillStyle=gl;g.beginPath();g.moveTo(-75,0);g.lineTo(-75,-165);g.arc(0,-165,75,Math.PI,0);g.lineTo(75,0);g.closePath();g.fill();
    put(g,houseDoor(),-75,0,{ax:0,ay:1,sx:Math.max(.06,Math.cos(door*1.45)),k:-door*.12});g.restore()}
  put(g,houseRoof(),0,-404+(1-p2)*-600,{ay:1,a:cl(p2*3),r:(1-p2)*.2});g.restore()}
// uçurtma + kurdele kuyruk: yol fonksiyonundan geçmişe bakarak çizilir
function kiteS(){return spr('kite',190,240,g=>{const q=[['#E8735F',[95,0],[0,88],[95,88]],['#FFD27A',[95,0],[190,88],[95,88]],['#4FA6B8',[0,88],[95,240],[95,88]],['#F3A6C0',[190,88],[95,240],[95,88]]];q.forEach(a=>{g.fillStyle=a[0];g.beginPath();g.moveTo(...a[1]);g.lineTo(...a[2]);g.lineTo(...a[3]);g.closePath();g.fill()});g.strokeStyle='rgba(255,255,255,.85)';g.lineWidth=5;g.beginPath();g.moveTo(95,4);g.lineTo(95,234);g.moveTo(4,88);g.lineTo(186,88);g.stroke()},{blur:20,sy:12})}
function kite(g,path,t,s=1,col=C.coral,len=1.25){
  const N=46,P=[];for(let i=0;i<=N;i++){const u=t-i/N*len,p=path(u);const w=Math.pow(i/N,1.1)*34*s;P.push([p[0]+Math.sin(i*.42-t*9)*w*.5,p[1]+i*2.6*s+Math.cos(i*.42-t*9)*w])}
  const a=path(t),b=path(t-.05),vx=(a[0]-b[0])/.05,ang=cl(vx/2600,-.75,.75)+Math.sin(t*3)*.07;
  g.save();g.lineCap='round';g.lineJoin='round';g.shadowColor='rgba(20,28,48,.28)';g.shadowBlur=10;g.shadowOffsetY=7;
  for(let i=3;i<N;i++){g.strokeStyle=i%8<4?col:C.yel;g.lineWidth=(1-i/N)*15*s+4*s;g.beginPath();g.moveTo(...P[i]);g.lineTo(...P[i+1]);g.stroke()}
  g.restore();put(g,kiteS(),a[0],a[1],{s:s*.95,r:ang})}
// film kareleri
const VID={};const vf=(k,t)=>VID[k][Math.floor(Math.max(0,t)*30)%VID[k].length];
const bgS={};function bg(key,draw){return bgS[key]||(bgS[key]=(()=>{const c=mk(W,H),g=c.getContext('2d');draw(g);g.globalAlpha=.75;g.fillStyle=g.createPattern(NOISE,'repeat');g.fillRect(0,0,W,H);return c})())}
const grad=(g,a,b,m)=>{const l=g.createLinearGradient(0,0,0,H);l.addColorStop(0,a);if(m)l.addColorStop(.5,m);l.addColorStop(1,b);g.fillStyle=l;g.fillRect(0,0,W,H)};
function vig(g,a=.3){const c=SP._v||(SP._v=(()=>{const c=mk(W,H),q=c.getContext('2d'),r=q.createRadialGradient(W/2,H*.48,H*.36,W/2,H*.5,H*.7);r.addColorStop(0,'rgba(10,16,34,0)');r.addColorStop(1,'rgba(10,16,34,1)');q.fillStyle=r;q.fillRect(0,0,W,H);return c})());g.globalAlpha=a;g.drawImage(c,0,0);g.globalAlpha=1}
