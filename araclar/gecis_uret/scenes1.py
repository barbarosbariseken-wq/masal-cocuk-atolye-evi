import math, random
OL='#1B2B3A'; NV='#1F3A5F'
def mix(a,b,t):
    a=a.lstrip('#');b=b.lstrip('#')
    if len(a)==3:a=''.join(c*2 for c in a)
    if len(b)==3:b=''.join(c*2 for c in b)
    ca=[int(a[i:i+2],16) for i in (0,2,4)];cb=[int(b[i:i+2],16) for i in (0,2,4)]
    return '#%02X%02X%02X'%tuple(round(x+(y-x)*t) for x,y in zip(ca,cb))
def P(*pts): return ' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)
def G(inner,x=0,y=0,rot=0,s=1,cls='',st='',mirror=False):
    tr=f'translate({x:.1f} {y:.1f})'
    if rot: tr+=f' rotate({rot})'
    if s!=1 or mirror: tr+=f' scale({-s if mirror else s} {s})'
    if cls or st: inner=f'<g class="{cls}" style="{st}">{inner}</g>'
    return f'<g transform="{tr}">{inner}</g>'
def star(cx,cy,r,fill,ri=None,rot=-90):
    ri=ri or r*.45; pts=[]
    for i in range(10):
        rr=r if i%2==0 else ri; a=math.radians(rot+i*36)
        pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    return f'<polygon points="{P(*pts)}" fill="{fill}" stroke="{fill}" stroke-width="2" stroke-linejoin="round"/>'
def heart(cx,cy,s,fill):
    return f'<path transform="translate({cx} {cy}) scale({s})" fill="{fill}" d="M0 14C-22 -2 -26 -10 -26 -18A13 13 0 0 1 0 -22A13 13 0 0 1 26 -18C26 -10 22 -2 0 14Z"/>'
def sparkle(cx,cy,r,fill):
    return f'<path transform="translate({cx} {cy}) scale({r/50})" fill="{fill}" d="M0 -50C4 -20 20 -4 50 0C20 4 4 20 0 50C-4 20 -20 4 -50 0C-20 -4 -4 -20 0 -50Z"/>'
def rnd(a,b,r): return r.uniform(a,b)

# ---------------------------------------------------------------- S1  FİLM ŞERİDİ  (zemin -> lacivert)
def s1():
    H=150
    cols=['#FFD27A','#F4A3B8','#7CC9B2','#8FB4E6','#E8735A']
    def ic(k,cx,cy):
        if k==0: return star(cx,cy,11,'#fff',5)
        if k==1: return heart(cx,cy+2,.46,'#fff')
        if k==2: return f'<path d="M{cx-11} {cy+9}V{cy-1}L{cx} {cy-11}L{cx+11} {cy-1}V{cy+9}Z" fill="#fff"/><rect x="{cx-3}" y="{cy+1}" width="6" height="8" fill="{cols[2]}"/>'
        if k==3: return f'<g fill="#fff"><circle cx="{cx-6}" cy="{cy+3}" r="6"/><circle cx="{cx+1}" cy="{cy-2}" r="8"/><circle cx="{cx+8}" cy="{cy+3}" r="6"/><rect x="{cx-6}" y="{cy+1}" width="14" height="8"/></g>'
        return f'<circle cx="{cx}" cy="{cy}" r="11" fill="#fff"/><circle cx="{cx-4}" cy="{cy-3}" r="1.7" fill="{OL}"/><circle cx="{cx+4}" cy="{cy-3}" r="1.7" fill="{OL}"/><path d="M{cx-5} {cy+3}Q{cx} {cy+9} {cx+5} {cy+3}" fill="none" stroke="{OL}" stroke-width="1.8" stroke-linecap="round"/>'
    roll=[]
    for x in range(-420,1900,21):
        roll.append(f'<rect x="{x}" y="51" width="12" height="9" rx="3" class="zm"/><rect x="{x}" y="97" width="12" height="9" rx="3" class="zm"/>')
    for i,x in enumerate(range(-420,1900,84)):
        k=i%5
        roll.append(f'<rect x="{x}" y="64" width="72" height="30" rx="5" fill="{cols[k]}"/>'+ic(k,x+36,79))
    strip=(f'<g transform="rotate(-2.2 720 78)">'
           f'<rect x="-400" y="46" width="2240" height="64" fill="#0B1A31"/><rect x="-400" y="46" width="2240" height="2.5" fill="#fff" opacity=".1"/>'
           f'<g class="a-roll">{"".join(roll)}</g></g>')
    def popcorn(x,y,s,rot,d):
        inner=''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFF6DD" stroke="#E7C98E" stroke-width="1.6"/>' for cx,cy,r in [(-9,3,8),(8,2,9),(0,-8,8.5),(-3,8,7)])+'<circle cx="4" cy="3" r="3" fill="#FFD27A"/><circle cx="-6" cy="-3" r="2.2" fill="#FFD27A" opacity=".8"/>'
        return G(inner,x,y,rot,s,'a-fl',f'--d:{d}s;--t:{4+abs(d)%2}s')
    top=lambda x:46-(x-720)*0.0384
    pops=''.join(popcorn(x,top(x)-24+dy,s,r,d) for x,dy,s,r,d in [(150,0,1.05,-12,-.5),(262,-14,.8,14,-1.6),(372,6,.95,-6,-2.6),(1020,2,.9,10,-.9),(1130,-10,1.0,-14,-2),(1250,0,.85,8,-3.2),(1340,-14,.7,-8,-1.2)])
    clap=''
    return dict(H=H,body=pops+strip,par='xMidYMid slice',lo=None,mt=.22,mb=-.5)

