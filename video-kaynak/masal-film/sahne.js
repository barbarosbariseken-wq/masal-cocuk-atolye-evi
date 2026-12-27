// ---------- sahneler: S[k](g,t,L) ; L('kelime') = o sözün sahne içindeki anı ----------
const S={};
// 1 · Masal kitabı açılıyor
function bookCover(){return spr('bc',500,660,g=>{g.fillStyle='#A8402F';rr(g,0,0,500,660,20);g.fill();g.fillStyle='#C9533C';rr(g,26,0,474,660,18);g.fill();g.strokeStyle='#FFD27A';g.lineWidth=7;rr(g,56,34,410,592,16);g.stroke();g.lineWidth=3;rr(g,72,50,378,560,10);g.stroke();
  [[76,54],[446,54],[76,606],[446,606]].forEach(a=>{g.fillStyle='#FFD27A';star(g,a[0],a[1],20,.45);g.fill()});
  g.fillStyle='#FFD27A';g.beginPath();g.moveTo(261,170);g.lineTo(361,262);g.lineTo(337,262);g.lineTo(337,364);g.lineTo(185,364);g.lineTo(185,262);g.lineTo(161,262);g.closePath();g.fill();g.fillStyle='#C9533C';heart(g,261,296,34);g.fill();
  g.fillStyle='#FFE9B8';font(g,104,600);g.textAlign='center';g.fillText('Masal',261,490);font(g,33,600,'w');g.fillText('bir varmış, bir yokmuş',261,548)},{blur:34,sy:20})}
function pageL(){return spr('pgL',480,630,g=>{const l=g.createLinearGradient(0,0,480,0);l.addColorStop(0,'#FFF8EA');l.addColorStop(.85,'#FBEFD8');l.addColorStop(1,'#E2CFA9');g.fillStyle=l;rr(g,0,0,480,630,10);g.fill();g.fillStyle='rgba(120,95,60,.20)';for(let i=0;i<11;i++){rr(g,56,372+i*21,i%4==3?210:360,7,4);g.fill()}},{blur:26,sy:16})}
function pageR(){return spr('pgR',480,630,g=>{const l=g.createLinearGradient(480,0,0,0);l.addColorStop(0,'#FFF8EA');l.addColorStop(.85,'#FBEFD8');l.addColorStop(1,'#E2CFA9');g.fillStyle=l;rr(g,0,0,480,630,10);g.fill();g.fillStyle='rgba(120,95,60,.20)';for(let i=0;i<11;i++){rr(g,60,372+i*21,i%4==3?230:360,7,4);g.fill()}},{blur:26,sy:16})}
function flipS(g,s,x0,y,w,h,th,shade){ // x0 menteşe; th 0=sağda düz, PI=solda düz
  const N=48,c=Math.cos(th),sn=Math.sin(th),sc=s.w/w;for(let k=0;k<N;k++){const i=c>=0?k:k;const u0=i/N,u1=(i+1)/N,x=x0+u0*w*c,x2=x0+u1*w*c,z=1+u0*sn*.20,hh=h*z;const dx=Math.min(x,x2),dw=Math.abs(x2-x)+1;
    g.drawImage(s,s.pad+u0*s.w,s.pad,s.w/N+.5,s.h,dx,y+(h-hh)*.55,dw,hh)}
  if(shade){g.save();g.globalAlpha=shade*sn;g.fillStyle='#1a1008';g.beginPath();const xe=x0+w*c,z=1+sn*.2,hh=h*z,y1=y+(h-hh)*.55;g.moveTo(x0,y);g.lineTo(xe,y1);g.lineTo(xe,y1+hh);g.lineTo(x0,y+h);g.fill();g.restore()}}
const ADULT={anne:{c:'#E8735F',hair:'#5A3A28',style:'long',dress:1,mood:'worry'},baba:{c:'#4F8FD6',hair:'#2E2320',style:'short',mood:'worry'},anne2:{c:'#8C6BC2',hair:'#33241D',style:'bun',dress:1,mood:'worry',skin:'#E3B088'}};
S.kitap=(g,t,L)=>{
  g.drawImage(bg('gece',q=>{grad(q,'#0E1B36','#2B4A78','#1B3157')}),0,0);stars(g,t,110,1300);
  const op=L('Her sabah')-.55,q=L('Hepsinin'),z=1+.05*seg(t,0,op)+.07*io(seg(t,q-.2,q+.8));
  put(g,moon(),900,190+Math.sin(t*.7)*8,{s:.95,r:-.2});
  put(g,cloud('g1','#2F4F80'),180-t*9,560,{s:1.2});put(g,cloud('g2','#3A5C8F'),960-t*14,760,{s:1});
  g.save();g.translate(540,1250);g.scale(z,z);g.translate(-540,-1250);
  const o=io(seg(t,op,op+1.15)),bx=lerp(290,540,o),by=960,inn=ob(seg(t,-.25,.65),1.4);
  // masa
  const tb=spr('masa',1500,700,g=>{g.fillStyle='#6E4630';rr(g,0,0,1500,700,10);g.fill();g.strokeStyle='rgba(40,20,10,.25)';g.lineWidth=4;for(let i=1;i<6;i++){g.beginPath();g.moveTo(0,i*110);g.bezierCurveTo(500,i*110+26,900,i*110-26,1500,i*110);g.stroke()}},{sy:-6});
  put(g,tb,540,1500,{ay:0});
  // ışık
  if(o>0){g.save();g.globalCompositeOperation='screen';const l=g.createRadialGradient(540,1240,40,540,1130,820);l.addColorStop(0,`rgba(255,222,140,${.75*o})`);l.addColorStop(1,'rgba(255,200,100,0)');g.fillStyle=l;g.fillRect(-200,100,1500,1700);g.restore();g.save();g.globalAlpha=o;rays(g,540,1260,1150,t,14,'rgba(255,228,150,.13)');g.restore()}
  g.save();g.translate(0,(1-inn)*900);g.translate(540,by+330);g.rotate((1-inn)*.25+(o<1?Math.sin(t*2)*.006:0));g.translate(-540,-by-330);
  if(o<=0){put(g,bookCover(),540,by,{ay:0})}
  else{put(g,bookCover(),bx,by-15,{ax:.0,ay:0,sx:1});const th=o*Math.PI;
    put(g,pageR(),bx,by,{ax:0,ay:0});
    if(th<Math.PI/2)flipS(g,bookCover(),bx,by-15,500,660,th,.45);
    else{const s=pageL();g.save();g.translate(bx,0);g.scale(-1,1);const back=spr('bcb',500,660,g=>{g.fillStyle='#A8402F';rr(g,0,0,500,660,20);g.fill()},{sh:0});flipS(g,back,0,by-15,500,660,Math.PI-th,.3);g.restore();
      // sol sayfa
      const c=Math.cos(Math.PI-th);if(c>.02)put(g,s,bx,by,{ax:1,ay:0,sx:c})}
    // açılır kart: tepe, evler, aileler
    const p=(d,k=1.6)=>ob(seg(t,op+.75+d,op+1.35+d),k),base=by+330;
    if(t>op+.7){
      put(g,spr('pb1',900,330,g=>{g.fillStyle='#4E8E7C';blob(g,[[0,340],[60,150],[240,60],[430,150],[620,40],[830,130],[900,340]]);g.fill();g.fillStyle='#4E8E7C';g.fillRect(20,240,860,90)}),540,base-20,{ay:1,sy:p(0)});
      [['a',170,'#F3A6C0'],['b',400,'#FFD27A'],['c',690,'#BFE0F2'],['d',910,'#F6C39A']].forEach((a,i)=>put(g,spr('evc'+a[0],170,230,g=>{g.fillStyle='#FFFBF2';g.fillRect(16,90,138,140);g.fillStyle=a[2];g.beginPath();g.moveTo(85,0);g.lineTo(170,98);g.lineTo(0,98);g.closePath();g.fill();g.fillStyle='#FFD27A';g.fillRect(40,122,34,38);g.fillRect(96,122,34,38);g.fillStyle='#8C5B3A';rr(g,70,176,34,54,8);g.fill()},{blur:14}),a[1],base-70-(i%2)*46,{ay:1,sy:p(.12+i*.07)}));
      put(g,spr('pb2',930,200,g=>{g.fillStyle='#7FB89F';blob(g,[[0,210],[90,70],[300,40],[520,90],[760,30],[930,90],[930,210]]);g.fill();g.fillRect(14,130,902,70)}),540,base+26,{ay:1,sy:p(.25)});
      const an=L('anneler')-.35;[[250,ADULT.anne,KIDS[1],'x1'],[545,ADULT.baba,KIDS[0],'x2'],[840,ADULT.anne2,KIDS[3],'x3']].forEach((f,i)=>{const e=ob(seg(t,an+i*.16,an+.5+i*.16),2),b=Math.sin(t*2.2+i*1.7)*.018;put(g,kid('A'+f[3],f[1]),f[0]-44,base+46,{ay:1,s:.94,sy:e,r:b});put(g,kid('K'+f[3],{...f[2],mood:'worry'}),f[0]+72,base+52,{ay:1,s:.6,sy:e,r:-b})});
      // düşünce balonları
      const th2=L('soru')-.5;[[215,'t1'],[545,'t2'],[870,'t3']].forEach((a,i)=>{const e=ob(seg(t,th2+i*.14,th2+.45+i*.14),2.2);put(g,spr('dus',150,150,g=>{g.fillStyle='#FFFBF2';circ(g,75,64,58);g.fill();circ(g,48,132,11);g.fill();circ(g,34,148,6);g.fill();g.fillStyle=C.coral;font(g,92,700);g.textAlign='center';g.fillText('?',75,98)}),a[0],base-400+Math.sin(t*3+i)*7,{ay:1,s:e*(i==1?1.12:.92)})});
    }}
  g.restore();
  // kitaptan yükselen yıldız tozu
  if(t>op+.4)for(let i=0;i<46;i++){const s0=op+.4+rnd(i)*5,a=t-s0;if(a<0||a>3.2)continue;const x=540+(rnd(i+50)-.5)*820*(.4+a*.35)+Math.sin(a*3+i)*24,y=1260-a*(170+rnd(i+9)*190);g.save();g.globalAlpha=cl(a*4)*cl((3.2-a)/1.2);g.translate(x,y);g.rotate(a*2+i);g.fillStyle=[C.yel,C.coral,'#fff',C.pink,C.mint][i%5];star(g,0,0,10+rnd(i+3)*12,.42);g.fill();g.restore()}
  g.restore();
  head(g,['Bir varmış,','bir yokmuş…'],540,470,112,t,{f:'w',w:700,c:'#FFF4DA',at:L('Bir varmış')-.1,times:[0,.35,.95,1.3],out:q-.5,sh:'rgba(0,0,0,.4)'});
  head(g,['“Orada ona gerçekten','*iyi_bakılır_mı?*”'].map(x=>x.replace('*”','*')),540,500,88,t,{c:'#FFF4DA',at:L('“Orada')-.15,step:.24,sh:'rgba(0,0,0,.4)',lh:1.35});
  head(g,['Her anne babanın','aklındaki soru'],540,320,46,t,{f:'b',w:700,c:'#CFE0F5',at:q,step:.1});
  vig(g,.35)};

