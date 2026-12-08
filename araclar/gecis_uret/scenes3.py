from scenes2 import *

# ---------------------------------------------------------------- S11  UYUYAN GÜNEŞ  (zemin -> lacivert)
def s11():
    H=190; o=[]
    for x,y,r,d in [(150,128,3,0),(330,150,2.2,-1.5),(520,120,2.6,-3),(930,126,2.4,-.8),(1090,150,3,-2.2),(1260,122,2.2,-3.4),(1380,146,2.6,-1.1),(640,148,1.8,-2.8)]:
        o.append(f'<g class="a-tw" style="--d:{d}s">{sparkle(x,y,r*3.6,"#fff")}</g>')
    zz=''.join(f'<text x="{x}" y="{y}" font-size="{sz}" fill="#fff" opacity=".9" style="font-family:Fredoka,sans-serif;font-weight:700">Z</text>' for x,y,sz in [(800,88,20),(822,66,26),(850,40,32)])
    sun=(f'<circle cx="720" cy="106" r="66" fill="#FFE7B0" opacity=".5"/><circle cx="720" cy="106" r="52" fill="#FFC857"/>'
         f'<path d="M698 100Q706 108 714 100M726 100Q734 108 742 100" fill="none" stroke="#7A4F00" stroke-width="3.6" stroke-linecap="round"/><path d="M712 114Q720 120 728 114" fill="none" stroke="#7A4F00" stroke-width="3" stroke-linecap="round"/>'
         f'<circle cx="690" cy="112" r="7" fill="#F4A3B8" opacity=".7"/><circle cx="750" cy="112" r="7" fill="#F4A3B8" opacity=".7"/>'
         f'<g transform="rotate(-24 722 62)"><path d="M672 64Q700 -2 786 24Q760 36 758 66Z" fill="#8E86C8"/><path d="M690 52Q724 22 770 28" fill="none" stroke="#fff" stroke-width="5" stroke-opacity=".5" stroke-linecap="round"/><rect x="668" y="58" width="98" height="14" rx="7" fill="#fff"/><circle cx="790" cy="26" r="9" fill="#fff"/></g>')
    o.append(G(sun,0,0,0,1,'a-bob','--d:-1s;transform-origin:50% 100%'))
    o.append(f'<g class="a-fl" style="--t:5s">{zz}</g>')
    # bulut yorgan
    rng=random.Random(11); circ=[]
    x=-30
    while x<1480:
        r=rng.choice([34,40,46,36]); circ.append((x,158-rng.randint(0,10),r)); x+=rng.randint(52,66)
    blanket=''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}"/>' for cx,cy,r in circ)+'<rect x="-40" y="150" width="1520" height="80"/>'
    stitch=''.join(f'<path d="M{cx-9} {cy-r*.35:.0f}l18 0M{cx} {cy-r*.35-9:.0f}l0 18" stroke="#fff" stroke-opacity=".45" stroke-width="2.2" stroke-linecap="round"/>' for cx,cy,r in circ[::2])
    o.append(f'<g fill="url(#gc-bl)">{blanket}</g>{stitch}')
    defs='<linearGradient id="gc-bl" gradientUnits="userSpaceOnUse" x1="0" y1="112" x2="0" y2="190"><stop offset="0" stop-color="#9B93D8"/><stop offset=".55" stop-color="#5C6BAA"/><stop offset="1" stop-color="#1F3A5F"/></linearGradient>'
    lo='linear-gradient(180deg,var(--bg-f3f7f6) 0%,#FCE9DD 26%,#F7C3A8 48%,#CE92A8 70%,#1F3A5F 100%)'
    return dict(H=H,body=''.join(o),defs=defs,par='xMidYMax slice',lo=lo,mt=-.38,mb=0)

