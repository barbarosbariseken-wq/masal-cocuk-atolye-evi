from scenes1 import *

# ---------------------------------------------------------------- S6  EL İZLERİ + BOYA DARBESİ
def s6():
    H=122; o=[]
    def stroke(y0,A,ph,col,w,x1=1326):
        pts=[(x,y0+A*math.sin(2*math.pi*x/720+ph)) for x in range(-20,x1,10)]
        return f'<path d="M'+' L'.join(f'{x},{y:.1f}' for x,y in pts)+f'" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>', pts
    for y0,A,ph,col,w in [(62,15,0,'#FFD27A',24),(66,15,1.1,'#F4A3B8',19),(60,15,2.2,'#7CC9B2',14)]:
        s,pts=stroke(y0,A,ph,col,w); o.append(s)
        o.append(f'<path d="M'+' L'.join(f'{x},{y-w*.22:.1f}' for x,y in pts)+f'" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="2" stroke-linecap="round"/>')
    def hand(x,y,s,rot,c,mirror=False,d=0):
        inner='<ellipse cx="0" cy="6" rx="18" ry="19"/>'
        for fx,fy,fr,rx,ry in [(-16,-18,-16,5,13),(-6,-27,-5,5.3,15),(6,-27,5,5.3,15),(16,-19,16,5,13)]:
            inner+=f'<ellipse cx="{fx}" cy="{fy}" rx="{rx}" ry="{ry}" transform="rotate({fr} {fx} {fy})"/>'
        inner+='<ellipse cx="-24" cy="2" rx="5.5" ry="12" transform="rotate(-62 -24 2)"/>'
        return G(f'<g fill="{c}">{inner}</g><ellipse cx="-3" cy="3" rx="8" ry="6" fill="#fff" opacity=".22"/>',x,y,rot,s,'a-pop',f'--d:{d}s',mirror)
    for x,y,s,rot,c,m,d in [(150,46,1.05,-14,'#E8735A',False,0),(420,78,.95,10,'#6FB1E0',True,-1.2),(700,44,1.12,-6,'#A99BE0',False,-2.2),(985,80,1.0,16,'#F29B4B',True,-.6),(1235,44,1.05,-10,'#4FA38C',False,-1.8)]:
        o.append(hand(x,y,s,rot,c,m,d))
    for x,y,r,c in [(60,96,4,'#FFD27A'),(95,104,2.6,'#F4A3B8'),(300,20,3.2,'#7CC9B2'),(560,100,3.4,'#E8735A'),(860,16,3,'#F4A3B8'),(1110,102,3.6,'#7CC9B2'),(1400,92,4,'#FFD27A'),(1380,30,2.6,'#6FB1E0')]:
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
    brush=(f'<path d="M0 0C-14 -9 -28 -3 -36 2C-28 9 -14 11 0 8Z" fill="#F4A3B8"/><rect x="0" y="-8" width="28" height="17" rx="2.5" fill="#B8C4C9"/><rect x="5" y="-8" width="3" height="17" fill="#fff" opacity=".4"/><rect x="28" y="-5.5" width="118" height="12" rx="6" fill="#E8735A"/><rect x="34" y="-3.5" width="100" height="3" rx="1.5" fill="#fff" opacity=".35"/>')
    o.append(G(brush,1356,66,-18,1,'a-fl','--t:5s'))
    return dict(H=H,body=''.join(o),par='xMidYMax slice',lo=None,mt=.25,mb=-.78)