# ---------------------------------------------------------------- S2  MASAL ŞATOSU  (lacivert -> zemin)
def s2():
    H=210; rng=random.Random(2); o=[]
    for i in range(40):
        x=rng.uniform(16,1424); y=rng.uniform(8,130); r=rng.choice([1.1,1.5,2.0])
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff" opacity="{rng.uniform(.45,.95):.2f}" class="a-tw" style="--d:-{rng.uniform(0,4):.1f}s;--t:{rng.uniform(2.5,5):.1f}s"/>')
    for x,y,d in [(300,84,0),(430,120,-3),(560,52,-6),(930,40,-2),(1040,96,-5),(1170,62,-1),(1290,110,-4),(210,128,-7)]:
        o.append(G(f'<circle r="9" fill="#FFE9A0" opacity=".22"/><circle r="3.2" fill="#FFE9A0"/>',x,y,0,1,'a-dr',f'--d:{d}s;--t:{9+abs(d)}s'))
    def win(cx,cy,w,h,d):
        return f'<path class="a-fx" style="--d:{d}s" fill="#FFD27A" d="M{cx-w/2} {cy+h}V{cy+w/2}A{w/2} {w/2} 0 0 1 {cx+w/2} {cy+w/2}V{cy+h}Z"/>'
    def merl(x0,x1,y,w=20,gap=14,cls='cw'):
        s=''; x=x0
        while x+w<=x1+.1: s+=f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="12"/>'; x+=w+gap
        return s
    def flag(px,py,c,d):
        return f'<path d="M{px} {py}V{py-20}" stroke="{OL}" stroke-width="2" stroke-opacity=".6"/>'+G(f'<path d="M0 0L26 7L0 14Z" fill="{c}"/>',px,py-20,0,1,'a-flag',f'--d:{d}s')
    c=[]
    # arka kuleler
    c.append(f'<rect class="cw" x="470" y="132" width="34" height="80"/><path d="M464 134L510 134L487 100Z" fill="#FFC857"/>')
    c.append(f'<rect class="cw" x="936" y="138" width="34" height="80"/><path d="M930 140L976 140L953 108Z" fill="#7CC9B2"/>')
    # salon
    c.append(merl(598,846,100)+f'<rect class="cw" x="596" y="112" width="250" height="100"/>')
    # sol kule
    c.append(f'<rect class="cw" x="540" y="78" width="64" height="134"/><rect fill="{NV}" opacity=".08" x="586" y="78" width="18" height="134"/><path d="M530 80L614 80L572 30Z" fill="#E8735A"/>'+flag(572,30,'#FFC857',0))
    # sağ kule
    c.append(f'<rect class="cw" x="836" y="90" width="64" height="122"/><rect fill="{NV}" opacity=".08" x="882" y="90" width="18" height="122"/><path d="M826 92L910 92L868 42Z" fill="#9A8BE0"/>'+flag(868,42,'#E8735A',-.8))
    # kale
    c.append(f'<rect class="cw" x="664" y="66" width="112" height="146"/><rect fill="{NV}" opacity=".08" x="756" y="66" width="20" height="146"/><rect class="cw" x="690" y="42" width="60" height="26"/><rect fill="{NV}" opacity=".08" x="736" y="42" width="14" height="26"/><path d="M680 44L760 44L720 8Z" fill="#4FA38C"/>'+flag(720,8,'#F4A3B8',-1.6))
    c.append(win(572,104,14,26,0)+win(868,116,14,26,-1.1)+win(700,88,14,24,-.4)+win(740,88,14,24,-1.7)+win(720,52,10,14,-.8)+win(640,138,14,24,-1.3)+win(800,138,14,24,-.2))
    c.append(f'<path d="M703 176V150A17 17 0 0 1 737 150V176Z" fill="{NV}"/>')
    # tepe
    hill=lambda x:190-30*math.exp(-((x-720)/250)**2)+8*math.sin(2*math.pi*x/1440*2+.8)
    pts=[(x,hill(x)) for x in range(-10,1451,10)]
    c.append('<path class="zm" d="M-10 220V'+f'{pts[0][1]:.1f}'+''.join(f'L{x} {y:.1f}' for x,y in pts)+'V220Z"/>')
    for x,r,col in [(300,17,'#7CC9B2'),(352,12,'#4FA38C'),(1090,15,'#4FA38C'),(1150,19,'#7CC9B2'),(1250,12,'#8FD0A8')]:
        by=hill(x)+4
        c.append(f'<rect x="{x-3}" y="{by-r}" width="6" height="{r+2}" rx="2" fill="#8B5E3C"/><circle cx="{x}" cy="{by-r-r*.8:.1f}" r="{r}" fill="{col}"/>')
    return dict(H=H,body=''.join(o)+''.join(c),par='xMidYMax slice',lo=f'linear-gradient(180deg,rgba(31,58,95,0) 0,{NV} calc(min(var(--H),var(--h)*1px)*.28 - 9px))',mt=-.28,mb=0)