# ---------------------------------------------------------------- S12  PİKNİK  (lacivert -> zemin)
def s12():
    H=196; o=[]; rng=random.Random(12)
    for x,y,s,d in [(230,48,1.15,0),(520,86,.8,-6),(1140,40,1.25,-3),(1330,92,.7,-8)]:
        o.append(G('<g fill="#fff" opacity=".92"><circle cx="-18" cy="5" r="11"/><circle cx="0" cy="-4" r="15"/><circle cx="19" cy="4" r="11"/><rect x="-18" y="3" width="37" height="13" rx="3"/></g>',x,y,0,s*1.15,'a-dr',f'--d:{d}s;--t:{15+abs(d)}s'))
    hill=lambda x:104+9*math.sin(2*math.pi*x/1440*2+.4)+5*math.sin(2*math.pi*x/1440*5)
    pts=[(x,hill(x)) for x in range(-10,1451,10)]
    o.append('<path class="zm" d="M-10 210V'+f'{pts[0][1]:.1f}'+''.join(f'L{x} {y:.1f}' for x,y in pts)+'V210Z"/>')
    n0=len(o)
    # örtü
    o.append(f'<path d="M520 128Q720 118 930 128L1000 156Q720 170 450 156Z" fill="url(#gc-ging)" stroke="#C95A44" stroke-width="2" stroke-linejoin="round"/>')
    # sepet
    o.append(f'<g transform="translate(600 128)"><path d="M-28 -34Q0 -64 28 -34" fill="none" stroke="#B97F3C" stroke-width="5" stroke-linecap="round"/><path d="M-34 -34H34L28 0H-28Z" fill="#E3A95C" stroke="#9C6A2C" stroke-width="2.4" stroke-linejoin="round"/><path d="M-32 -22H32M-30 -11H30" stroke="#B97F3C" stroke-width="2"/><path d="M-30 -34L-10 -46L10 -34Z" fill="#fff" stroke="#D3C7B5" stroke-width="1.6" stroke-linejoin="round"/><path d="M-20 -34L0 -50L20 -34" fill="#E8735A" opacity=".9"/></g>')
    # karpuz dilimi
    o.append(f'<g transform="translate(722 128)"><path d="M-34 -2A34 34 0 0 0 34 -2Z" fill="#E8453C" transform="rotate(180) translate(0 2)"/><path d="M-34 -30A34 34 0 0 1 34 -30Z" fill="none"/></g>')
    o.append(f'<g transform="translate(724 126)"><path d="M-36 -30H36A36 36 0 0 1 -36 -30Z" fill="#4FA38C" transform="translate(0 0)"/><path d="M-31 -30H31A31 31 0 0 1 -31 -30Z" fill="#E8453C"/><path d="M-31 -30H31" stroke="#fff" stroke-width="1.6" opacity=".5"/><g fill="{OL}"><ellipse cx="-14" cy="-18" rx="2.2" ry="3.4"/><ellipse cx="0" cy="-12" rx="2.2" ry="3.4"/><ellipse cx="14" cy="-18" rx="2.2" ry="3.4"/></g></g>')
    # elma
    o.append(f'<g transform="translate(822 112)"><circle r="14" fill="#E8453C" stroke="#B3302A" stroke-width="2"/><ellipse cx="-5" cy="-5" rx="3.4" ry="5" fill="#fff" opacity=".45"/><path d="M0 -13Q-2 -20 3 -22" fill="none" stroke="#7A4F00" stroke-width="2.4" stroke-linecap="round"/><path d="M3 -18Q12 -26 18 -19Q10 -14 3 -18Z" fill="#4FA38C"/></g>')
    # çilekler
    for x,s in [(878,1),(912,.85)]:
        o.append(f'<g transform="translate({x} 118) scale({s})"><path d="M0 14C-14 6 -15 -9 -8 -12Q0 -16 8 -12C15 -9 14 6 0 14Z" fill="#E8453C" stroke="#B3302A" stroke-width="1.8"/><path d="M-7 -12L0 -19L7 -12L3 -9H-3Z" fill="#4FA38C"/><g fill="#FFE7A0"><circle cx="-4" cy="-3" r="1.2"/><circle cx="4" cy="-2" r="1.2"/><circle cx="0" cy="4" r="1.2"/><circle cx="-3" cy="9" r="1"/><circle cx="4" cy="8" r="1"/></g></g>')
    # muz
    o.append(f'<g transform="translate(512 126) rotate(-12)"><path d="M-30 -12Q0 18 30 -14Q36 -14 32 -8Q6 30 -32 -6Z" fill="#FFD25A" stroke="#B88A1C" stroke-width="2.2" stroke-linejoin="round"/><path d="M-32 -6Q-34 -12 -30 -12" fill="none" stroke="#7A4F00" stroke-width="3" stroke-linecap="round"/></g>')
    o[n0:]=['<g transform="translate(720 160) scale(1.45) translate(-720 -144)">'+''.join(o[n0:])+'</g>']
    # arı
    bee=(f'<ellipse cx="-4" cy="-9" rx="9" ry="6" fill="#fff" opacity=".85" class="a-flap" style="transform-origin:0 100%"/><ellipse cx="6" cy="-9" rx="9" ry="6" fill="#fff" opacity=".85" class="a-flap" style="transform-origin:100% 100%"/><ellipse rx="14" ry="10" fill="#FFC857" stroke="{OL}" stroke-width="2"/><path d="M-3 -9V9M5 -9V9" stroke="{OL}" stroke-width="4"/><circle cx="-10" cy="-2" r="1.8" fill="{OL}"/><path d="M14 0L20 2" stroke="{OL}" stroke-width="2" stroke-linecap="round"/>')
    o.append(f'<path d="M1010 112C1030 78 1070 100 1050 70S1010 50 1060 48" fill="none" stroke="#fff" stroke-width="2.2" stroke-dasharray="2 7" stroke-linecap="round" opacity=".8"/>')
    o.append(G(bee,1068,52,6,1.15,'a-fl','--t:3.6s'))
    # çiçekler
    for x,c in [(210,'#F4A3B8'),(300,'#FFC857'),(380,'#fff'),(1090,'#F4A3B8'),(1180,'#fff'),(1290,'#FFC857')]:
        by=hill(x)+6; h=rng.randint(18,30)
        pet=''.join(f'<circle cx="{5.4*math.cos(math.radians(a)):.1f}" cy="{5.4*math.sin(math.radians(a)):.1f}" r="4.2" fill="{c}" stroke="#E3C9D0" stroke-width=".8"/>' for a in range(-90,270,72))
        o.append(f'<path d="M{x} {by}V{by-h}" stroke="#3C8A78" stroke-width="2.6" stroke-linecap="round"/>'+G(pet+'<circle r="3.2" fill="#FFC857"/>',x,by-h))
    defs='<pattern id="gc-ging" width="24" height="24" patternUnits="userSpaceOnUse"><rect width="24" height="24" fill="#fff"/><rect width="12" height="24" fill="#E8735A" opacity=".55"/><rect width="24" height="12" fill="#E8735A" opacity=".55"/></pattern>'
    lo='linear-gradient(180deg,#1F3A5F 0%,#45709F 34%,#8DBBDF 64%,#D8E9F6 100%)'
    return dict(H=H,body=''.join(o),defs=defs,par='xMidYMax slice',lo=lo,mt=-.2,mb=0)