# ---------------------------------------------------------------- S7  POLAROİD ÇAMAŞIR İPİ
def s7():
    H=124; o=[]
    sag=lambda x:8+36*(1-(((x%480)-240)/240)**2)
    pts=[(x,sag(x)) for x in range(-10,1451,8)]
    o.append('<path d="M'+' L'.join(f'{x},{y:.1f}' for x,y in pts)+'" fill="none" stroke="#8A6A47" stroke-width="2.4" stroke-linejoin="round"/>')
    for x in (0,480,960,1440):
        o.append(f'<circle cx="{x}" cy="7" r="5" fill="#8A6A47"/>')
    bg=['#FFE6A8','#F9C6D2','#CFE6DE','#CCDCF1','#FBD9C8','#E1D9F7']
    def pic(k,cx,cy,col):
        if k==0: return f'<circle cx="{cx}" cy="{cy}" r="9" fill="#FFC857"/>'+''.join(f'<path d="M{cx+13*math.cos(math.radians(a)):.1f} {cy+13*math.sin(math.radians(a)):.1f}L{cx+17*math.cos(math.radians(a)):.1f} {cy+17*math.sin(math.radians(a)):.1f}" stroke="#FFC857" stroke-width="2.4" stroke-linecap="round"/>' for a in range(0,360,45))
        if k==1: return heart(cx,cy+3,.55,'#E8735A')
        if k==2: return ''.join(f'<circle cx="{cx+7*math.cos(math.radians(a)):.1f}" cy="{cy+7*math.sin(math.radians(a)):.1f}" r="5.4" fill="#fff"/>' for a in range(-90,270,72))+f'<circle cx="{cx}" cy="{cy}" r="4.4" fill="#FFC857"/>'
        if k==3: return f'<path d="M{cx-13} {cy+11}V{cy}L{cx} {cy-12}L{cx+13} {cy}V{cy+11}Z" fill="#E8735A"/><rect x="{cx-4}" y="{cy+2}" width="8" height="9" fill="#fff"/>'
        if k==4: return star(cx,cy,12,'#FFC857',5)
        return f'<g fill="#fff"><circle cx="{cx-7}" cy="{cy+4}" r="7"/><circle cx="{cx+1}" cy="{cy-2}" r="9.5"/><circle cx="{cx+10}" cy="{cy+4}" r="7"/><rect x="{cx-7}" y="{cy+2}" width="17" height="9"/></g>'
    rng=random.Random(7)
    for i,x in enumerate([88,206,332,566,700,812,1070,1190,1318]):
        y=sag(x); rot=rng.uniform(-7,7); k=i%6
        card=(f'<rect x="-22" y="6" width="48" height="60" rx="3" fill="#000" opacity=".08"/><rect x="-24" y="4" width="48" height="60" rx="3" fill="#fff" stroke="#D9E4E0" stroke-width="1.4"/>'
              f'<rect x="-20" y="9" width="40" height="38" rx="2" fill="{bg[k]}"/>'+pic(k,0,28,bg[k])+
              f'<path d="M-14 56Q-8 51 -2 56T10 56" fill="none" stroke="#B9CBC5" stroke-width="2" stroke-linecap="round"/>'
              f'<rect x="-5" y="-6" width="10" height="20" rx="2" fill="#E3B27A" stroke="#B98A52" stroke-width="1.2"/><path d="M-5 4H5" stroke="#B98A52" stroke-width="1.2"/>')
        o.append(G(card,x,y,rot,1,'a-sw',f'--d:-{rng.uniform(0,4):.1f}s;--t:{rng.uniform(3.6,5.4):.1f}s'))
    return dict(H=H,body=''.join(o),par='xMidYMin slice',lo=None,mt=.26,mb=.25)