# ---------------------------------------------------------------- S3  UÇURTMALAR
def s3():
    H=150; o=[]
    def kite(x,y,s,c1,c2,rot,d,bows):
        top=(0,-36);rt=(26,0);bt=(0,42);lf=(-26,0)
        k=f'<polygon points="{P(top,lf,bt)}" fill="{c1}"/><polygon points="{P(top,rt,bt)}" fill="{c2}"/><path d="M0 -36V42M-26 0H26" stroke="{OL}" stroke-width="2" opacity=".45"/><polygon points="{P(top,rt,bt,lf)}" fill="none" stroke="{OL}" stroke-width="2.4" stroke-linejoin="round"/>'
        tail=f'<path d="M0 42q14 14 0 28t0 28" fill="none" stroke="{OL}" stroke-width="2" stroke-linecap="round"/>'
        for i,by in enumerate((70,98)):
            cc=bows[i%len(bows)]
            tail+=f'<path d="M0 {by}L-9 {by-6}V{by+6}ZM0 {by}L9 {by-6}V{by+6}Z" fill="{cc}" stroke="{OL}" stroke-width="1.6" stroke-linejoin="round"/>'
        return G(k+tail,x,y,rot,s,'a-sw',f'--d:{d}s;--t:{4.6+abs(d)*.4}s;transform-origin:50% 22%')
    for x,y,s,c1,c2,rot,d,b in [(300,10,.86,'#E8735A','#FFC857',-8,-.5,['#8FB4E6','#F4A3B8']),(742,2,1.04,'#8FB4E6','#7CC9B2',5,-1.8,['#E8735A','#FFC857']),(1150,14,.82,'#F4A3B8','#A99BE0',-4,-3,['#FFC857','#7CC9B2'])]:
        o.append(f'<path d="M{x} {y+8*s} Q{x+30} {H*.7} {x-60} {H+30}" fill="none" stroke="#8AA39B" stroke-width="1.5"/>')
        o.append(kite(x,y+36*s,s,c1,c2,rot,d,b))
    # küçük bulutlar
    for x,y,s,d in [(110,50,.7,0),(520,70,.6,-5),(980,60,.75,-3),(1340,74,.6,-7)]:
        o.append(G('<g fill="#DCE9F7"><circle cx="-14" cy="4" r="9"/><circle cx="0" cy="-3" r="12"/><circle cx="15" cy="3" r="9"/><rect x="-14" y="2" width="29" height="11" rx="2"/></g>',x,y,0,s*1.2,'a-dr',f'--d:{d}s;--t:{13+abs(d)}s'))
    return dict(H=H,body=''.join(o),par='xMidYMax slice',lo=None,mt=-.53,mb=.3)