# ---------------------------------------------------------------- S13  ALFABE BLOKLARI
def s13():
    H=112; o=[]
    def block(x,y,s,c,ch,rot=0,tc='#fff',d=None):
        top=mix(c,'#fff',.35); side=mix(c,'#000',.2)
        inner=(f'<polygon points="{P((s,0),(s+11,-11),(s+11,s-11),(s,s))}" fill="{side}"/><polygon points="{P((0,0),(11,-11),(s+11,-11),(s,0))}" fill="{top}"/>'
               f'<rect width="{s}" height="{s}" rx="3" fill="{c}"/><rect x="3" y="3" width="{s-6}" height="{s-6}" rx="2" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1.6"/>'
               f'<text x="{s/2}" y="{s*.7:.1f}" text-anchor="middle" font-size="{s*.62:.0f}" fill="{tc}" style="font-family:Fredoka,sans-serif;font-weight:700">{ch}</text>')
        return G(inner,x,y,rot,1,'a-pop' if d is not None else '',f'--d:{d}s' if d is not None else '')
    b=52; y0=H-4-b
    for x,c,ch,tc in [(586,'#E8735A','S','#fff'),(642,'#6FB1E0','O','#fff'),(698,'#FFC857','R',OL),(754,'#4FA38C','U','#fff')]:
        o.append(block(x,y0,b,c,ch,0,tc))
    o.append(block(618,y0-b-1,b,'#F4A3B8','?',-6,'#fff',-.5))
    o.append(block(724,y0-b-1,b,'#A99BE0','!',7,'#fff',-1.6))
    # ördek
    duck=(f'<ellipse cx="0" cy="12" rx="26" ry="17" fill="#FFD25A" stroke="{OL}" stroke-width="2.4"/><path d="M-26 8Q-34 -2 -28 -8Q-24 2 -18 4Z" fill="#FFD25A" stroke="{OL}" stroke-width="2.2" stroke-linejoin="round"/><circle cx="14" cy="-8" r="13" fill="#FFD25A" stroke="{OL}" stroke-width="2.4"/><path d="M24 -6Q36 -5 33 0Q28 3 23 1Z" fill="#F29B4B" stroke="{OL}" stroke-width="2" stroke-linejoin="round"/><circle cx="16" cy="-11" r="2.2" fill="{OL}"/><ellipse cx="-2" cy="14" rx="11" ry="7" fill="#F2B83A"/><circle cx="8" cy="-2" r="3.4" fill="#F4A3B8" opacity=".7"/>')
    o.append(G(duck,872,y0-b*.5-10,0,.78,'a-bob','--d:-.5s'))
    # top
    ball=f'<circle r="21" fill="#fff" stroke="{OL}" stroke-width="2.4"/><path d="M-21 0A21 21 0 0 1 0 -21V0Z" fill="#E8735A"/><path d="M21 0A21 21 0 0 1 0 21V0Z" fill="#6FB1E0"/><path d="M0 -21A21 21 0 0 1 21 0H0Z" fill="#FFC857"/><path d="M0 21A21 21 0 0 1 -21 0H0Z" fill="#7CC9B2"/><circle r="21" fill="none" stroke="{OL}" stroke-width="2.4"/><ellipse cx="-8" cy="-9" rx="4" ry="6" fill="#fff" opacity=".5"/>'
    o.append(G(f'<g class="a-spin" style="animation-duration:9s">{ball}</g>',510,H-27,0,1))
    o.append(block(412,H-4-40,40,'#7CC9B2','A',-14,'#fff'))
    o.append(block(960,H-4-40,40,'#F29B4B','B',10,'#fff'))
    return dict(H=H,body=''.join(o),par='xMidYMax slice',lo=None,mt=.42,mb=-.5,cb=12)

