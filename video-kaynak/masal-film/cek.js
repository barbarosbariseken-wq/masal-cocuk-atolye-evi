// node cek.js kare T1 T2 ... | node cek.js film BAS BIT dosya
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
(async()=>{const mt={'.html':'text/html','.js':'text/javascript','.jpg':'image/jpeg','.png':'image/png','.json':'application/json','.woff2':'font/woff2'};let on=null;
const sv=http.createServer((q,r)=>{if(q.method=='POST'){const b=[];q.on('data',d=>b.push(d));q.on('end',async()=>{await on(Buffer.concat(b));r.end('ok')});return}const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.statusCode=404;return r.end()}r.setHeader('content-type',mt[path.extname(f)]||'');r.end(d)})}).listen(0);
const port=sv.address().port,b=await chromium.launch({args:['--disable-gpu','--js-flags=--max-old-space-size=4096']}),p=await b.newPage({viewport:{width:1100,height:1940}});p.on('pageerror',e=>console.log('HATA',e.message));p.on('console',m=>{if(m.type()=='error')console.log('C',m.text())});
await p.goto(`http://127.0.0.1:${port}/src/film.html`);const tl=await p.evaluate(()=>yukle());fs.writeFileSync('tl.json',JSON.stringify(tl));
const [mod,...a]=process.argv.slice(2);
if(mod=='olay'){fs.writeFileSync('olay.json',JSON.stringify(await p.evaluate(()=>olaylar())))}
else if(mod=='tl'){console.log(JSON.stringify(tl))}
else if(mod=='kare'){for(const T of a){const s=Date.now();const u=await p.evaluate(T=>{kare(T);return document.getElementById('c').toDataURL('image/jpeg',.9)},+T);fs.writeFileSync(`look/k-${(+T).toFixed(2).padStart(6,'0')}.jpg`,Buffer.from(u.split(',')[1],'base64'))}}
else{const F=30,i0=Math.round(+a[0]*F),i1=Math.round(+a[1]*F),out=a[2];const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','15360',out+'.tmp.mp4'],{stdio:['pipe','inherit','inherit']});
 on=d=>new Promise(r=>ff.stdin.write(d)?r():ff.stdin.once('drain',r));const t0=Date.now();
 await p.evaluate(async([i0,i1])=>{const c=document.getElementById('c');let bek=Promise.resolve();for(let i=i0;i<i1;i++){kare(i/30);const bl=await new Promise(r=>c.toBlob(r,'image/jpeg',.94));await bek;bek=fetch('/f',{method:'POST',body:bl})}await bek},[i0,i1]);
 ff.stdin.end();await new Promise((r,x)=>ff.on('close',c=>c?x(Error('ffmpeg '+c)):r()));fs.renameSync(out+'.tmp.mp4',out);console.log(out,i1-i0,'kare',((Date.now()-t0)/1000).toFixed(0)+'sn')}
await b.close();sv.close()})().catch(e=>{console.log(e);process.exit(1)});