# ---------------------------------------------------------------- S8  KONUŞMA / DÜŞÜNCE BALONLARI
def s8():
    H=108; o=[]
    def bub(x,y,w,h,c,icon,d,flip=False):
        body=f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="{h*.42}" fill="{c}"/>'
        tx=-w/2+16 if not flip else w/2-16
        sgn=1 if not flip else -1
        tail=f'<path d="M{tx} {h/2-3}L{tx-sgn*9} {h/2+15}L{tx+sgn*17} {h/2-3}Z" fill="{c}"/>'
        return G(body+tail+icon,x,y,0,1,'a-fl',f'--d:{d}s;--t:{5+abs(d)%3}s')
    t=lambda s,c='#fff',sz=34:f'<text x="0" y="{sz*.36:.1f}" text-anchor="middle" font-size="{sz}" fill="{c}" style="font-family:Fredoka,\'Nunito Sans\',sans-serif;font-weight:700">{s}</text>'
    smile=f'<circle cx="-9" cy="-5" r="3" fill="#fff"/><circle cx="9" cy="-5" r="3" fill="#fff"/><path d="M-11 5Q0 16 11 5" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round"/>'
    o.append(bub(110,64,64,46,'#F4A3B8',t('…'),-1.4))
    o.append(bub(250,42,92,64,'#E8735A',heart(0,2,.8,'#fff'),0))
    o.append(bub(480,60,84,60,'#6FB1E0',t('?'),-2.2,True))
    # düşünce bulutu + ampul
    cloud=''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}"/>' for cx,cy,r in [(-52,6,22),(-20,-12,28),(22,-14,30),(54,4,24),(0,12,26)])
    bulb=(f'<circle cx="0" cy="-10" r="24" fill="#FFE29A" opacity=".5"/><path d="M-13 -8A13 13 0 1 1 13 -8C13 -1 7 3 7 9H-7C-7 3 -13 -1 -13 -8Z" fill="#FFD27A" stroke="#E0A93A" stroke-width="2"/>'
          f'<path d="M-4 -4L0 4L4 -4" fill="none" stroke="#C98F2A" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><rect x="-7" y="9" width="14" height="4.5" rx="2" fill="#B8C4C9"/><rect x="-5" y="14" width="10" height="4" rx="2" fill="#9DB1BC"/>'
          +''.join(f'<path d="M{16*math.cos(math.radians(a)):.1f} {-10+16*math.sin(math.radians(a)):.1f}L{23*math.cos(math.radians(a)):.1f} {-10+23*math.sin(math.radians(a)):.1f}" stroke="#FFC857" stroke-width="2.6" stroke-linecap="round"/>' for a in (-150,-110,-70,-30)))
    o.append(G(f'<g fill="#fff" stroke="#D3E0E6" stroke-width="2.4">{cloud}</g><g fill="#fff">{cloud}</g>{bulb}<circle cx="-70" cy="44" r="8" fill="#fff" stroke="#D3E0E6" stroke-width="2"/><circle cx="-88" cy="58" r="5" fill="#fff" stroke="#D3E0E6" stroke-width="2"/><circle cx="-100" cy="68" r="3" fill="#fff" stroke="#D3E0E6" stroke-width="1.6"/>',730,44,0,1.05,'a-fl','--t:6s;--d:-1s'))
    o.append(bub(990,58,88,60,'#7CC9B2',smile,-.7))
    o.append(bub(1200,38,76,56,'#FFC857',t('!',OL,36),-2.6,True))
    o.append(bub(1330,70,66,46,'#A99BE0',star(0,1,13,'#fff',6),-1.9))
    return dict(H=H,body=''.join(o),par='xMidYMax slice',lo=None,mt=-.5,mb=.3,cb=24)