# ---------------------------------------------------------------- S14  ÇAYIR  (zemin -> beyaz)
def s14():
    H=156; o=[]; rng=random.Random(14)
    def grass(base,hmin,hmax,cls=None,fill=None,step=15):
        d=f'M-20 {H+10}L-20 {base}'; x=-20
        while x<1460:
            h=rng.uniform(hmin,hmax); lean=rng.uniform(-5,8)
            d+=f'L{x+step/2+lean:.1f} {base-h:.1f}L{x+step} {base}'; x+=step
        d+=f'L{x} {H+10}Z'
        return f'<path d="{d}" '+(f'class="{cls}"' if cls else f'fill="{fill}"')+'/>'
    o.append(grass(112,16,44,'gr1',None,13))
    # çiçekler (arka çimenin içinden)
    kinds=['daisy','tulip','cosmos','butter']
    xs=[70,150,250,330,430,520,600,700,790,880,960,1070,1150,1240,1330,1410]
    for i,x in enumerate(xs):
        k=kinds[i%4]; h=rng.randint(46,84); by=122; hx=x+rng.randint(-8,8); hy=by-h
        stem=f'<path d="M{x} {by}Q{x+(hx-x)*.2:.0f} {by-h*.5:.0f} {hx} {hy}" fill="none" stroke="#3C8A78" stroke-width="3" stroke-linecap="round"/><path d="M{x+(hx-x)*.3:.0f} {by-h*.35:.0f}q14 -6 18 -18q-14 2 -18 18Z" fill="#4FA38C"/>'
        if k=='daisy':
            head=''.join(f'<ellipse cx="0" cy="-9" rx="3.8" ry="8" transform="rotate({a})" fill="#fff" stroke="#D9E4E0" stroke-width="1.2"/>' for a in range(0,360,45))+'<circle r="5.4" fill="#FFC857"/>'
        elif k=='tulip':
            head='<path d="M-9 -2C-11 -14 -5 -20 0 -24C5 -20 11 -14 9 -2C5 3 -5 3 -9 -2Z" fill="#E8735A"/><path d="M-3 -4C-4 -12 -1 -18 0 -22C1 -18 4 -12 3 -4Z" fill="#F29B4B"/>'
        elif k=='cosmos':
            head=''.join(f'<ellipse cx="0" cy="-9" rx="5.4" ry="8.6" transform="rotate({a})" fill="#F4A3B8"/>' for a in range(0,360,45))+'<circle r="3.6" fill="#FFC857"/>'
        else:
            head=''.join(f'<circle cx="{7*math.cos(math.radians(a)):.1f}" cy="{7*math.sin(math.radians(a)):.1f}" r="5" fill="#FFD25A"/>' for a in range(-90,270,72))+'<circle r="4" fill="#F29B4B"/>'
        o.append(stem+G(head,hx,hy,0,1,'a-bob',f'--d:-{rng.uniform(0,4):.1f}s'))
    o.append(grass(132,12,32,'wh',None,13))
    # salyangoz
    sn=(f'<path d="M-34 14Q-30 4 -14 6L16 6Q30 6 36 14Q40 20 30 20H-30Q-36 20 -34 14Z" fill="#E6D3B8" stroke="#B89B72" stroke-width="2"/>'
        f'<circle cx="-4" cy="-4" r="19" fill="#F0A860" stroke="#B87333" stroke-width="2.4"/><path d="M-4 -4m0 0a3 3 0 0 1 6 0a8 8 0 0 1 -16 0a13 13 0 0 1 26 0" fill="none" stroke="#B87333" stroke-width="2.2" stroke-linecap="round"/>'
        f'<path d="M30 10L34 -6M38 12L46 -2" stroke="#B89B72" stroke-width="2.4" stroke-linecap="round"/><circle cx="34" cy="-7" r="3" fill="#fff" stroke="#B89B72" stroke-width="1.4"/><circle cx="46" cy="-3" r="3" fill="#fff" stroke="#B89B72" stroke-width="1.4"/><circle cx="35" cy="-7" r="1.3" fill="{OL}"/><circle cx="47" cy="-3" r="1.3" fill="{OL}"/><path d="M36 14Q41 18 45 13" fill="none" stroke="#8C7550" stroke-width="1.8" stroke-linecap="round"/>')
    o.append(G(sn,1030,119,0,1.0,'a-cr','--t:12s'))
    # kelebekler
    def bf(x,y,s,c,d):
        wings=(f'<g class="a-flap" style="transform-origin:50% 50%;--d:{d}s"><ellipse cx="-12" cy="-6" rx="13" ry="11" transform="rotate(-20 -12 -6)" fill="{c}"/><ellipse cx="12" cy="-6" rx="13" ry="11" transform="rotate(20 12 -6)" fill="{c}"/><ellipse cx="-9" cy="9" rx="8" ry="7" fill="{mix(c,"#fff",.25)}"/><ellipse cx="9" cy="9" rx="8" ry="7" fill="{mix(c,"#fff",.25)}"/><circle cx="-12" cy="-6" r="3.4" fill="#fff" opacity=".6"/><circle cx="12" cy="-6" r="3.4" fill="#fff" opacity=".6"/></g>'
               f'<rect x="-2" y="-9" width="4" height="22" rx="2" fill="{OL}"/><path d="M-1 -9Q-6 -17 -9 -18M1 -9Q6 -17 9 -18" fill="none" stroke="{OL}" stroke-width="1.6" stroke-linecap="round"/>')
        return G(wings,x,y,0,s,'a-fl',f'--d:{d}s;--t:{5+abs(d)%3}s')
    o.append(bf(380,36,1.1,'#F4A3B8',-1))
    o.append(bf(1170,30,1.0,'#6FB1E0',-2.4))
    o.append(bf(780,48,.8,'#FFC857',-3.1))
    return dict(H=H,body=''.join(o),par='xMidYMax slice',lo='var(--bg-f3f7f6)',mt=-.4,mb=0)