# ---------------------------------------------------------------- S4  TIRTIL VE ASMA
def s4():
    H=104; rng=random.Random(4)
    vy=lambda x:42+12*math.sin(2*math.pi*x/400+.6)
    pts=[(x,vy(x)) for x in range(-20,1461,10)]
    o=['<path d="M'+' L'.join(f'{x},{y:.1f}' for x,y in pts)+'" fill="none" stroke="#3C8A78" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>']
    leaf='M0 0C8 -16 30 -18 42 0C30 16 8 16 0 0Z'; cols=['#4FA38C','#7CC9B2','#3C8A78','#8FD0A8']
    for i,x in enumerate(range(30,1440,62)):
        up=i%2==0; rot=(-48 if up else 48)+rng.uniform(-10,10); s=rng.uniform(.85,1.25)
        o.append(G(f'<path d="{leaf}" fill="{cols[i%4]}"/><path d="M2 0H34" stroke="#fff" stroke-opacity=".45" stroke-width="1.6" stroke-linecap="round"/>',x,vy(x),rot,s,'a-sw',f'--d:-{rng.uniform(0,4):.1f}s;--t:{rng.uniform(4,6):.1f}s;transform-origin:0% 50%'))
    for x in (190,590,1010,1300,820):
        y=vy(x)-10; pet=''.join(f'<circle cx="{6*math.cos(math.radians(a)):.1f}" cy="{6*math.sin(math.radians(a)):.1f}" r="5" fill="#F4A3B8"/>' for a in range(-90,270,72))
        o.append(G(pet+'<circle r="3.6" fill="#FFD27A"/>',x,y))
    # uğur böceği
    lx=330; ly=vy(lx)-14
    o.append(G(f'<circle r="9.5" fill="#E8453C"/><path d="M0 -9.5V9.5" stroke="{OL}" stroke-width="1.6"/><circle cx="-4" cy="-2" r="1.8" fill="{OL}"/><circle cx="4" cy="3" r="1.8" fill="{OL}"/><circle cx="-4" cy="5" r="1.5" fill="{OL}"/><circle cx="4" cy="-4" r="1.5" fill="{OL}"/><path d="M-6 -9A6.4 6 0 0 1 6 -9Z" fill="{OL}" transform="translate(0 -1)"/>',lx,ly,0,1.1,'a-cr',f'--t:9s;--d:-2s'))
    # tırtıl
    hx=1000; seg=[]
    for i in range(7,-1,-1):
        x=hx-19*i; y=vy(x)-13-5*math.sin(i*.9)
        r=12 if i==0 else 10.8-i*.28
        seg.append((x,y,r,i))
    cat=''
    for x,y,r,i in seg:
        cat+=f'<path d="M{x-3} {y+r-1}v6M{x+3} {y+r-1}v6" stroke="#5E9A34" stroke-width="2.2" stroke-linecap="round"/>'
    for x,y,r,i in seg:
        cat+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{"#9BD16B" if i%2==0 else "#B2DE80"}" stroke="#5E9A34" stroke-width="2"/>'
    hxx,hyy=seg[-1][0],seg[-1][1]
    cat+=(f'<path d="M{hxx-4} {hyy-11}L{hxx-9} {hyy-24}M{hxx+5} {hyy-11}L{hxx+8} {hyy-25}" stroke="#5E9A34" stroke-width="2" stroke-linecap="round"/><circle cx="{hxx-9}" cy="{hyy-25}" r="2.6" fill="#E8735A"/><circle cx="{hxx+8}" cy="{hyy-26}" r="2.6" fill="#E8735A"/>'
          f'<circle cx="{hxx+2}" cy="{hyy-3}" r="3.8" fill="#fff"/><circle cx="{hxx+10}" cy="{hyy-3}" r="3.4" fill="#fff"/><circle cx="{hxx+3}" cy="{hyy-2.6}" r="1.7" fill="{OL}"/><circle cx="{hxx+11}" cy="{hyy-2.6}" r="1.6" fill="{OL}"/>'
          f'<path d="M{hxx+1} {hyy+4}Q{hxx+6} {hyy+10} {hxx+12} {hyy+4}" fill="none" stroke="#5E9A34" stroke-width="1.9" stroke-linecap="round"/><circle cx="{hxx-3}" cy="{hyy+3}" r="2.6" fill="#F4A3B8" opacity=".75"/>')
    o.append(f'<g class="a-cr" style="--t:8s;--d:-1s">{cat}</g>')
    return dict(H=H,body=''.join(o),par='xMidYMax slice',lo=None,mt=-.58,mb=.12)