// 2 · Ev
function dawn(g,t){g.drawImage(bg('safak',q=>grad(q,'#8FCBEA','#FFF0CF','#FCE3BF')),0,0)}
function yard(g,t,b=1,o={}){ // bahçe + ev
  const p=(d,k=1.3)=>ob(seg(b,d,d+.35),k),sh=(o.sh||0);
  put(g,hill('y1',['#A9D3BE','#8CC2A8'],150,1),540,1120+(1-p(0))*700,{ay:0});
  put(g,hill('y2',['#7DB99C','#5FA386'],120,3.4),540,1270+(1-p(.08))*700,{ay:0});
  [[95,1330,.8,'a'],[985,1310,.9,'b'],[215,1290,.62,'c'],[880,1270,.6,'d']].forEach((a,i)=>put(g,i%2?pine('p'+a[3],'#2F6F62','#3F8676'):tree('t'+a[3],'#4E9A7E','#6BB595'),a[0],a[1]+60,{ay:1,s:a[2],sy:p(.2+i*.05,2),r:Math.sin(t*1.3+i)*.015}));
  put(g,hill('y3',['#5B9E80','#3F7F68'],70,.4),540,1440+(1-p(.15))*600,{ay:0});
  g.save();g.globalAlpha*=p(.3)>0?1:0;g.fillStyle='#F6E3B8';g.beginPath();g.moveTo(500,1555);g.lineTo(580,1555);g.bezierCurveTo(600,1700,760,1760,820,1940);g.lineTo(330,1940);g.bezierCurveTo(420,1780,480,1700,500,1555);g.fill();g.restore();
  house(g,540,1562,1.02,seg(b,.22,.85),o.door||0);
  for(let i=0;i<7;i++){const x=i<4?40+i*76:770+(i-4)*92+30;put(g,spr('cit',60,150,g=>{g.fillStyle='#fff';g.beginPath();g.moveTo(8,28);g.lineTo(30,0);g.lineTo(52,28);g.lineTo(52,150);g.lineTo(8,150);g.closePath();g.fill()},{blur:10,sy:4}),x,1650,{ay:1,sy:p(.45+i*.02,2)})}
  g.save();g.globalAlpha*=seg(b,.55,.65);g.fillStyle='#fff';g.fillRect(10,1560,288,14);g.fillRect(770,1560,310,14);g.restore();
  for(let i=0;i<16;i++){const x=rnd(i+20)*1080,y=1700+rnd(i+40)*200;if(x>330&&x<800)continue;const e=ob(seg(b,.55+rnd(i)*.2,.8+rnd(i)*.2),2.4);g.save();g.translate(x,y);g.rotate(Math.sin(t*2+i)*.1);g.scale(e,e);g.strokeStyle='#2F6F62';g.lineWidth=6;g.beginPath();g.moveTo(0,50);g.lineTo(0,0);g.stroke();g.fillStyle=[C.coral,C.pink,'#fff',C.yel][i%4];for(let k=0;k<5;k++){circ(g,Math.cos(k*TAU/5)*13,Math.sin(k*TAU/5)*13,10);g.fill()}g.fillStyle=i%4==3?C.coral:C.yel;circ(g,0,0,8);g.fill();g.restore()}}
function logoCard(){return spr('logoK',620,600,g=>{g.fillStyle='#fff';rr(g,0,0,620,600,44);g.fill();g.drawImage(IMG.logo,28,22,564,539)},{grain:0,blur:36,sy:18})}
S.ev=(g,t,L)=>{
  const z=1+.03*seg(t,0,8),ex=L.dur-.15,dz=ic(seg(t,ex-.75,ex+.65));
  g.save();g.translate(540,1440);g.scale(z+dz*2.6,z+dz*2.6);g.translate(-540,-1440);
  dawn(g,t);const sr=oc(seg(t,.1,1.6));rays(g,870,560-sr*230+230,1500,t,18,'rgba(255,240,190,.38)');put(g,sun(),870,790-sr*230,{s:.8+.02*Math.sin(t*2)});
  put(g,cloud('c1'),140+t*12,640,{s:.9});put(g,cloud('c2'),620+t*17,930,{s:.7,a:.95});put(g,cloud('c3'),30+t*22,980,{s:.6});
  yard(g,t,seg(t,.15,1.9),{door:io(seg(t,ex-1.1,ex-.2))});
  kite(g,u=>[lerp(-250,1350,seg(u,L('Burası')-1.2,L('Burası')+3.2)),820-Math.sin(u*1.4)*140-u*20],t,.62);
  g.restore();
  const l0=L('Burası')-.2,fall=seg(t,l0,l0+.6),y=lerp(-700,105,ob(fall,1.2)),sg=sw(t-l0-.35,.9,1.5)*.09,up=ic(seg(t,ex-.8,ex-.2));
  head(g,['Bizim masalımız','*bu_soruyla* başladı'],540,330,92,t,{at:L('Bizim')-.05,step:.22,out:l0-.25});
  if(fall>0){g.save();g.translate(540,-120-up*1000);g.rotate(sg);g.translate(-540,120);g.strokeStyle='#A8794B';g.lineWidth=7;g.beginPath();g.moveTo(380,-200);g.lineTo(380,y+20);g.moveTo(700,-200);g.lineTo(700,y+20);g.stroke();put(g,logoCard(),540,y,{ay:0});g.restore()}
  const pin=(g,s)=>{g.fillStyle=C.coral;g.beginPath();g.arc(0,-s*.2,s*.62,Math.PI*.85,Math.PI*.15);g.lineTo(0,s*.95);g.closePath();g.fill();g.fillStyle='#fff';circ(g,0,-s*.2,s*.24);g.fill()};
  const b=(w,d=0)=>ob(seg(t,L(w)-.1+d,L(w)+.35+d),2);
  g.save();g.translate(0,-up*1000);
  put(g,pill('evka','Bornova · Evka 3',{s:52,ic:pin,f:'h',w:600}),540,775,{s:b('Bornova')});
  put(g,pill('bahce','Bahçeli',{s:46,bg:C.grn,c:'#fff',f:'h',w:600}),182,935,{s:b('bahçeli'),r:-.05});
  put(g,pill('mustakil','Müstakil ev',{s:46,bg:C.coral,c:'#fff',f:'h',w:600}),884,935,{s:b('sıcacık'),r:.045});g.restore();
  if(dz>0){g.save();g.globalAlpha=dz*.85;g.fillStyle='#FFE3A0';g.fillRect(0,0,W,H);g.restore()}};

// 3 · Psikologlar
S.psikolog=(g,t,L)=>{
  g.drawImage(bg('ps',q=>{grad(q,'#2F6F62','#21544B');q.fillStyle='rgba(255,255,255,.05)';for(let y=0;y<20;y++)for(let x=0;x<12;x++){heart(q,x*96+(y%2)*48,y*100+30,15);q.fill()}}),0,0);
  const sw0=L('Biri')-.1,sw1=L('diğeri')-.35,cam=L('Bahçemiz')-.25,m=io(seg(t,sw1,sw1+1)),out=io(seg(t,cam-.1,cam+.6));
  head(g,['Günün her anında','bir *psikolog*'],540,300,104,t,{c:'#FFF6E6',at:L("Masal'da")+.35,step:.28});
  // iki kemerli oda
  const room=(k,x,c1,c2,lab,d,ext)=>{const e=ob(seg(t,d,d+.6),1.3);g.save();g.translate(x,1330);g.scale(1,e);put(g,spr('oda'+k,460,800,g=>{g.fillStyle='#FFF6E6';g.beginPath();g.moveTo(0,800);g.lineTo(0,230);g.arc(230,230,230,Math.PI,0);g.lineTo(460,800);g.closePath();g.fill();g.save();g.beginPath();g.moveTo(22,778);g.lineTo(22,230);g.arc(230,230,208,Math.PI,0);g.lineTo(438,778);g.closePath();g.clip();g.fillStyle=c1;g.fillRect(0,0,460,800);g.fillStyle=c2;g.fillRect(0,600,460,200);ext(g);g.restore()}),0,0,{ay:1});g.restore();
    return e};
  room('L',282,'#CFE6DE','#A9CFC1','',.15,g=>{g.fillStyle='#fff';rr(g,60,150,110,130,8);g.fill();g.fillStyle='#F3A6C0';heart(g,115,215,30);g.fill();g.fillStyle='#8C5B3A';g.fillRect(320,330,110,10);[['#E8735F',330],['#FFD27A',352],['#4F8FD6',374],['#2F6F62',396]].forEach(a=>{g.fillStyle=a[0];g.fillRect(a[1],268,18,62)})});
  room('R',798,'#FFE3A6','#F2C878','',.28,g=>{[['#E8735F',70],['#4FA6B8',150],['#F3A6C0',230],['#5BAE8C',310]].forEach((a,i)=>{g.fillStyle=a[0];g.beginPath();g.moveTo(a[1],70+i%2*14);g.lineTo(a[1]+72,70+i%2*14);g.lineTo(a[1]+36,140+i%2*14);g.fill()});g.fillStyle='#fff';circ(g,370,250,46);g.fill();g.fillStyle='#4F8FD6';circ(g,370,250,34);g.fill()});
  // portreler yer değiştirir
  const who=(im,nm,d,from,to,key,sc,zf)=>{const e=ob(seg(t,d,d+.55),1.6);if(e<=0)return;const x=lerp(from,to,m),arc=Math.sin(m*Math.PI)*zf,s=sc*(1+arc*.16);g.save();g.beginPath();g.rect(0,0,W,1306);if(arc==0){}g.clip();g.translate(x,1306-arc*60);g.scale(s*e,s*e);g.shadowColor='rgba(16,40,34,.4)';g.shadowBlur=20;g.shadowOffsetY=8;g.drawImage(im,-im.width/2,-im.height);g.restore();
    return[x,arc]};
  const a=(f)=>f();
  const G=()=>who(IMG.gulsah,'',.45,282,798,'g',.60,1),D=()=>who(IMG.dilge,'',.6,798,282,'d',.60,-.6);
  D();G();
  const tag=(k,nm,from,to,d)=>{put(g,spr('tag'+k,400,86,g=>{rr(g,0,0,400,86,43);g.fillStyle='#FFFBF2';g.fill();font(g,33,800,'b');g.fillStyle=C.ink;g.textAlign='center';g.textBaseline='middle';g.fillText(nm,200,46)}),lerp(from,to,m),1330,{s:ob(seg(t,d,d+.4),1.8)})};
  tag('d','Psk. Dilge Karakaşoğlu',798,282,1);tag('g','Psk. Gülşah Göçen',282,798,.85);
  put(g,pill('seans','Birebir seansta',{s:42,bg:C.yel,f:'h',w:600}),282,1430,{s:ob(seg(t,sw0+.2,sw0+.6),2)*(1-.0*m)});
  put(g,pill('cocuk','Hep çocukların yanında',{s:39,bg:C.coral,c:'#fff',f:'h',w:600}),798,1430,{s:ob(seg(t,L('hep çocuk')-.1,L('hep çocuk')+.35),2)});
  // gerçek fotoğraflar
  const y=L('hep çocuk')+.25;[['masa',235,-.07,.4,.45],['agaclar',545,.03,.35,.3],['kalp',850,.08,.5,.3]].forEach((f,i)=>{const e=oc(seg(t,y+i*.18,y+.5+i*.18))*(1-io(seg(t,cam+i*.06,cam+.5+i*.06)));if(e>0)put(g,photo('ps'+f[0],IMG[f[0]],300,300,{fx:f[3],fy:f[4],b:14,tape:[C.yel,C.pink,C.mint][i]}),f[1],1690+(1-e)*500,{r:f[2]+(1-e)*.4})});
  // kamera
  if(out>0){const p=out,cx=1010,cy=560;g.save();g.globalAlpha=.55*p;g.globalCompositeOperation='screen';const sweep=Math.sin((t-cam)*1.5)*.32+.42;g.translate(cx-120,cy+20);g.rotate(Math.PI/2+sweep);const l=g.createLinearGradient(0,0,1500,0);l.addColorStop(0,'rgba(255,240,180,.95)');l.addColorStop(1,'rgba(255,240,180,0)');g.fillStyle=l;g.beginPath();g.moveTo(0,-20);g.lineTo(1500,-430);g.lineTo(1500,430);g.lineTo(0,20);g.fill();g.restore();
    put(g,spr('kam',250,150,g=>{g.fillStyle='#5D6B78';g.fillRect(190,20,60,22);g.fillStyle='#F4F6F8';rr(g,20,20,190,90,30);g.fill();g.fillStyle='#24303C';circ(g,52,65,36);g.fill();g.fillStyle='#4F8FD6';circ(g,52,65,18);g.fill();g.fillStyle='#fff';circ(g,45,57,6);g.fill();g.fillStyle=C.coral;circ(g,176,48,8);g.fill()}),lerp(1500,990,ob(p,1.3)),cy,{r:-(Math.sin((t-cam)*1.5)*.18+.32)*1,s:1.05});
    const b=ob(seg(t,cam+.35,cam+.8),1.6);put(g,spr('kamk',820,190,g=>{g.fillStyle=C.navy;rr(g,0,0,820,190,40);g.fill();g.fillStyle=C.yel;font(g,104,600);g.textBaseline='middle';g.fillText('7/24',40,100);g.fillStyle='#fff';font(g,46,600);g.fillText('Bahçe ve oyun alanları',300,70);g.fillStyle='#CFE0F5';font(g,40,700,'b');g.fillText('kamerayla izleniyor',300,126)},{blur:34}),540,1630,{s:b*1.12,r:-.015})}
  vig(g,.25)};

