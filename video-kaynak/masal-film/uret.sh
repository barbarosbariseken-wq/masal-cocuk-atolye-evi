cd /home/claude/film; mkdir -p p
python3 -c "
import json
d=json.load(open('tl.json'));e=[round(x[1]*30)/30 for x in d['p']]+[d['total']]
L=[(b-a,i,a,b) for i,(a,b) in enumerate(zip(e,e[1:]))]
g=[[],[]];s=[0,0]
for x in sorted(L,reverse=True): k=s.index(min(s));g[k].append(x);s[k]+=x[0]
for k in 0,1: open(f'is{k}','w').write(''.join(f'{a} {b} p/{i:02d}.mp4\n' for _,i,a,b in g[k]))
"
is(){ while read a b f; do if [ -z "$S" ] || echo " $S " | grep -q " $(basename $f .mp4) "; then node cek.js film $a $b $f | grep -v 404; fi; done < $1; }
is is0 & is is1 & wait
ls p/??.mp4 | sed "s/^/file '\/home\/claude\/film\//;s/$/'/" > liste.txt
ffmpeg -v error -y -f concat -safe 0 -i liste.txt -i karisim.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart film.mp4 && ffprobe -v error -show_entries stream=codec_type,duration,nb_frames -of csv=p=0 film.mp4 && ls -la film.mp4