# ---------------------------------------------------------------- S9  DENİZ  (zemin -> beyaz)
def s9():
    H=158; o=[]
    def wave(y0,A,wl,ph,cls,anim):
        pts=[(x,y0+A*math.sin(2*math.pi*x/wl+ph)) for x in range(-int(wl),1441+int(wl),10)]
        return f'<g class="a-wv" style="--w:-{int(wl)}px;--t:{anim}s"><path class="{cls}" d="M{pts[0][0]} {H+10}'+''.join(f'L{x} {y:.1f}' for x,y in pts)+f'L{pts[-1][0]} {H+10}Z"/></g>'
    boat=lambda c1,c2:(f'<path d="M-34 4H34L24 24H-24Z" fill="{c1}" stroke="{OL}" stroke-width="2.4" stroke-linejoin="round"/><path d="M-3 -34V0H-30Z" fill="#fff" stroke="{OL}" stroke-width="2.4" stroke-linejoin="round"/><path d="M3 -24V0H28Z" fill="{c2}" stroke="{OL}" stroke-width="2.4" stroke-linejoin="round"/><path d="M0 -36V4" stroke="{OL}" stroke-width="2.4"/>')
    o.append(wave(96,10,300,0,'sea1',26))
    o.append(G(boat('#E8735A','#FFC857'),300,88,0,1.7,'a-bob','--d:-1s'))
    o.append(wave(114,9,240,1.4,'sea2',19))
    o.append(G(boat('#8FB4E6','#F4A3B8'),1040,108,0,1.3,'a-bob','--d:-2.6s'))
    # zıplayan balık
    fish=(f'<path d="M-24 0Q-6 -17 18 -5Q26 0 18 5Q-6 17 -24 0Z" fill="#F29B4B" stroke="{OL}" stroke-width="2.2" stroke-linejoin="round"/><path d="M-24 0L-38 -11V11Z" fill="#E8735A" stroke="{OL}" stroke-width="2.2" stroke-linejoin="round"/><circle cx="10" cy="-3" r="3.4" fill="#fff"/><circle cx="11" cy="-3" r="1.7" fill="{OL}"/><path d="M14 4Q18 6 20 3" fill="none" stroke="{OL}" stroke-width="1.6" stroke-linecap="round"/><path d="M-8 -8Q-2 -14 4 -9" fill="none" stroke="#fff" stroke-width="2" opacity=".6"/>')
    o.append(G(fish,760,58,-38,1.7,'a-jump','--d:-1.5s'))
    for x,y,r in [(838,108,5),(856,92,3.6),(822,98,3),(872,110,3)]:
        o.append(f'<path d="M{x} {y-r*1.8}Q{x+r*1.4} {y} {x} {y+r}Q{x-r*1.4} {y} {x} {y-r*1.8}Z" fill="#8FB4E6"/>')
    for x,y,s in [(160,34,1.2),(1190,26,1),(1280,50,.8),(560,22,.9)]:
        o.append(G(f'<path d="M-18 6Q-9 -8 0 4Q9 -8 18 6" fill="none" stroke="#7B91A0" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>',x,y,0,s,'a-fl',f'--d:{-x%5}s;--t:4.6s'))
    o.append(wave(134,7,200,2.6,'wh','15'))
    return dict(H=H,body=''.join(o),par='xMidYMax slice',lo='var(--bg-f3f7f6)',mt=-.42,mb=0)