// 4 · Yemek
function plate(k){return spr('tabak',700,700,g=>{g.fillStyle='#fff';circ(g,350,350,345);g.fill();g.strokeStyle='#CFE0EE';g.lineWidth=10;circ(g,350,350,318);g.stroke();g.fillStyle='#F3F6F9';circ(g,350,350,246);g.fill()},{blur:40,sy:20,grain:.3})}
const FD={yum:g=>{g.fillStyle='#fff';blob(g,[[20,90],[60,14],[150,6],[232,50],[226,150],[160,206],[70,190]]);g.fill();g.fillStyle='#FFB930';circ(g,124,104,50);g.fill();g.fillStyle='rgba(255,255,255,.6)';circ(g,106,86,13);g.fill()},
 dom:g=>{g.fillStyle='#D8412F';circ(g,75,75,74);g.fill();g.fillStyle='#F07A5F';circ(g,75,75,60);g.fill();g.fillStyle='#D8412F';for(let i=0;i<5;i++){g.save();g.translate(75,75);g.rotate(i*TAU/5);rr(g,-4,4,8,52,4);g.fill();g.fillStyle='#FFE0A0';circ(g,18,30,5);g.fill();circ(g,10,42,5);g.fill();g.fillStyle='#D8412F';g.restore()}},
 sal:g=>{g.fillStyle='#3E8E4E';circ(g,65,65,64);g.fill();g.fillStyle='#CDEBB4';circ(g,65,65,54);g.fill();g.fillStyle='#A9D68C';for(let i=0;i<8;i++){const a=i*TAU/8;g.beginPath();g.ellipse(65+Math.cos(a)*28,65+Math.sin(a)*28,9,5,a,0,TAU);g.fill()}},
 pey:g=>{g.fillStyle='#FFF7DC';g.beginPath();g.moveTo(0,130);g.lineTo(170,60);g.lineTo(190,150);g.lineTo(20,190);g.closePath();g.fill();g.fillStyle='#F3E2AE';g.beginPath();g.moveTo(0,130);g.lineTo(20,190);g.lineTo(190,150);g.lineTo(186,130);g.lineTo(20,168);g.closePath();g.fill();g.fillStyle='#EAD694';circ(g,80,124,9);g.fill();circ(g,130,106,7);g.fill()},
 zey:g=>{[[40,40],[96,30],[70,82]].forEach(a=>{g.fillStyle='#2E2A3A';g.beginPath();g.ellipse(a[0],a[1],30,25,.4,0,TAU);g.fill();g.fillStyle='rgba(255,255,255,.35)';circ(g,a[0]-9,a[1]-8,6);g.fill()})},
 ekm:g=>{g.fillStyle='#B9763A';rr(g,0,0,210,170,54);g.fill();g.fillStyle='#F4D7A2';rr(g,12,12,186,146,44);g.fill();g.fillStyle='#E3B876';for(let i=0;i<9;i++){circ(g,40+rnd(i)*130,36+rnd(i+9)*98,5+rnd(i+4)*5);g.fill()}},
 sut:g=>{g.fillStyle='#DDEBF5';circ(g,105,105,104);g.fill();g.fillStyle='#fff';circ(g,105,105,84);g.fill();g.fillStyle='#F2F6FA';circ(g,105,105,60);g.fill()},
 cor:g=>{g.fillStyle='#4FA6B8';circ(g,150,150,149);g.fill();g.fillStyle='#EE9A3A';circ(g,150,150,122);g.fill();g.strokeStyle='#FFE4B4';g.lineWidth=11;g.lineCap='round';g.beginPath();for(let i=0;i<70;i++){const a=i*.17,r=10+i*1.05;g.lineTo(150+Math.cos(a)*r,150+Math.sin(a)*r)}g.stroke();g.fillStyle='#3E8E4E';[[110,90],[200,110],[180,210],[90,190]].forEach(a=>{g.beginPath();g.ellipse(a[0],a[1],16,8,a[0],0,TAU);g.fill()})},
 pil:g=>{g.fillStyle='#FFFDF3';blob(g,[[10,110],[50,20],[170,4],[262,60],[256,170],[160,216],[50,196]]);g.fill();g.fillStyle='#EFE3BD';for(let i=0;i<60;i++){g.save();g.translate(38+rnd(i)*190,30+rnd(i+70)*156);g.rotate(rnd(i+5)*3);rr(g,-9,-3,18,6,3);g.fill();g.restore()}g.fillStyle='#C98B3A';for(let i=0;i<9;i++){g.save();g.translate(50+rnd(i+200)*160,46+rnd(i+270)*120);g.rotate(rnd(i)*3);rr(g,-13,-3,26,6,3);g.fill();g.restore()}},
 kof:g=>{[[56,56],[150,40],[112,124]].forEach(a=>{g.fillStyle='#7A4327';g.beginPath();g.ellipse(a[0],a[1],54,38,.2,0,TAU);g.fill();g.fillStyle='rgba(255,220,170,.28)';g.beginPath();g.ellipse(a[0]-8,a[1]-10,32,14,.2,0,TAU);g.fill()})},
 slt:g=>{for(let i=0;i<9;i++){g.fillStyle=['#5BAE5C','#7CC46B','#3E8E4E'][i%3];g.save();g.translate(110+Math.cos(i*.9)*58,90+Math.sin(i*.9)*42);g.rotate(i);g.beginPath();g.ellipse(0,0,50,28,0,0,TAU);g.fill();g.restore()}g.fillStyle='#D8412F';[[70,70],[150,90],[106,130],[120,52]].forEach(a=>{circ(g,a[0],a[1],20);g.fill();});g.fillStyle='#EF8E3B';for(let i=0;i<8;i++){g.save();g.translate(60+rnd(i+31)*110,50+rnd(i+32)*90);g.rotate(rnd(i)*3);rr(g,-20,-3.5,40,7,3);g.fill();g.restore()}}};
const fd=(k,w,h)=>spr('fd'+k,w,h,FD[k],{blur:14,sy:7,grain:.5});
S.yemek=(g,t,L)=>{
  const k=L('Kahvaltı')-.62,o=L('öğle yemeği')-.08,st=L('dahil')-.12,shk=t>st?Math.exp(-(t-st)*9)*16:0;
  g.save();g.translate(Math.sin(t*90)*shk,Math.cos(t*77)*shk);
  g.drawImage(bg('ortu',q=>{q.fillStyle='#FFF3DC';q.fillRect(0,0,W,H);q.fillStyle='rgba(255,200,96,.42)';for(let i=0;i<9;i++)q.fillRect(i*135+20,0,68,H);for(let i=0;i<16;i++)q.fillRect(0,i*135+20,W,68)}),-20,-20,W+40,H+40);
  // saat
  const cx=540,cy=300,e=ob(seg(t,.1,.6),1.6),ck=io(seg(t,.25,L('Kahvaltı')-1.0)),up=io(seg(t,k-.1,k+.5));
  g.save();g.translate(lerp(540,905,up),lerp(610,190,up));g.scale(e*lerp(1.35,.56,up),e*lerp(1.35,.56,up));put(g,spr('saat',420,420,g=>{g.fillStyle=C.grn;circ(g,210,210,206);g.fill();g.fillStyle='#FFFDF6';circ(g,210,210,176);g.fill();g.fillStyle=C.ink;font(g,44,600);g.textAlign='center';g.textBaseline='middle';for(let i=1;i<=12;i++){const a=i*TAU/12-Math.PI/2;g.fillText(i,210+Math.cos(a)*142,212+Math.sin(a)*142)}}),0,0);
  const mins=lerp(6.4*60,8*60,ck)+up*lerp(0,0,1);g.lineCap='round';g.strokeStyle=C.ink;g.lineWidth=15;const ha=mins/720*TAU-Math.PI/2,ma=mins/60*TAU-Math.PI/2;g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(ha)*82,Math.sin(ha)*82);g.stroke();g.strokeStyle=C.coral;g.lineWidth=10;g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(ma)*126,Math.sin(ma)*126);g.stroke();g.fillStyle=C.ink;circ(g,0,0,15);g.fill();g.restore();
  head(g,['Kapımız *08:00’de*','açılıyor'],540,1150,100,t,{at:L('Kapımız')-.05,step:.16,out:k-.1,hl:C.coral,hc:'#fff'});
  // tabaklar
  const PL=(t0,items,t1)=>{const a=t-t0;if(a<-.05)return;const inn=ob(seg(a,0,.55),1.1),ou=t1?ic(seg(t,t1-.12,t1+.4)):0;if(ou>=1)return;g.save();g.translate(540+(1-inn)*-1200+ou*1300,1130);g.rotate((1-inn)*-1.4+ou*1.6+Math.sin(t*1.2)*.012);put(g,plate(),0,0,{s:1.16});items.forEach((f,i)=>{const e=seg(a,.2+i*.05,.42+i*.05);if(e<=0)return;const q=ob(e,1.6);put(g,fd(f[0],f[1],f[2]),f[3],f[4]-(1-oc(e))*420,{s:(f[6]||1)*(1.5-.5*q),r:f[5],a:cl(e*4)})});g.restore()};
  PL(k,[['ekm',210,170,-150,-140,-.3,1.05],['yum',240,210,95,-120,.1,1.08],['pey',190,190,-160,70,.1],['dom',150,150,60,95,0,.92],['dom',150,150,142,62,.8,.86],['sal',130,130,-20,186,0,.9],['sal',130,130,70,218,.5,.8],['zey',130,110,196,170,.2]],o);
  PL(o,[['cor',300,300,-110,-120,0,1.02],['pil',270,220,130,-70,.15,1],['kof',210,170,-80,150,-.1,1.1],['slt',220,180,140,140,.1,1.06]]);
  // bardak, çatal
  const gl=ob(seg(t,k+.35,k+.8),1.4);put(g,fd('sut',210,210),930,820,{s:gl*.95});
  put(g,spr('catal',70,420,g=>{g.fillStyle='#B7C3CE';rr(g,27,150,16,270,8);g.fill();rr(g,8,110,54,60,24);g.fill();[8,24,40,54].forEach(x=>{rr(g,x,0,9,130,5);g.fill()})},{blur:10,sy:5}),80,1150,{s:1.02,a:gl,r:-.03});
  head(g,['Kahvaltı da *bizden,*'],430,350,92,t,{at:k+.45,step:.16});
  head(g,['öğle yemeği *de.*'],420,480,92,t,{at:o+.02,step:.16,hl:C.coral,hc:'#fff'});
  if(t>st-.2){const p=seg(t,st-.18,st),s=lerp(3,1,ic(p));put(g,spr('damga',780,250,g=>{g.fillStyle='#FFFBF2';rr(g,0,0,780,250,30);g.fill();g.strokeStyle=C.red;g.lineWidth=14;rr(g,18,18,744,214,20);g.stroke();g.lineWidth=5;rr(g,38,38,704,174,12);g.stroke();g.fillStyle=C.red;font(g,112,700);g.textAlign='center';g.textBaseline='middle';g.fillText('Ücrete dahil',390,130)},{blur:40,sy:16}),540,1620,{s,a:p,r:-.06})}
  g.restore();vig(g,.12)};