# ---------------------------------------------------------------- S5  BOYA KALEMLERİ
def s5():
    H=92; rng=random.Random(5); o=[]
    pal=['#E8735A','#FFC857','#7CC9B2','#8FB4E6','#F4A3B8','#A99BE0','#F29B4B','#4FA38C','#E8453C','#6FB1E0']
    x=10; i=0
    while x<1460:
        c=pal[(i*3+rng.randint(0,2))%len(pal)]; h=rng.randint(58,84); rot=rng.uniform(-2.2,2.2); w=26
        tip=mix(c,'#000',.0); wr=mix(c,'#000',.22); 
        cr=(f'<path d="M{-w/2} {-h+16}L0 {-h}L{w/2} {-h+16}Z" fill="{tip}"/><path d="M-3.4 {-h+5}L0 {-h}L3.4 {-h+5}Z" fill="{mix(c,"#000",.35)}"/>'
            f'<rect x="{-w/2}" y="{-h+16}" width="{w}" height="{h-16}" rx="2" fill="{c}"/>'
            f'<rect x="{-w/2}" y="{-h+30}" width="{w}" height="{min(34,h-34)}" fill="{wr}"/><rect x="{-w/2}" y="{-h+30}" width="{w}" height="2.2" fill="#fff" opacity=".35"/>'
            f'<rect x="{-w/2+4}" y="{-h+16}" width="4.2" height="{h-16}" fill="#fff" opacity=".28"/><rect x="{w/2-6}" y="{-h+16}" width="6" height="{h-16}" fill="#000" opacity=".1"/>')
        o.append(G(cr,x,H,rot,1,'',''))
        x+=rng.randint(31,37); i+=1
    return dict(H=H,body=''.join(o),par='xMidYMax slice',lo=None,mt=-.8,mb=.5)