# ---------------------------------------------------------------- S10  OYUNCAK TREN  (beyaz -> zemin)
def s10():
    H=150; o=[]; T=22
    o.append('<rect class="wh" x="-10" y="-10" width="1460" height="%d"/>'%(104+T))
    # raylar
    o.append('<g fill="#C99A6B">'+''.join(f'<rect x="{x}" y="{92+T}" width="13" height="9" rx="2"/>' for x in range(-6,1450,24))+'</g>')
    o.append(f'<rect x="-10" y="{90+T}" width="1460" height="4.4" rx="2" fill="#8AA39B"/><rect x="-10" y="{96.4+T}" width="1460" height="2.6" fill="#6F8A83"/>')
    o.append('<g fill="#B9CBC5">'+''.join(f'<ellipse cx="{x}" cy="{108+T+(i%3)*4}" rx="7" ry="3.4"/>' for i,x in enumerate(range(0,1450,19)))+'</g>')
    def wheel(x,y,r,col='#FFC857'):
        sp=''.join(f'<path d="M0 0L{(r-3)*math.cos(math.radians(a)):.1f} {(r-3)*math.sin(math.radians(a)):.1f}" stroke="{OL}" stroke-width="1.8"/>' for a in range(0,360,60))
        return G(f'<circle r="{r}" fill="{col}" stroke="{OL}" stroke-width="2.4"/>'+f'<g class="a-spin">{sp}<circle r="2.6" fill="{OL}"/></g>',x,y)
    train=[]
    # vagon 2 (mint) ve vagon 1 (sarı)
    for ox,col,cargo in [(-250,'#7CC9B2','b'),(-135,'#FFC857','c')]:
        w=100
        train.append(f'<path d="M{ox+w} 70H{ox+w+14}" stroke="{OL}" stroke-width="3"/>')
        train.append(f'<rect x="{ox}" y="44" width="{w}" height="36" rx="6" fill="{col}" stroke="{OL}" stroke-width="2.4"/><rect x="{ox+8}" y="52" width="{w-16}" height="6" rx="3" fill="#fff" opacity=".45"/>')
        if cargo=='b':
            for i,(c,cx) in enumerate([('#E8735A',ox+22),('#8FB4E6',ox+48),('#F4A3B8',ox+74)]):
                train.append(f'<circle cx="{cx}" cy="34" r="12" fill="{c}" stroke="{OL}" stroke-width="2.2"/><ellipse cx="{cx-4}" cy="30" rx="3" ry="4.5" fill="#fff" opacity=".5"/>')
        else:
            for i,(c,cx,ch) in enumerate([('#E8735A',ox+18,'A'),('#8FB4E6',ox+46,'B'),('#F4A3B8',ox+74,'C')]):
                train.append(f'<rect x="{cx-12}" y="{22-(0 if i!=1 else 10)}" width="24" height="24" rx="3" fill="{c}" stroke="{OL}" stroke-width="2.2"/><text x="{cx}" y="{39-(0 if i!=1 else 10)}" text-anchor="middle" font-size="16" fill="#fff" style="font-family:Fredoka,sans-serif;font-weight:700">{ch}</text>')
        train.append(f'<circle cx="{ox+24}" cy="84" r="0"/>')
    # lokomotif
    train.append(f'<rect x="4" y="30" width="64" height="52" rx="6" fill="#8FB4E6" stroke="{OL}" stroke-width="2.4"/><rect x="-4" y="22" width="80" height="10" rx="3" fill="{OL}"/><rect x="14" y="38" width="22" height="20" rx="4" fill="#FFF3DA" stroke="{OL}" stroke-width="2"/>')
    train.append(f'<rect x="64" y="42" width="84" height="40" rx="14" fill="#E8735A" stroke="{OL}" stroke-width="2.4"/><rect x="118" y="18" width="18" height="26" rx="2" fill="{OL}"/><path d="M112 18H142L136 8H118Z" fill="{OL}"/><circle cx="92" cy="40" r="8" fill="#FFC857" stroke="{OL}" stroke-width="2"/>')
    train.append(f'<path d="M148 82L170 82L148 66Z" fill="#9DB1BC" stroke="{OL}" stroke-width="2.2" stroke-linejoin="round"/>')
    train.append(f'<circle cx="90" cy="58" r="3.4" fill="#fff"/><circle cx="110" cy="58" r="3.4" fill="#fff"/><circle cx="91" cy="58.4" r="1.7" fill="{OL}"/><circle cx="111" cy="58.4" r="1.7" fill="{OL}"/><path d="M93 68Q100 75 107 68" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/><circle cx="84" cy="66" r="3.8" fill="#F4A3B8" opacity=".8"/><circle cx="116" cy="66" r="3.8" fill="#F4A3B8" opacity=".8"/>')
    for x,r in [(-206,10),(-170,10),(-92,10),(-56,10),(32,15),(80,15),(128,13)]:
        train.append(wheel(x+ (0),84,r))
    smoke=''.join(G('<circle r="9" fill="#EAF0F3" stroke="#D3DEE3" stroke-width="2"/>',127,4,0,1,'a-sm',f'--d:{d}s') for d in (0,-1.5,-3))
    o.append(G(f'<g class="a-chug">{"".join(train)}</g>'+smoke,780,T-31,0,1.3))
    return dict(H=H,body=''.join(o),par='xMidYMax slice',lo='var(--bg-f3f7f6)',mt=-.34,mb=-.3)