// 5 · Üç gelişim alanı
S.gelisim=(g,t,L)=>{
  g.drawImage(bg('gel',q=>{grad(q,'#DFF0F7','#FFF6E6');q.strokeStyle='rgba(31,58,95,.07)';q.lineWidth=3;for(let i=0;i<30;i++){q.beginPath();q.moveTo(0,i*66);q.lineTo(W,i*66);q.stroke()}}),0,0);
  head(g,['Üç alanda','*birlikte* büyüyor'],590,230,96,t,{at:L('üç alanda')-.3,step:.2});
  // boy cetveli 2→6
  const r=ob(seg(t,.1,.8),1.1),hz=L('Hareketle')-.25,go=ic(seg(t,hz-.15,hz+.3)),Y=n=>1290-(n-2)*165;
  put(g,spr('cetvel',130,1560,g=>{g.fillStyle='#FFD27A';rr(g,0,0,130,1560,24);g.fill();g.fillStyle='#F0B84F';g.fillRect(0,0,16,1560);for(let i=0;i<56;i++){g.fillStyle=C.ink;const y=1530-i*27.5;g.fillRect(16,y,i%6==0?52:26,i%6==0?7:4)}font(g,60,600);g.textAlign='center';g.textBaseline='middle';[2,3,4,5,6].forEach(n=>g.fillText(n,96,Y(n)-300))}),70,1860+(1-r)*1700,{ay:1,ax:.5});
  const gr=io(seg(t,L('İki')+.15,L('altı')+1.5)),yas=lerp(2,6,gr),my=Y(yas);
  if(go<1){const hh=1850-my,bb=Math.sin(t*3.2)*.02;put(g,kid('buyuk',{...KIDS[2],arms:'up',dot:1},3),590,1860+go*1500,{ay:1,s:hh/(1230-120)*r,r:bb});
    g.save();g.globalAlpha=(1-go)*cl(r);g.setLineDash([18,14]);g.strokeStyle=C.coral;g.lineWidth=6;g.beginPath();g.moveTo(140,my);g.lineTo(980,my);g.stroke();g.restore();
    put(g,spr('isaret',250,110,g=>{g.fillStyle=C.coral;rr(g,34,0,216,110,28);g.fill();g.beginPath();g.moveTo(0,55);g.lineTo(46,18);g.lineTo(46,92);g.closePath();g.fill()}),142,my,{ax:0,s:r*(1-go)});g.save();g.globalAlpha=(1-go)*cl(r);g.fillStyle='#fff';font(g,64,700);g.textAlign='center';g.textBaseline='middle';g.fillText(Math.min(6,Math.floor(yas+.02))+' yaş',284,my+4);g.restore()}
  // panolar
  const P=[['Hareketle',"bedeni",C.coral,'#fff','dans',470,.62,.55,1.75],['keşifle','zihni',C.yel,C.ink,'yapim',870,.35,.35,1.05],['oyunla','duyguları',C.grn,'#fff','kalp',1270,.5,.3,1]];
  P.forEach((p,i)=>{const s=L(p[0])-.18,e=seg(t,s,s+.55),q=ob(e,1.2);if(e<=0)return;const d=i%2?-1:1,y=p[5]+(i>0?20*i:0),nx=590+(1-q)*1300*d;
    g.save();g.translate(nx,y+210);g.rotate((1-q)*.2*d+[-.018,.016,-.012][i]);put(g,spr('pano'+i,850,420,g=>{g.fillStyle=p[2];rr(g,0,0,850,420,40);g.fill();g.fillStyle='rgba(255,255,255,.14)';circ(g,i%2?800:60,380,150);g.fill()},{blur:34,sy:16}),0,0);
    const sx=i%2?-1:1;const im=photo('pn'+i,IMG[p[4]],i==1?400:[320,0,370][i],360,{fx:p[6],fy:p[7],z:p[8],b:14});put(g,im,[-242,196,-212][i],-4,{r:sx*-.03+sw(t-s-.4,1.2,3)*.05});
    if(i==0&&IMG.barbaros){const e2=ob(seg(t,s+.35,s+.8),1.3);g.save();g.beginPath();g.rect(-425,-320,850,530);g.clip();const b=IMG.barbaros;g.translate(306,212+(1-e2)*420);g.scale(.37,.37);g.drawImage(b,-b.width/2,-b.height);g.restore()}
    g.save();g.translate([58,-212,206][i],0);head(g,[p[0].toLocaleLowerCase('tr'),],0,-34,i?54:46,t,{f:'b',w:800,c:p[3],at:s+.15});head(g,[p[1]],0,62,[72,112,82][i],t,{c:p[3],at:s+.4});g.restore();g.restore()});
  const nm=ob(seg(t,L('Hareketle')+.75,L('Hareketle')+1.15),1.8);put(g,spr('bn',330,62,g=>{rr(g,0,0,330,62,31);g.fillStyle='#FFFBF2';g.fill();font(g,27,800,'b');g.fillStyle=C.ink;g.textAlign='center';g.textBaseline='middle';g.fillText('Temel Hareket Eğitmeni',165,33)}),868,870,{s:nm,r:-.02});
  kite(g,u=>[lerp(1300,-300,seg(u,L('oyunla')-.5,L('oyunla')+2.4)),1800+Math.sin(u*2.2)*50-seg(u,L('oyunla')-.5,L('oyunla')+2.4)*200],t,.5,'#4FA6B8')};

// 5b · Seanslar: karışık yumak oyunla çözülüp kalbe dönüşür
const YUM=(()=>{const N=260,A=[],B=[];for(let i=0;i<=N;i++){const u=i/N,a=u*TAU;A.push([Math.sin(a*7.0+.4)*92+Math.sin(a*3.1)*52+Math.cos(a*11.3)*22,Math.cos(a*5.0+1.1)*72+Math.sin(a*8.7)*34+Math.cos(a*2.3)*22]);const h=Math.PI-a+Math.PI;B.push([Math.pow(Math.sin(a),3)*112,-(13*Math.cos(a)-5*Math.cos(2*a)-2*Math.cos(3*a)-Math.cos(4*a))*7.2])}return[A,B]})();
function yuz(k,c,m){return spr('yuz'+k,150,150,g=>{g.fillStyle='#FFFBF2';circ(g,75,75,75);g.fill();g.fillStyle=c;circ(g,75,75,63);g.fill();g.strokeStyle=g.fillStyle=C.ink;g.lineCap='round';g.lineWidth=8;
  if(m=='mutlu'){[[52],[98]].forEach(a=>{g.beginPath();g.arc(a[0],68,10,Math.PI*1.05,Math.PI*1.95);g.stroke()});g.beginPath();g.arc(75,82,24,.1*Math.PI,.9*Math.PI);g.stroke()}
  else{circ(g,52,66,7);g.fill();circ(g,98,66,7);g.fill();g.beginPath();if(m=='uzgun'){g.arc(75,112,20,Math.PI*1.15,Math.PI*1.85);g.stroke();g.fillStyle='#4F8FD6';g.beginPath();g.moveTo(104,78);g.quadraticCurveTo(116,96,104,100);g.quadraticCurveTo(93,96,104,78);g.fill()}else if(m=='kizgin'){g.moveTo(56,104);g.lineTo(94,104);g.moveTo(38,46);g.lineTo(62,56);g.moveTo(112,46);g.lineTo(88,56);g.stroke()}else{g.ellipse(75,102,10,13,0,0,TAU);g.stroke();g.beginPath();g.moveTo(40,50);g.lineTo(60,42);g.moveTo(110,50);g.lineTo(90,42);g.stroke()}}},{blur:16,sy:8})}