# ---------------------------------------------------------------- S15  MAHALLE ve ÇATIDAKİ KEDİ  (beyaz -> koyu yeşil)
def s15():
    H=146; o=[]; rng=random.Random(15)
    FT='#17302A'; base=H
    houses=[]; x=-20
    while x<1460:
        w=rng.randint(72,124); h=rng.randint(46,92); rf=rng.randint(26,44); ch=rng.random()<.45
        houses.append((x,w,h,rf,ch)); x+=w+rng.randint(0,6)
    # kedinin oturacağı ev: x~880 yakını
    fl=[]; smokes=[]; sil=[]
    cat_at=None
    for i,(x,w,h,rf,ch) in enumerate(houses):
        top=base-h
        sil.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h+10}"/><path d="M{x-6} {top+1}L{x+w/2} {top-rf}L{x+w+6} {top+1}Z"/>')
        if ch:
            cx=x+w*.7; sil.append(f'<rect x="{cx-5}" y="{top-rf*.7-6}" width="11" height="{rf*.7+8}"/>')
            smokes.append((cx+.5,top-rf*.7-6,rng.uniform(0,4)))
        nwx=max(1,int(w//34))
        for j in range(nwx):
            wx=x+10+j*(w-20)/nwx+((w-20)/nwx-12)/2
            for wy in range(int(top+10),int(base-14),26):
                if rng.random()<.5:
                    fl.append(f'<rect class="a-fx" style="--d:-{rng.uniform(0,6):.1f}s;--t:{rng.uniform(3,7):.1f}s" x="{wx:.0f}" y="{wy}" width="12" height="15" rx="2.4" fill="#FFD27A"/>')
        if cat_at is None and x>840: cat_at=(x+w/2,top-rf+6)
    o.append(f'<g fill="{FT}">{"".join(sil)}<rect x="-10" y="{base-18}" width="1460" height="40"/></g>')
    o.append(''.join(fl))
    for cx,cy,d in smokes:
        o.append(G('<circle r="8" fill="#DCE9E3" opacity=".9"/>',cx,cy,0,1,'a-sm',f'--d:{d}s'))
    cx,cy=cat_at
    cat=(f'<ellipse cx="0" cy="-12" rx="17" ry="20" fill="{FT}"/><circle cx="0" cy="-38" r="13" fill="{FT}"/><path d="M-12 -45L-9 -58L-2 -48ZM12 -45L9 -58L2 -48Z" fill="{FT}"/>'
         f'<path d="M14 -2C34 -2 40 -18 30 -30" fill="none" stroke="{FT}" stroke-width="7" stroke-linecap="round"/>'
         f'<g class="a-tw" style="--t:4s"><ellipse cx="-5" cy="-39" rx="2.6" ry="3.6" fill="#FFD27A"/><ellipse cx="5" cy="-39" rx="2.6" ry="3.6" fill="#FFD27A"/></g>')
    o.append(G(cat,cx,cy,0,1.05))
    return dict(H=H,body=''.join(o),par='xMidYMax slice',lo='var(--bg-ffffff)',mt=-.4,mb=0)

ALL=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14,s15]