S.seans=(g,t,L)=>{
  g.drawImage(bg('sea',q=>{grad(q,'#E9DDF3','#FBE9DC','#F6E4EC');q.fillStyle='rgba(255,255,255,.28)';for(let i=0;i<9;i++)q.fillRect(i*128,0,56,1330);const l=q.createLinearGradient(0,1330,0,H);l.addColorStop(0,'#D9B48C');l.addColorStop(1,'#B98A5E');q.fillStyle=l;q.fillRect(0,1330,W,590);q.fillStyle='#FFFBF2';q.fillRect(0,1312,W,24)}),0,0);
  const o=L('oyunla anlatır')-.15,ruh=L('Çocuğunuzun')-.2,psi=L('psikologlarımız')-.3,ot=L('oyun terapisi')-.12,bs=L('birebir')-.12,us=L('Üstelik')-.2;
  const e=(a,d=.5,k=1.5)=>ob(seg(t,a,a+d),k),coz=io(seg(t,o,ruh+1.1)),yana=io(seg(t,psi-.1,psi+.6));
  // halı ve oyuncaklar
  put(g,spr('hali',940,300,g=>{g.fillStyle='#fff';g.beginPath();g.ellipse(470,150,470,150,0,0,TAU);g.fill();[[C.pink,430,132],['#FFE3A6',330,98],['#CFE6DE',220,64]].forEach(a=>{g.fillStyle=a[0];g.beginPath();g.ellipse(470,150,a[1],a[2],0,0,TAU);g.fill()})},{blur:16,sy:8}),540,1530,{s:e(.05)});
  put(g,spr('raf',250,330,g=>{g.fillStyle='#C98B5A';rr(g,0,0,250,330,14);g.fill();g.fillStyle='#F3DDB8';[[16,16],[16,172]].forEach(a=>{g.fillRect(a[0],a[1],218,140)});[['#E8735F',30,60,28,96],['#4F8FD6',62,40,28,116],['#FFD27A',94,70,28,86],['#5BAE8C',126,50,28,106]].forEach(a=>{g.fillStyle=a[0];rr(g,a[1],a[2],a[3],a[4],4);g.fill()});g.fillStyle=C.coral;circ(g,196,126,30);g.fill();g.fillStyle='#8C6BC2';rr(g,34,240,66,66,8);g.fill();g.fillStyle=C.yel;rr(g,108,240,66,66,8);g.fill();g.fillStyle='#4FA6B8';g.beginPath();g.moveTo(182,306);g.lineTo(208,236);g.lineTo(234,306);g.fill()}),930,1336,{ay:1,s:e(.12)*(1-yana*.0),a:1-yana});
  // çocuk
  const kx=lerp(330,540,yana),mutlu=coz>.72;put(g,kid(mutlu?'sm':'sw',{...KIDS[3],arms:mutlu?'up':'mid',mood:mutlu?'':'worry'},2),kx,1560,{ay:1,s:.74*(1+.0*yana),sy:e(.15,.6,1.2),r:Math.sin(t*2)*.012});
  put(g,spr('oyev',190,200,g=>{g.fillStyle='#FFFBF2';g.fillRect(20,86,150,114);g.fillStyle=C.coral;g.beginPath();g.moveTo(95,0);g.lineTo(190,94);g.lineTo(0,94);g.closePath();g.fill();g.fillStyle='#4F8FD6';rr(g,74,136,42,64,8);g.fill();g.fillStyle=C.yel;g.fillRect(34,104,30,28);g.fillRect(126,104,30,28)},{blur:14}),lerp(560,300,yana),1620+(1-seg(t,.3,.6))*30,{ay:1,s:e(.32),r:-.04,a:1-yana});
  put(g,spr('ayi',170,200,g=>{g.fillStyle='#B97A4B';circ(g,40,34,24);g.fill();circ(g,130,34,24);g.fill();circ(g,85,70,58);g.fill();g.beginPath();g.ellipse(85,150,54,50,0,0,TAU);g.fill();g.fillStyle='#E8C39A';g.beginPath();g.ellipse(85,156,32,32,0,0,TAU);g.fill();g.beginPath();g.ellipse(85,86,26,20,0,0,TAU);g.fill();g.fillStyle='#2A2A35';circ(g,64,62,6);g.fill();circ(g,106,62,6);g.fill();g.beginPath();g.ellipse(85,78,9,6,0,0,TAU);g.fill()},{blur:14}),lerp(730,790,yana),1640,{ay:1,s:e(.42),a:1-yana,r:.05+Math.sin(t*2.4)*.02});
  // düşünce bulutu
  const bx=lerp(640,540,yana),by=lerp(752,690,yana),be=e(.45,.6,1.3),bs2=lerp(1,.66,yana);g.save();g.translate(bx,by);g.scale(be*bs2,be*bs2);
  put(g,spr('dusb',640,520,g=>{g.fillStyle='#fff';[[170,210,130],[330,160,150],[480,230,135],[400,330,130],[220,330,130]].forEach(a=>{circ(g,...a);g.fill()});circ(g,120,452,30);g.fill();circ(g,70,504,16);g.fill()},{blur:34,sy:16}),0,0,{});
  const P=YUM[0].map((a,i)=>{const b=YUM[1][i],w=(1-coz)*7;return[lerp(a[0]*1.75,b[0]*1.5,coz)+Math.sin(t*3+i*.2)*w,lerp(a[1]*1.45,b[1]*1.5,coz)+Math.cos(t*2.6+i*.17)*w-14]});
  g.lineCap=g.lineJoin='round';if(coz>.9){g.globalAlpha=(coz-.9)*10*.9;g.fillStyle='#FBD3CB';g.beginPath();P.forEach((p,i)=>g[i?'lineTo':'moveTo'](p[0],p[1]));g.fill();g.globalAlpha=1}
  const cols=['#5D6B78','#8C6BC2','#4F8FD6','#5BAE8C','#E9B44C','#E8735F'];for(let k=0;k<6;k++){const a=Math.floor(k*P.length/6),b=Math.min(P.length-1,Math.floor((k+1)*P.length/6));g.strokeStyle='#5D6B78';g.lineWidth=13;const pth=()=>{g.beginPath();for(let i=a;i<=b;i++)g[i>a?'lineTo':'moveTo'](P[i][0],P[i][1]);g.stroke()};pth();g.globalAlpha=seg(coz,.1+k*.1,.4+k*.1);g.strokeStyle=cols[(k+1)%6];pth();g.globalAlpha=1}
  g.restore();
  // duygular
  const D=[['a','#FFD27A','mutlu',-1.0,-.52],['b','#A9CDEB','uzgun',.90,-.66],['c','#F2A08E','kizgin',-1.08,.16],['d','#C7B3E3','kaygi',.92,.52]];D.forEach((d,i)=>{const q=e(ruh+.35+i*.16,.45,2);if(q>0)put(g,yuz(d[0],d[1],d[2]),bx+d[3]*lerp(370,330,yana),by-10+d[4]*lerp(260,230,yana)+Math.sin(t*2+i*1.6)*9,{s:q*lerp(1.05,.86,yana),r:Math.sin(t*1.7+i)*.07})});
  // psikologlar
  [['gulsah',215,'Psk. Gülşah Göçen',0],['dilge',865,'Psk. Dilge Karakaşoğlu',.14]].forEach((a,i)=>{const q=oc(seg(t,psi+a[3],psi+.6+a[3]));if(q<=0)return;const im=IMG[a[0]];g.save();g.translate(a[1]+(1-q)*(i?500:-500),1560);g.scale(.52,.52);g.shadowColor='rgba(60,30,50,.35)';g.shadowBlur=22;g.shadowOffsetY=8;g.drawImage(im,-im.width/2,-im.height);g.restore();
    put(g,spr('stg'+i,370,74,g=>{rr(g,0,0,370,74,37);g.fillStyle='#FFFBF2';g.fill();font(g,30,800,'b');g.fillStyle=C.ink;g.textAlign='center';g.textBaseline='middle';g.fillText(a[2],185,40)}),a[1],1566,{s:ob(seg(t,psi+.4+a[3],psi+.8+a[3]),1.8)})});
  // yazılar
  head(g,['Duygular bazen','*oyunla* anlatılır'],540,300,100,t,{at:L('Çocuklar')+.1,step:.3,out:psi-.25,hl:C.coral,hc:'#fff'});
  head(g,['Çocuğunuzu daha iyi','*anlamak* için'],540,270,92,t,{at:psi,step:.16});
  put(g,pill('oyt','Oyun terapisi',{s:60,bg:C.coral,c:'#fff',f:'h',w:600}),300,1700,{s:e(ot,.45,2),r:-.03});
  put(g,pill('brs','Birebir seans',{s:60,bg:C.grn,c:'#fff',f:'h',w:600}),780,1700,{s:e(bs,.45,2),r:.03});
  put(g,spr('kysz',900,130,g=>{g.fillStyle=C.navy;rr(g,0,0,900,130,40);g.fill();font(g,56,600);g.textBaseline='middle';const a='3–18 yaş',b='  ·  Kayıt şartı yok',w=g.measureText(a+b).width;g.fillStyle=C.yel;g.fillText(a,450-w/2,70);g.fillStyle='#fff';g.fillText(b,450-w/2+g.measureText(a).width,70)}),540,1836,{s:e(us+.25,.5,1.5)});
  vig(g,.1)};

// 6 · Atölyeler: yığına atılan fotoğraflar + kâğıt bebek zinciri
function yogaCard(){return spr('yogaK',860,860,g=>{g.fillStyle='#CFE6DE';g.fillRect(0,0,860,860);g.fillStyle='#FFE9B0';circ(g,430,400,290);g.fill();g.fillStyle='#8CC2A8';blob(g,[[-60,900],[0,700],[250,640],[500,700],[760,640],[920,720],[920,900]]);g.fill();g.fillStyle='#B58AD0';rr(g,240,700,380,34,17);g.fill();
  g.lineCap='round';g.strokeStyle='#F2C6A0';g.lineWidth=36;g.beginPath();g.moveTo(400,390);g.quadraticCurveTo(330,290,424,168);g.moveTo(460,390);g.quadraticCurveTo(530,290,436,168);g.stroke();
  g.strokeStyle='#4F6FA8';g.lineWidth=46;g.beginPath();g.moveTo(436,520);g.lineTo(436,690);g.stroke();g.beginPath();g.moveTo(420,520);g.lineTo(310,590);g.lineTo(420,632);g.stroke();g.fillStyle='#E8735F';rr(g,372,370,116,176,40);g.fill();g.fillStyle='#5A3A28';circ(g,430,290,72);g.fill();circ(g,430,212,30);g.fill();g.fillStyle='#F2C6A0';circ(g,430,302,60);g.fill();g.fillStyle='#5A3A28';g.beginPath();g.arc(430,296,64,Math.PI*1.05,Math.PI*1.95);g.quadraticCurveTo(430,262,368,296);g.fill();g.strokeStyle='#2A2A35';g.lineWidth=5;[[408,1],[452,1]].forEach(a=>{g.beginPath();g.arc(a[0],304,8,.1*Math.PI,.9*Math.PI);g.stroke()});g.beginPath();g.arc(430,322,12,.15*Math.PI,.85*Math.PI);g.stroke();g.strokeStyle='#F2C6A0';g.lineWidth=30},{sh:0,pad:0})}
function abcCard(){return spr('abcK',860,860,g=>{g.fillStyle='#BFE0F2';g.fillRect(0,0,860,860);g.fillStyle='#D9A86C';g.fillRect(0,690,860,170);const B=[['A',150,470,C.coral],['B',360,470,C.yel],['C',570,470,'#5BAE8C'],['Hi!',255,254,'#8C6BC2'],['☺',470,254,'#4F8FD6']];B.forEach((b,i)=>{g.save();g.translate(b[1]+105,b[2]+110);g.rotate([-.03,.02,-.02,.05,-.06][i]);g.shadowColor='rgba(20,30,50,.3)';g.shadowBlur=16;g.shadowOffsetY=8;g.fillStyle='#FFFBF2';rr(g,-105,-105,210,210,24);g.fill();g.shadowColor='transparent';g.fillStyle=b[3];rr(g,-86,-86,172,172,16);g.fill();g.fillStyle='#fff';font(g,b[0].length>1?88:126,700);g.textAlign='center';g.textBaseline='middle';if(b[0]=='☺'){circ(g,0,0,54);g.fill();g.fillStyle=b[3];circ(g,-18,-12,7);g.fill();circ(g,18,-12,7);g.fill();g.strokeStyle=b[3];g.lineWidth=8;g.lineCap='round';g.beginPath();g.arc(0,4,26,.12*Math.PI,.88*Math.PI);g.stroke()}else g.fillText(b[0],0,8);g.restore()});g.fillStyle='#fff';rr(g,470,70,330,130,50);g.fill();g.beginPath();g.moveTo(560,190);g.lineTo(540,250);g.lineTo(620,190);g.fill();g.fillStyle=C.navy;font(g,64,700);g.textAlign='center';g.textBaseline='middle';g.fillText('Let’s play!',635,138)},{sh:0,pad:0})}
S.atolye=(g,t,L)=>{
  g.drawImage(bg('at',q=>{grad(q,'#9ED2EC','#E9F6EE','#CBE8F5')}),0,0);rays(g,540,1000,1500,t,20,'rgba(255,255,255,.22)');
  put(g,cloud('a1'),(t*26)%1500-200,240,{s:.9});put(g,cloud('a2'),(700+t*18)%1500-200,1720,{s:1.1});put(g,cloud('a3'),(300+t*34)%1500-200,1560,{s:.7});
  // çamaşır ipi flamalar
  g.strokeStyle='#8C5B3A';g.lineWidth=5;g.beginPath();g.moveTo(-10,110);g.quadraticCurveTo(540,250,1090,110);g.stroke();for(let i=0;i<9;i++){const u=(i+.5)/9,x=u*1100-10,y=110+Math.sin(u*Math.PI)*70;g.save();g.translate(x,y);g.rotate(Math.sin(t*2.4+i)*.1);g.fillStyle=[C.coral,C.yel,C.grn,C.pink,'#4F8FD6'][i%5];g.beginPath();g.moveTo(-36,0);g.lineTo(36,0);g.lineTo(0,74);g.closePath();g.fill();g.restore()}
  const it=[['uçurtma','Uçurtma',IMG.ucurtma1,.35,.45,1.1],['şarkı','Müzik ve şarkı',null,.5,.5,1],['Boyuyor','Boyama',IMG.boya,.5,.45,1],['dans','Dans ve ritim',IMG.dans,.5,.6,1.25],['İngilizce','İngilizce oyunlar',abcCard(),.5,.5,1],['çocuk yogası','Çocuk yogası',yogaCard(),.5,.5,1]];
  const fly=L('Üstelik')-.25,R=[-.05,.045,-.03,.05,-.045,.03];
  it.forEach((a,i)=>{const s=L(a[0])-.22,e=seg(t,s,s+.42);if(e<=0)return;const q=oc(e),nx=i<5?seg(t,L(it[i+1][0])-.1,L(it[i+1][0])+.25):0;const f=ic(seg(t,fly+(5-i)*.05,fly+.75+(5-i)*.05));if(f>=1)return;
    const px=540+(1-q)*(i%2?900:-900)+f*(i%2?1300:-1300),py=930+(1-q)*500-f*900+(i%3-1)*14,rot=R[i]+(1-q)*(i%2?.9:-.9)+f*(i%2?1.6:-1.6);
    let sp;if(!a[2]){ // şarkı: canlı görüntü
      sp=photo('at'+i,IMG.sahne,800,800,{cap:a[1],b:24,capH:130,capS:70,fx:.6,fy:.5})}else sp=photo('at'+i,a[2],800,800,{cap:a[1],b:24,capH:130,capS:70,fx:a[3],fy:a[4],z:a[5]});
    const land=1+.10*(1-seg(t,s+.3,s+.6))*q;g.save();g.translate(px,py);g.rotate(rot);g.scale(land,land);put(g,sp,0,0);
    if(!a[2]&&nx<1){g.save();const X=-424+24,Y=-(800+24+130)/2+24;g.beginPath();g.rect(X,Y,800,800);g.clip();cover(g,vf('yeniyil',t-s),X,Y,800,800,.5,.42);g.restore();
      for(let k=0;k<5;k++){const a2=((t-s)*.7+k*.2)%1;g.save();g.globalAlpha=Math.sin(a2*Math.PI);g.translate(-300+k*150,150-a2*520+Math.sin(a2*9+k)*20);g.rotate(Math.sin(t*4+k)*.2);g.fillStyle=[C.yel,'#fff',C.coral][k%3];g.strokeStyle=g.fillStyle;g.lineWidth=9;g.shadowColor='rgba(0,0,0,.35)';g.shadowBlur=8;g.beginPath();g.ellipse(0,0,21,15,-.4,0,TAU);g.fill();g.beginPath();g.moveTo(18,-4);g.lineTo(18,-78);g.lineTo(48,-62);g.stroke();g.restore()}}
    if(nx>0&&f==0){g.globalAlpha=.16*nx;g.fillStyle='#1B2B3A';rr(g,-424,-477,848,954,10);g.fill()}
    g.restore()});
  kite(g,u=>{const a=seg(u,L('uçurtma')-.6,L('şarkı')+1.6),b=seg(u,fly-.5,fly+1.6);return u<fly-.6?[lerp(-260,1400,a),lerp(1550,360,a)+Math.sin(u*3)*60]:[lerp(1350,-300,b),lerp(1500,500,b)+Math.sin(u*3)*50]},t,.85);
  // kâğıt bebek zinciri
  const n0=L('on kişilik')-.35;if(t>n0-.3){head(g,['*10*','kişilik küçük gruplar'].slice(1),540,560,84,t,{at:n0+.25,step:.16});
    const cnt=Math.max(1,Math.min(10,Math.ceil(oc(seg(t,n0,n0+1.1))*10))),pp=ob(seg(t,n0-.1,n0+.35),2);g.save();g.translate(540,350);g.scale(pp,pp);put(g,spr('dai',270,270,g=>{g.fillStyle=C.coral;circ(g,135,135,134);g.fill();g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=6;g.setLineDash([16,12]);circ(g,135,135,116);g.stroke()}),0,0);g.fillStyle='#fff';font(g,170,700);g.textAlign='center';g.textBaseline='middle';g.fillText(cnt,0,10);g.restore();
    [[0,1100],[5,1560]].forEach((row,ri)=>{const u=seg(t,n0+ri*.22,n0+1+ri*.22),e=ob(u,1.1);if(u<=0)return;for(let i=0;i<5;i++){const x=540+(i-2)*198*e*(1+0),f=Math.max(.06,cl(e));const hop=Math.abs(Math.sin((t-n0)*3.2+i*.7+ri))*14*seg(t,n0+1.1,n0+1.5);put(g,kid('z'+(row[0]+i),{...KIDS[row[0]+i],arms:i%2?'mid':'up',mood:''}),x,row[1]-hop,{ay:1,s:1.02,sx:f,r:Math.sin((t-n0)*3+i)*.02})}});
    const m=L('Çünkü')-.1;if(t>m){const e=ob(seg(t,m,m+.45),1.4);put(g,spr('zaman',900,170,g=>{g.fillStyle=C.navy;rr(g,0,0,900,170,48);g.fill();font(g,72,600);g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff';const a='Her çocuğa ',b='zaman',c=' kalsın';const wa=g.measureText(a).width,wb=g.measureText(b).width,wc=g.measureText(c).width,x=450-(wa+wb+wc)/2;g.textAlign='left';g.fillText(a,x,90);g.fillStyle=C.yel;g.fillText(b,x+wa,90);g.fillStyle='#fff';g.fillText(c,x+wa+wb,90)}),540,1700,{s:e})}}};

// 7 · Referans: sahne
function curtain(){return spr('perde',640,2060,g=>{for(let i=0;i<10;i++){const l=g.createLinearGradient(i*64,0,i*64+64,0);l.addColorStop(0,'#6E1424');l.addColorStop(.45,'#C22B45');l.addColorStop(.62,'#A92039');l.addColorStop(1,'#5E0F1D');g.fillStyle=l;g.fillRect(i*64,0,65,2040+(i%2)*14)}g.fillStyle='#E9B44C';g.fillRect(0,1850,640,16)},{blur:40,sx:0})}
function curtains(g,o,t){ // o:1 kapalı 0 açık
  const s=lerp(.17,.87,o),wv=Math.sin(t*2)*.01;put(g,curtain(),-10,-20,{ax:0,ay:0,sx:s+wv});g.save();g.translate(W+10,-20);g.scale(-1,1);put(g,curtain(),0,0,{ax:0,ay:0,sx:s+wv});g.restore();
  put(g,spr('valans',1160,250,g=>{for(let i=0;i<6;i++){const l=g.createLinearGradient(0,0,0,240);l.addColorStop(0,'#7E1729');l.addColorStop(1,'#C22B45');g.fillStyle=l;g.beginPath();g.moveTo(i*194,0);g.lineTo(i*194+196,0);g.lineTo(i*194+196,130);g.quadraticCurveTo(i*194+98,280,i*194,130);g.closePath();g.fill();g.strokeStyle='#E9B44C';g.lineWidth=9;g.beginPath();g.moveTo(i*194,130);g.quadraticCurveTo(i*194+98,280,i*194+196,130);g.stroke()}}),540,-40,{ay:0})}
S.referans=(g,t,L)=>{
  g.drawImage(bg('sah',q=>{grad(q,'#1C1430','#3A2448','#2A1B40');const l=q.createLinearGradient(0,1480,0,H);l.addColorStop(0,'#8A5A3B');l.addColorStop(1,'#5B3622');q.fillStyle=l;q.fillRect(0,1480,W,440);q.strokeStyle='rgba(40,18,8,.4)';q.lineWidth=4;for(let i=-8;i<9;i++){q.beginPath();q.moveTo(540+i*80,1480);q.lineTo(540+i*230,H);q.stroke()}}),0,0);
  // spotlar
  g.save();g.globalCompositeOperation='screen';[[170,.30],[910,-.30]].forEach((a,i)=>{g.save();g.translate(a[0],0);g.rotate(a[1]*-1+Math.sin(t*.9+i*2)*.08);const l=g.createLinearGradient(0,0,0,1700);l.addColorStop(0,'rgba(255,236,180,.42)');l.addColorStop(1,'rgba(255,236,180,.03)');g.fillStyle=l;g.beginPath();g.moveTo(-30,0);g.lineTo(-270,1700);g.lineTo(270,1700);g.lineTo(30,0);g.fill();g.restore()});g.restore();
  const b=L('Bornova')-.3,a1=L('iş birliğiyle')-.05,a2=L('Yirmi')-.3,a3=L('uçurtma')-.3,m=L('Sahnede')-.35;
  head(g,['Bu masala','dün başlamadık.'],540,760,104,t,{c:'#FFF6E6',at:L('Bu masala')+.25,step:.24,out:b-.05,sh:'rgba(0,0,0,.5)'});
  // iplerle inen dekorlar
  const act=(s,e,big,sub,cap,side)=>{if(t<s-.1||t>e+.5)return;const d=ob(seg(t,s,s+.6),1.15),u=ic(seg(t,e-.05,e+.4)),y=lerp(-1100,500,d)-u*1700,r=sw(t-s-.3,.9,1.7)*.05;g.save();g.translate(540,-300);g.rotate(r);g.translate(-540,300);g.strokeStyle='#C9A06A';g.lineWidth=6;g.beginPath();g.moveTo(330,-300);g.lineTo(330,y+10);g.moveTo(750,-300);g.lineTo(750,y+10);g.stroke();
    big(y);side.forEach((f,i)=>{const q=ob(seg(t,s+.45+i*.18,s+.9+i*.18),1.7);put(g,photo('sd'+f[0],IMG[f[0]],f[3],f[4],{b:14,fx:f[5]??.5,fy:f[6]??.4,z:f[8]||1}),f[1],y+f[2],{s:q,r:f[7]})});
    const c=ob(seg(t,s+.3,s+.75),1.7);put(g,pill('ac'+cap,cap,{s:66,bg:C.yel,f:'h',w:600}),540,y+990,{s:c,r:-.02});g.restore()};
  const vid=(k,s)=>y=>{put(g,spr('cer',664,930,g=>{g.fillStyle='#FFFDF8';rr(g,0,0,664,930,18);g.fill()},{blur:40,sy:18}),540,y,{ay:0});g.save();g.beginPath();g.roundRect(540-310,y+22,620,886,8);g.clip();cover(g,vf(k,t-s),230,y+22,620,886,.5,.5);g.restore()};
  const pht=(k,fx,fy,z)=>y=>put(g,photo('bg'+k,IMG[k],620,886,{b:22,fx,fy,z}),540,y,{ay:0});
  act(a1,a2,vid('yeniyil',a1),0,'Yeni yıl şenlikleri',[['selfi',262,690,300,330,.5,.5,-.09],['p2027',826,220,280,350,.7,.6,.08]]);
  act(a2,a3,vid('nisan',a2),0,'23 Nisan kutlaması',[['nisanekip',812,650,310,390,.5,.7,.07]]);
  act(a3,m,pht('ucus',.55,.5,1),0,'Uçurtma şenliği',[['ucurtma1',268,260,320,340,.35,.45,-.08],['ekipmasa',812,680,320,340,.5,.4,.07]]);
  // tabela
  const sg=ob(seg(t,b,b+.55),1.2),sr=sw(t-b-.3,.8,1.6)*.05;if(sg>0){g.save();g.translate(540,0);g.rotate(sr);g.strokeStyle='#C9A06A';g.lineWidth=7;g.beginPath();g.moveTo(-280,-10);g.lineTo(-280,lerp(-300,265,sg));g.moveTo(280,-10);g.lineTo(280,lerp(-300,265,sg));g.stroke();put(g,spr('tabela',860,190,g=>{g.fillStyle='#FFF6E6';rr(g,0,0,860,190,34);g.fill();g.strokeStyle=C.gold;g.lineWidth=10;rr(g,12,12,836,166,26);g.stroke();g.fillStyle=C.ink;font(g,66,600);g.textAlign='center';g.textBaseline='middle';g.fillText('Bornova Belediyesi',430,72);g.fillStyle=C.coral;font(g,44,800,'b');g.fillText('iş birliğiyle',430,134)}),0,lerp(-300,250,sg),{ay:0});
    for(let i=0;i<14;i++){const on=(Math.floor(t*4)+i)%2;g.fillStyle=on?'#FFE39A':'#B98A3E';const x=-390+i*60;circ(g,x,lerp(-300,250,sg)+4,8);g.fill();circ(g,x,lerp(-300,250,sg)+186,8);g.fill()}g.restore()}
  // foto duvarı
  const wall=['celenk2','agaclar','kart','sahne','masa','yerde','kedi','cikartma','boya','kurabiye','uclu','tepsi'],fxy={sahne:[.65,.5],yerde:[.4,.45],kart:[.5,.4],kedi:[.5,.35],agaclar:[.2,.5],uclu:[.5,.35],tepsi:[.4,.35],kurabiye:[.4,.6]};
  wall.forEach((k,i)=>{const s=m+.05+i*.11,e=ob(seg(t,s,s+.42),1.5);if(e<=0)return;const c=i%3,r=(i/3)|0,f=fxy[k]||[.5,.45];put(g,photo('w'+k,IMG[k],250,256,{b:12,fx:f[0],fy:f[1]}),540+(c-1)*278,630+r*296,{s:e*(1+.02*Math.sin(t*2+i)),r:(rnd(i+3)-.5)*.13})});
  const o=1-io(seg(t,.72,1.75));curtains(g,o,t);vig(g,.3)};

// 8 · Veliler
S.veli=(g,t,L)=>{
  g.drawImage(bg('aks',q=>grad(q,'#2A2F63','#F0A37A','#8A5B8C')),0,0);stars(g,t,40,800,30);
  put(g,hill('v1',['#5A4A7E','#43396B'],140,2),540,1500,{ay:0});put(g,hill('v2',['#3B3463','#2B2A54'],110,5),540,1660,{ay:0});
  // fenerler
  [[110,300,0],[970,240,1],[70,1480,2],[1010,1430,3],[540,1790,4]].forEach((a,i)=>{const y=a[1]+Math.sin(t*.8+i)*18-t*6;g.save();g.globalCompositeOperation='screen';const l=g.createRadialGradient(a[0],y,10,a[0],y,190);l.addColorStop(0,'rgba(255,200,110,.5)');l.addColorStop(1,'rgba(255,200,110,0)');g.fillStyle=l;g.fillRect(a[0]-200,y-200,400,400);g.restore();put(g,spr('fen'+i%2,100,140,g=>{g.fillStyle=i%2?'#F59A6A':'#FFC861';blob(g,[[10,30],[50,6],[90,30],[96,90],[74,128],[26,128],[4,90]]);g.fill();g.fillStyle='rgba(120,50,30,.4)';g.fillRect(28,122,44,12);g.strokeStyle='rgba(150,70,40,.35)';g.lineWidth=3;[30,50,70].forEach(x=>{g.beginPath();g.moveTo(x,10);g.lineTo(x,124);g.stroke()})},{shc:'rgba(255,190,90,.6)',blur:26,sy:0,sx:0}),a[0],y,{s:1.05,r:Math.sin(t+i)*.06})});
  head(g,['Gelen veliler','*ne_dedi?*'],540,240,104,t,{c:'#FFF6E6',at:L('Gelen')+.05,step:.2,sh:'rgba(0,0,0,.35)'});
  const Q=[['“Gülşah','Emine K.','Çok güzel bir etkinlikti, Gülşah hanımın ilgisi çok yüksek. Yeni etkinliklerini bekliyoruz.','Gülşah hanımın ilgisi çok yüksek.',C.coral],['“Çok güzel','Ayça Ç.','Çok güzel genç bir kadro, bu yaşlarındaki genç girişimlerini destekliyorum ve başarılarının devamını diliyorum.','Çok güzel genç bir kadro,',C.grn],['“Çocuklarımız','Sevgi S.','İşlerini severek yapan insanlarla dolu bir kurum, çocuklarımız etkinliklerine bayıldı, herkese çok teşekkür ederim.','çocuklarımız etkinliklerine bayıldı,','#8C6BC2']];
  Q.forEach((q,i)=>{const s=L(q[0])-.4,e=seg(t,s,s+.6),b=ob(e,1.2);if(e<=0)return;const d=i%2?1:-1,y=600+i*400;g.save();g.translate(540+(1-b)*1200*d,y);g.rotate([-.02,.018,-.014][i]+(1-b)*.25*d+Math.sin(t*1.1+i)*.004);
    put(g,spr('mek'+i,940,356,g=>{g.fillStyle='#FFFBF2';rr(g,0,0,940,356,34);g.fill();g.fillStyle=q[4];rr(g,0,0,20,356,10);g.fill();circ(g,88,296,30);g.fill();g.fillStyle='#fff';heart(g,88,296,15);g.fill();g.fillStyle=C.ink;font(g,38,800,'b');g.textBaseline='middle';g.fillText(q[1],136,298);g.fillStyle='#5F6E7A';font(g,33,700,'b');const nw=q[1].length*21+160;g.fillText('etkinliğimize katılan veli',nw,300)},{blur:34,sy:16}),0,0);
    font(g,40,600,'w');const Lx=wrapT(g,q[2],830),a=q[2].indexOf(q[3]),z=a+q[3].length,hp=seg(t,s+.35,s+.35+q[3].length*.05);let tot=0;const hw=[];Lx.forEach((ln,li)=>ln.forEach(w=>{if(w.i>=a&&w.i<z)hw.push([w,li]);}));const sum=hw.reduce((k,w)=>k+w[0].w,0);let ac=0;
    hw.forEach(([w,li])=>{const p=cl((hp*sum-ac)/w.w);ac+=w.w;if(p>0){g.fillStyle='rgba(255,210,122,.95)';const last=hw.filter(k=>k[1]==li).pop()[0]===w;g.fillRect(-424+w.x-5,-130+li*60-27,(w.w+(last?10:18))*p,52)}});
    g.textBaseline='middle';g.textAlign='left';Lx.forEach((ln,li)=>ln.forEach(w=>{const on=w.i>=a&&w.i<z;g.fillStyle=on?C.ink:'rgba(27,43,58,.62)';g.fillText(w.t,-424+w.x,-130+li*60)}));g.restore()});
  vig(g,.2)};

// 9 · Akşam evde
S.aksam=(g,t,L)=>{
  g.drawImage(bg('evg',q=>grad(q,'#101D3B','#27406B','#182B52')),0,0);stars(g,t,90,1500,60);put(g,moon(),965,150,{s:.68,r:-.2});
  head(g,['Masal *evde_de*','sürüyor'],470,250,100,t,{c:'#FFF6E6',at:L('Masal')+.1,step:.24});
  // pencere
  const e=ob(seg(t,.1,.75),1.1);g.save();g.translate(540,1130);g.scale(e,e);
  put(g,spr('pencere',980,1360,g=>{g.fillStyle='#C98B5A';rr(g,0,0,980,1360,50);g.fill();const l=g.createLinearGradient(0,0,0,1360);l.addColorStop(0,'#FFE7B0');l.addColorStop(1,'#FFC977');g.fillStyle=l;rr(g,36,36,908,1288,30);g.fill();g.fillStyle='rgba(255,255,255,.22)';for(let i=0;i<12;i++)g.fillRect(36+i*80,36,34,1288);g.fillStyle='#B0714A';g.fillRect(36,1130,908,194);g.fillStyle='#C98B5A';g.fillRect(36,1130,908,22)},{shc:'rgba(255,200,100,.5)',blur:60,sy:0,sx:0}),0,0);
  g.beginPath();g.roundRect(-454,-644,908,1288,30);
  const kap=()=>{g.save();g.beginPath();g.roundRect(-454,-644,908,1288,30);g.clip()};
  const kx=ic(seg(t,L('psikologlarımızın')-.75,L('psikologlarımızın')-.25)),kg=ob(seg(t,.35,.95),1.4);
  kap();put(g,kid('evanne',{c:'#8C6BC2',hair:'#5A3A28',style:'long',dress:1,arms:'mid'},1.6),-85,458+kx*700,{ay:1,s:.84,sy:kg,r:Math.sin(t*1.8)*.02});put(g,kid('evcocuk',{...KIDS[1],arms:'up'},1.6),165,458+kx*700,{ay:1,s:.72,sy:kg,r:Math.sin(t*2.6)*.03});
  g.fillStyle='#B0714A';g.fillRect(-454,450,908,200);g.fillStyle='#C98B5A';g.fillRect(-454,450,908,22);g.restore();
  // mektup
  const a=L('Her ay')-.25,m=seg(t,a,a+.5);if(m>0){const b=ob(m,1.4),op=oc(seg(t,a+.45,a+.95));g.save();g.translate(-215,-420+(1-b)*-500);g.rotate(-.05+(1-b)*-.6);
    const env=spr('zarf',420,280,g=>{g.fillStyle='#F3C9A0';rr(g,0,0,420,280,18);g.fill()}),fl=spr('zarfon',420,280,g=>{g.fillStyle='#FBDDBB';g.beginPath();g.moveTo(0,20);g.lineTo(210,170);g.lineTo(420,20);g.lineTo(420,262);g.quadraticCurveTo(420,280,402,280);g.lineTo(18,280);g.quadraticCurveTo(0,280,0,262);g.closePath();g.fill();g.fillStyle=C.coral;heart(g,210,178,28);g.fill()},{blur:12,sy:-3});
    put(g,env,0,120);put(g,spr('mektup',370,360,g=>{g.fillStyle='#fff';rr(g,0,0,370,360,12);g.fill();g.fillStyle=C.coral;font(g,42,600);g.textAlign='center';g.fillText('Gelişim',185,70);g.fillText('mektubu',185,116);g.fillStyle='rgba(27,43,58,.16)';for(let i=0;i<4;i++){rr(g,40,150+i*28,i==3?160:290,10,5);g.fill()}}),0,70-op*210,{});put(g,fl,0,120);g.restore();
    put(g,pill('heray','Her ay',{s:44,bg:C.coral,c:'#fff',f:'h',w:600}),-215,-130,{s:ob(seg(t,a+.7,a+1.1),2),r:-.04})}
  // sohbet sorusu
  const c=L('her cuma')-.2,d=ob(seg(t,c,c+.5),1.6);if(d>0){g.save();g.translate(225,-430);g.rotate(.04+Math.sin(t*1.6)*.01);g.scale(d,d);put(g,spr('balon',440,360,g=>{g.fillStyle=C.navy;rr(g,0,0,440,290,46);g.fill();g.beginPath();g.moveTo(110,270);g.lineTo(80,356);g.lineTo(200,280);g.fill();g.fillStyle=C.yel;font(g,34,800,'b');g.textAlign='center';g.fillText('Hafta sonu sohbeti',220,62);g.fillStyle='#fff';font(g,42,600,'w');g.fillText('Bu hafta seni en',220,130);g.fillText('çok ne mutlu',220,184);g.fillText('etti?',220,238)}),0,0);g.restore();put(g,pill('cuma','Her cuma',{s:44,bg:C.yel,f:'h',w:600}),260,-190,{s:ob(seg(t,c+.5,c+.9),2),r:.04})}
  // kule
  kap();const k=L('psikologlarımızın')-.3,cols=[C.coral,'#D9A86C',C.navy,C.grn,C.yel,'#E3C39A'];for(let i=0;i<9;i++){const s=k+i*.17,f=seg(t,s,s+.3);if(f<=0)continue;const y=470-i*62-(1-f*f)*900,sq=f>=1?1-.16*Math.exp(-(t-s-.3)*14):1,wob=f>=1?sw(t-s-.3,1.4,2.4)*.012:0;g.save();g.translate(-190,y);g.rotate(wob);
    if(i%2==0)put(g,spr('blk'+i,330,58,g=>{g.fillStyle=cols[(i/2|0)%6];rr(g,0,0,330,58,10);g.fill();g.fillStyle='rgba(255,255,255,.2)';rr(g,8,6,314,12,6);g.fill();if(i==4){g.fillStyle='#fff';font(g,32,700,'b');g.textAlign='center';g.textBaseline='middle';g.fillText('Sarıl!',165,32)}},{blur:12,sy:6}),0,0,{ay:1,sy:sq});
    else for(let j=0;j<3;j++)put(g,spr('blk'+i+j,102,58,g=>{g.fillStyle=cols[(i+j)%6];rr(g,0,0,102,58,10);g.fill();g.fillStyle='rgba(255,255,255,.2)';rr(g,6,6,90,12,6);g.fill()},{blur:12,sy:6}),(j-1)*113,0,{ay:1,sy:sq});g.restore()}
  g.restore();
  const kk=L('Konuşan')-.1;head(g,['Konuşan','*Kule*'],225,190,86,t,{at:kk,step:.28,hl:C.coral,hc:'#fff'});
  head(g,['Aile oyunumuz'],225,90,38,t,{f:'b',w:800,c:'#6B4326',at:L('aile oyunumuz')-.1});
  put(g,pill('yakinda','Yakında',{s:34,bg:C.navy,c:'#fff'}),225,370,{s:ob(seg(t,kk+.6,kk+1),2)});
  g.restore();vig(g,.25)};

// 10 · Eksik kahraman
S.kahraman=(g,t,L)=>{
  g.drawImage(bg('sayfa',q=>{q.fillStyle='#FBF0DA';q.fillRect(0,0,W,H);const l=q.createLinearGradient(0,0,200,0);l.addColorStop(0,'rgba(130,95,50,.34)');l.addColorStop(1,'rgba(130,95,50,0)');q.fillStyle=l;q.fillRect(0,0,200,H);q.strokeStyle='#D9A86C';q.lineWidth=8;q.strokeRect(70,70,W-140,H-140);q.lineWidth=3;q.strokeRect(92,92,W-184,H-184);[[80,80],[W-80,80],[80,H-80],[W-80,H-80]].forEach(a=>{q.fillStyle=C.coral;star(q,a[0],a[1],38,.45);q.fill()})}),0,0);
  const w=L('Sizin')-.1,z=1+.05*seg(t,0,4);g.save();g.translate(540,960);g.scale(z,z);g.translate(-540,-960);
  const lit=oc(seg(t,w+.2,w+.9));if(lit>0){g.save();g.globalAlpha=lit;rays(g,540,1290,900,t,18,'rgba(255,205,100,.34)');g.restore()}
  // çocuklar; ortadaki yer boş
  [[190,0],[355,3],[725,4],[890,1]].forEach((a,i)=>{const e=ob(seg(t,.35+i*.08,.8+i*.08),1.6);put(g,kid('f'+a[1],{...KIDS[a[1]],arms:'up'}),a[0],1560,{ay:1,s:1.0,sy:e,r:Math.sin(t*2.4+i)*.02})});
  g.save();g.translate(540,1330);const pul=1+Math.sin(t*5)*.015+lit*.08;g.scale(pul,pul);g.fillStyle=lit>0?C.yel:'rgba(217,168,108,.16)';g.globalAlpha=1;star(g,0,0,190,.56);if(lit>0){g.shadowColor='rgba(255,190,70,.9)';g.shadowBlur=60*lit}g.fill();g.shadowColor='transparent';g.setLineDash([20,16]);g.lineDashOffset=-t*30;g.strokeStyle=lit>0?C.coral:'#B98A56';g.lineWidth=7;star(g,0,0,190,.56);g.stroke();g.setLineDash([]);if(lit<1){g.globalAlpha=1-lit;g.fillStyle='#B98A56';font(g,170,700);g.textAlign='center';g.textBaseline='middle';g.fillText('?',0,14)}if(lit>0){g.globalAlpha=lit;g.fillStyle=C.coral;heart(g,0,6,62*ob(lit,2));g.fill()}g.restore();
  head(g,['Bu masalın kahramanı:'],540,430,66,t,{f:'w',w:700,at:.35,step:.2});
  g.strokeStyle='#B98A56';g.lineWidth=6;g.setLineDash([4,18]);g.lineCap='round';g.beginPath();g.moveTo(170,720);g.lineTo(910,720);g.stroke();g.setLineDash([]);
  const wp=seg(t,w,w+1.15);g.save();font(g,92,700,'w');g.textAlign='center';g.fillStyle=C.coral;const tw=g.measureText('sizin çocuğunuz').width;g.beginPath();g.rect(540-tw/2-20,540,(tw+40)*wp,250);g.clip();g.fillText('sizin çocuğunuz',540,694);g.restore();
  const px=540-tw/2+tw*wp,py=690+Math.sin(t*34)*(wp>0&&wp<1?26:0)-(wp>=1?oc(seg(t,w+1.15,w+1.6))*60:0),pi=oc(seg(t,.7,1.2));put(g,spr('kalem',70,400,g=>{g.fillStyle='#F3D2A8';g.beginPath();g.moveTo(35,400);g.lineTo(6,320);g.lineTo(64,320);g.closePath();g.fill();g.fillStyle=C.ink;g.beginPath();g.moveTo(35,400);g.lineTo(26,374);g.lineTo(44,374);g.closePath();g.fill();g.fillStyle='#4F8FD6';g.fillRect(6,60,58,262);g.fillStyle='#6FA8E6';g.fillRect(24,60,20,262);g.fillStyle='#C9D3DC';g.fillRect(6,40,58,24);g.fillStyle=C.pink;rr(g,6,0,58,46,14);g.fill()}),px+(1-pi)*500,py-(1-pi)*300,{ay:1,r:.45,s:.95});
  g.restore()};

// 11 · Kapanış
S.son=(g,t,L)=>{
  dawn(g,t);const cta=L('Ücretsiz')-.3,end=L('Gelin')-.3,sr=oc(seg(t,0,1.4));rays(g,540,1000,1700,t,20,'rgba(255,240,190,.45)');put(g,sun(),540,1330-sr*260,{s:1.3});
  put(g,cloud('s1'),120+t*14,300,{s:.9});put(g,cloud('s2'),840-t*10,520,{s:.75});
  yard(g,t,1);
  // tarih
  const e1=seg(t,.2,.75),o1=ic(seg(t,cta-.15,cta+.35));if(e1>0&&o1<1){g.save();g.translate(0,-o1*1200);const b=ob(e1,1.3);put(g,spr('takvim',620,560,g=>{g.fillStyle='#fff';rr(g,0,30,620,530,40);g.fill();g.fillStyle=C.coral;g.beginPath();g.roundRect(0,30,620,170,[40,40,0,0]);g.fill();g.fillStyle='#5D6B78';[150,310,470].forEach(x=>{rr(g,x-12,0,24,74,12);g.fill()});g.fillStyle='#fff';font(g,84,600);g.textAlign='center';g.textBaseline='middle';g.fillText('Haziran',310,130);g.fillStyle=C.ink;font(g,220,700);g.fillText('2027',310,350);g.fillStyle=C.grn;font(g,54,600);g.fillText('açılıyoruz!',310,496)},{blur:40,sy:20,grain:.4}),540,420,{s:b,r:-.03+sw(t-.6,.9,2)*.05});put(g,pill('onk','Ön kayıtlarımız başladı',{s:58,bg:C.yel,f:'h',w:600}),540,810,{s:ob(seg(t,L('ön kayıt')-.1,L('ön kayıt')+.35),1.9),r:.015});g.restore()}
  // el sallayan gerçek görüntü + çağrı
  const v=seg(t,cta,cta+.55),oe=ic(seg(t,end+1.5,end+2));if(v>0){const b=ob(v,1.15);g.save();g.translate((1-b)*1200,0);g.translate(0,-oe*1500);g.save();g.translate(540,440);g.rotate(-.02);put(g,spr('selc',960,560,g=>{g.fillStyle='#fffdf8';rr(g,0,0,960,560,18);g.fill()},{blur:40,sy:18}),0,0);g.beginPath();g.roundRect(-458,-258,916,516,8);g.clip();cover(g,vf('selam',t-cta),-458,-258,916,516,.5,.4);g.restore();g.restore();
    const c=ob(seg(t,cta+.35,cta+.85),1.3),wa=(g,s)=>{g.fillStyle='#fff';circ(g,0,0,s*.95);g.fill();g.beginPath();g.moveTo(-s*.8,s*.3);g.lineTo(-s*1.02,s*1.02);g.lineTo(-s*.2,s*.8);g.fill();g.strokeStyle=C.grn;g.lineWidth=s*.24;g.lineCap='round';g.beginPath();g.arc(s*.32,-s*.32,s*.78,Math.PI*.62,Math.PI*.98);g.stroke()};
    const ph=lerp(970,900,oe);put(g,spr('ctak',900,330,g=>{g.fillStyle=C.grn;rr(g,0,0,900,330,54);g.fill();g.fillStyle='#CFE6DE';font(g,46,700,'b');g.textAlign='center';g.textBaseline='middle';g.fillText('Ücretsiz ön görüşme',450,66);g.fillStyle='#fff';font(g,102,700);g.fillText('0553 341 29 12',450,166);g.save();g.translate(300,264);wa(g,25);g.restore();g.textAlign='left';font(g,44,700,'b');g.fillStyle=C.yel;g.fillText("WhatsApp'tan yazın",344,266)},{blur:40,sy:18}),540,ph,{s:c*(1+.012*Math.sin(t*4))})}
  // son: logo
  const l=seg(t,end+1.6,end+2.2);if(l>0){const b=ob(l,1.4);put(g,logoCard(),540,410,{s:b*1.02});put(g,pill('ig','@masalcocukbakimevi',{s:48,bg:C.paper,f:'h',w:600}),540,1140,{s:ob(seg(t,end+2.1,end+2.5),1.8)})}
  put(g,spr('kapb',940,280,g=>{g.fillStyle=C.navy;rr(g,0,0,940,280,60);g.fill();g.strokeStyle='rgba(255,210,122,.7)';g.lineWidth=5;g.setLineDash([18,14]);rr(g,16,16,908,248,46);g.stroke()},{blur:34}),540,1700,{s:ob(seg(t,end+.05,end+.5),1.3)});
  head(g,['Gelin, bu masala','*birlikte* başlayalım'],540,1685,80,t,{c:'#FFFBF2',at:end+.3,step:.24});
  kite(g,u=>{const a=seg(u,.4,3.6),b=(u-end-1.2);return b<0?[lerp(-300,1400,a),1150-Math.sin(a*Math.PI)*420]:[lerp(1380,900,oc(seg(b,0,1.6)))+Math.sin(b*1.4)*24,lerp(1500,1290,oc(seg(b,0,1.6)))+Math.sin(b*2)*18]},t,.72);
  for(let i=0;i<60;i++){const s=end+1.7,a=t-s-rnd(i)*.4;if(a<0||a>4)continue;const x=540+(rnd(i+11)-.5)*1300*oc(cl(a/1.6)),y=700-(1-Math.pow(1-cl(a/.7),2))*(500+rnd(i+5)*500)+a*a*190;g.save();g.translate(x,y);g.rotate(a*4+i);g.fillStyle=[C.coral,C.yel,C.pink,C.grn,'#4F8FD6','#fff'][i%6];g.scale(1,Math.cos(a*6+i));g.fillRect(-9,-14,18,28);g.restore()}
  const f=seg(t,L.total-.5,L.total);if(f>0){g.fillStyle=`rgba(255,246,230,${f*0})`;g.fillRect(0,0,W,H)}};
