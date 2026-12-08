"""Ana sayfa dışındaki sayfalar için sahneler.
hikaye.html: h1..h8 (tam ekran sahneler arasındaki bantlar; tema yok, renkler doğrudan yazılı)
randevu.html: r1 (üst bayrak dizisi), r2 (alt tepeler ve sıcak hava balonları; tema değişkenlerine uyar)"""
import math, random
from scenes1 import *

def cloud(x,y,s=1,fill='#fff',op=.95,d=0,t=16,cls=None):
    ca=f' class="{cls}"' if cls else f' fill="{fill}"'
    inner=f'<g{ca} opacity="{op}"><circle cx="-20" cy="6" r="12"/><circle cx="0" cy="-5" r="17"/><circle cx="21" cy="5" r="12"/><rect x="-20" y="4" width="42" height="14" rx="3"/></g>'
    return G(inner,x,y,0,s,'a-dr',f'--d:{d}s;--t:{t}s')

# ================================================================ HİKÂYE 1 · GÖKKUŞAĞI  (hero -> bir gün)
def h1():
    H=170; o=[]
    cols=['#E8795A','#F2A93B','#F7D774','#8DB580','#7EC3E6','#6F8FD6','#9B8BC4']
    def rainbow(cx,r0,sw):
        base=H+14; s=''
        for i,c in enumerate(cols):
            r=r0-i*sw
            s+=f'<path d="M{cx-r} {base}A{r} {r} 0 0 1 {cx+r} {base}" fill="none" stroke="{c}" stroke-width="{sw+.8:.1f}"/>'
        return s
    for x,y,s,d in [(110,44,.9,0),(430,100,.7,-5),(1000,40,.8,-9),(560,108,.6,-3),(1290,50,1.0,-7),(1400,108,.7,-11)]:
        o.append(cloud(x,y,s,'#fff',.85,d,18+abs(d)))
    # küçük güneş (bulutun arkasında)
    o.append(G('<circle r="24" fill="#F7D774"/><circle r="34" fill="#F7D774" opacity=".25"/>'+''.join(f'<path d="M{34*math.cos(math.radians(a)):.1f} {34*math.sin(math.radians(a)):.1f}L{44*math.cos(math.radians(a)):.1f} {44*math.sin(math.radians(a)):.1f}" stroke="#F7D774" stroke-width="3.5" stroke-linecap="round"/>' for a in range(0,360,45)),250,82,0,1,'a-spin','--d:0s'))
    o.append(cloud(262,104,1.1,'#fff',1,-2,15))
    o.append(rainbow(720,165,13)); o.append(rainbow(1150,118,9.5))
    for cx,r0,sw,sc in [(720,165,13,1.3),(1150,118,9.5,1.0)]:
        mid=(r0+(r0-6*sw))/2
        for sx in (-1,1):
            o.append(cloud(cx+sx*mid,H-6,sc,'#fff',1,sx*-1.5,13))
    for x,y,s,d in [(520,62,1,0),(566,44,.8,-.2),(960,54,.9,-.1),(1330,90,.8,-.3)]:
        o.append(G(f'<path d="M-9 0Q-4.5 -7 0 0Q4.5 -7 9 0" fill="none" stroke="{OL}" stroke-width="2.2" stroke-linecap="round"/>',x,y,0,s,'a-flap',f'--d:{d}s'))
    for x,y,r,d in [(430,60,7,0),(640,38,6,-1.2),(850,92,8,-2),(1010,104,7,-.6),(1370,64,6,-2.4)]:
        o.append(G(sparkle(0,0,r,'#fff'),x,y,0,1,'a-tw',f'--d:{d}s;--t:3s'))
    return dict(H=H,body=''.join(o),par='xMidYMax slice',lo='linear-gradient(180deg,rgba(207,232,245,0) 0,#CFE8F5 70px),radial-gradient(120% 80svh at 50% 10svh,#BFE3F3 0%,#DCEFF8 60%)',mt=0,mb=0,cb=30)

# ================================================================ HİKÂYE 2 · BOYA DAMLALARI  (bir gün -> atölyeler)
def h2():
    H=190; rng=random.Random(102); o=[]
    pal=['#E8795A','#F2C14E','#7EC3E6','#9B8BC4','#E58C9A','#2F6F62','#F2A93B','#6F8FD6']
    def drip(x,w,ln,c):
        b=w*.5
        return (f'<g fill="{c}"><path d="M{x-w*1.7:.1f} 0H{x+w*1.7:.1f}C{x+w*1.0:.1f} 26 {x+b:.1f} 40 {x+b:.1f} 66V{ln}H{x-b:.1f}V66C{x-b:.1f} 40 {x-w*1.0:.1f} 26 {x-w*1.7:.1f} 0Z"/>'
                f'<circle cx="{x}" cy="{ln}" r="{w*.86:.1f}"/></g>'
                f'<ellipse cx="{x-w*.3:.1f}" cy="{ln-w*.15:.1f}" rx="{w*.17:.1f}" ry="{w*.28:.1f}" fill="#fff" opacity=".5"/>')
    x=40; i=0
    while x<1430:
        c=pal[i%len(pal)]; i+=1
        w=rng.choice([14,17,21]); ln=rng.randint(84,150)
        o.append(drip(x,w,ln,c)); x+=rng.randint(52,92)
        if rng.random()<.65:
            c2=pal[(i*3)%len(pal)]; w2=rng.choice([10,12]); ln2=rng.randint(72,92); i+=1
            o.append(drip(x,w2,ln2,c2)); x+=rng.randint(44,70)
    for k in range(34):
        px=rng.uniform(16,1424); py=rng.uniform(80,180); r=rng.choice([2,2.6,3.4,4.4]); c=pal[rng.randrange(len(pal))]
        o.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{r}" fill="{c}" opacity=".85"/>')
    for px,py,r,d in [(220,170,9,0),(640,176,8,-1.4),(1010,168,10,-2.6),(1300,174,8,-.8)]:
        o.append(G(sparkle(0,0,r,'#F2C14E'),px,py,0,1,'a-tw',f'--d:{d}s;--t:3.2s'))
    return dict(H=H,body=''.join(o),par='xMidYMin slice',lo='#FFF6E8',mt=0,mb=0)

# ================================================================ HİKÂYE 3 · KULE SİLÜETİ  (atölyeler -> Konuşan Kule)
def h3():
    H=170; rng=random.Random(103); o=[]
    pal=['#2F6F62','#F2A93B','#E8795A','#1F3A5F','#D9B98C','#9B8BC4']
    xs=[70,215,380,545,720,900,1065,1230,1385]; ns=[3,5,4,7,5,6,3,5,4]
    bw,bh=74,21; tops={}; pb=H-9
    for k,(x,n) in enumerate(zip(xs,ns)):
        for j in range(n):
            c=pal[(k*2+j*3+rng.randint(0,1))%len(pal)]
            ox=rng.choice([-26,24]) if (0<j<n-1 and rng.random()<.14) else rng.uniform(-4,4)
            y=pb-(j+1)*(bh+2)
            bx=x-bw/2+ox
            o.append(f'<rect x="{bx:.1f}" y="{y:.1f}" width="{bw}" height="{bh}" rx="4" fill="{c}"/><rect x="{bx:.1f}" y="{y:.1f}" width="{bw}" height="5" rx="3" fill="#fff" opacity=".28"/><rect x="{bx:.1f}" y="{y+bh-5:.1f}" width="{bw}" height="5" rx="2" fill="#000" opacity=".12"/>')
        tops[k]=pb-n*(bh+2)
    # en yüksek kulenin tepesinde bayrak
    fx=545; fy=tops[3]
    o.append(f'<path d="M{fx} {fy}V{fy-30}" stroke="{OL}" stroke-width="2.4" stroke-linecap="round"/>'+G('<path d="M0 0L28 8L0 16Z" fill="#E8795A"/>',fx,fy-30,0,1,'a-flag','--d:0s'))
    # tepede düşmek üzere duran blok
    o.append(G(f'<rect x="-37" y="-10" width="74" height="21" rx="4" fill="#F2A93B"/><rect x="-37" y="-10" width="74" height="5" rx="3" fill="#fff" opacity=".28"/>',900,tops[4]-30,-9,1,'a-jump','--d:-.6s'))
    # soru işareti balonu
    o.append(G(f'<path d="M-17 -14H17A8 8 0 0 1 25 -6V8A8 8 0 0 1 17 16H-2L-12 26L-10 16H-17A8 8 0 0 1 -25 8V-6A8 8 0 0 1 -17 -14Z" fill="#7EC3E6"/><text x="0" y="8" text-anchor="middle" font-family="Fredoka,sans-serif" font-weight="700" font-size="22" fill="#fff">?</text>',1065,tops[6]-34,-6,1,'a-pop','--d:-1s'))
    o.append(f'<rect x="-10" y="{pb}" width="1460" height="9" fill="#D9B98C"/><rect x="-10" y="{pb}" width="1460" height="3" fill="#fff" opacity=".35"/>')
    return dict(H=H,body=''.join(o),par='xMidYMax slice',lo='linear-gradient(180deg,#FFF6E8 0,#FBEFE4 100%)',mt=0,mb=0)

# ================================================================ HİKÂYE 4 · KÂĞIT UÇAKLAR  (Konuşan Kule -> Masal'ın farkı)
def h4():
    H=150; o=[]
    def plane(c1,c2,st):
        return (f'<polygon points="60,0 -52,-24 -14,6" fill="{c1}" stroke="{st}" stroke-width="1.6" stroke-linejoin="round"/>'
                f'<polygon points="60,0 -14,6 -34,26" fill="{c2}" stroke="{st}" stroke-width="1.6" stroke-linejoin="round"/>'
                f'<path d="M60 0L-14 6" stroke="{st}" stroke-width="1.8" stroke-linecap="round"/>')
    trail=lambda x,y:f'<path d="M{x-300} {y+46}C{x-240} {y-14} {x-150} {y+70} {x-84} {y+8}" fill="none" stroke="#8FA9BA" stroke-width="2.8" stroke-dasharray="1 9" stroke-linecap="round"/>'
    for x,y,rot,s,d,c1,c2,st in [(330,60,-6,1.05,0,'#F4A58E','#E8795A','#C95F46'),(820,50,5,.9,-3,'#A9D8EF','#7EC3E6','#4F9CC4'),(1230,86,-12,1.15,-6,'#F8DB8A','#F2C14E','#C99A2E')]:
        o.append(trail(x,y))
        o.append(G(plane(c1,c2,st),x,y,rot,s,'a-dr',f'--d:{d}s;--t:{10+abs(d)}s'))
    o.append(G('<rect x="-30" y="-21" width="60" height="42" rx="5" fill="#FBDDE3" stroke="#E8795A" stroke-width="1.8"/><path d="M-30 -21L0 4L30 -21" fill="#F7C5CF" stroke="#E8795A" stroke-width="1.8" stroke-linejoin="round"/>'+heart(0,6,.34,'#E8795A'),620,98,-5,1,'a-bob','--d:-.8s'))
    for x,y,s,c,d in [(160,70,.5,'#E58C9A',0),(520,44,.38,'#E8795A',-1.6),(960,96,.45,'#E58C9A',-3),(1370,50,.4,'#E8795A',-2.2)]:
        o.append(G(heart(0,0,s,c),x,y,0,1,'a-fl',f'--d:{d}s;--t:4.6s'))
    for x,y,r,d in [(250,112,6,0),(700,38,7,-1.1),(1100,60,6,-2.2),(1420,118,6,-.5)]:
        o.append(G(sparkle(0,0,r,'#F2C14E'),x,y,0,1,'a-tw',f'--d:{d}s;--t:3s'))
    return dict(H=H,body=''.join(o),par='xMidYMax slice',lo='linear-gradient(180deg,#FCF2E8 0,#EEF5F2 100%)',mt=0,mb=0)

# ================================================================ HİKÂYE 5 · SÜRPRİZ TOPLARI  (Masal'ın farkı -> Sürpriz çarkı)
def h5():
    H=150; rng=random.Random(105); o=[]
    pal=['#E8795A','#F2C14E','#7EC3E6','#9B8BC4','#E58C9A','#2F6F62','#F2A93B','#6F8FD6']
    def ball(x,y,r,c,two=False):
        s=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/>'
        if two: s+=f'<path d="M{x-r:.1f} {y:.1f}A{r} {r} 0 0 0 {x+r:.1f} {y:.1f}Z" fill="{mix(c,'#fff',.62)}"/><rect x="{x-r:.1f}" y="{y-1.2:.1f}" width="{2*r}" height="2.4" fill="{mix(c,"#000",.2)}"/>'
        s+=f'<ellipse cx="{x-r*.38:.1f}" cy="{y-r*.42:.1f}" rx="{r*.26:.1f}" ry="{r*.16:.1f}" fill="#fff" opacity=".65" transform="rotate(-30 {x-r*.38:.1f} {y-r*.42:.1f})"/>'
        return s
    mound=lambda x:30+62*(.5+.5*math.sin(x/230+.8))
    r0=21
    for row in range(4):
        y=H-r0-row*33
        x=-10+(row%2)*20
        while x<1460:
            if row*33<=mound(x):
                o.append(ball(x+rng.uniform(-2,2),y+rng.uniform(-1.5,1.5),r0+rng.choice([0,1,-1]),pal[rng.randrange(len(pal))],rng.random()<.34))
            x+=40
    for x,y,c,d in [(300,60,'#E8795A',0),(760,40,'#7EC3E6',-1.1),(1150,70,'#F2C14E',-2.1)]:
        o.append(G(ball(0,0,17,c,True),x,y,0,1,'a-jump',f'--d:{d}s'))
    for k in range(30):
        px=rng.uniform(20,1420); py=rng.uniform(12,96); c=pal[rng.randrange(len(pal))]; rot=rng.randint(0,180)
        o.append(G(f'<rect x="-5" y="-2.2" width="10" height="4.4" rx="1.4" fill="{c}"/>',px,py,rot,1,'a-fl',f'--d:{-rng.uniform(0,5):.1f}s;--t:{rng.uniform(3,6):.1f}s'))
    return dict(H=H,body=''.join(o),par='xMidYMax slice',lo='linear-gradient(180deg,#EEF5F2 0,#F1EFEF 100%)',mt=0,mb=0)

# ================================================================ HİKÂYE 6 · AYICIK  (Sürpriz çarkı -> bireysel terapi)
def bear():
    BR='#D2995E'; BL='#EDCB9A'
    s=(f'<ellipse cx="-26" cy="-10" rx="19" ry="13" fill="{BR}"/><ellipse cx="26" cy="-10" rx="19" ry="13" fill="{BR}"/>'
       f'<ellipse cx="-30" cy="-9" rx="9" ry="6.5" fill="{BL}"/><ellipse cx="30" cy="-9" rx="9" ry="6.5" fill="{BL}"/>'
       f'<ellipse cx="0" cy="-38" rx="35" ry="38" fill="{BR}"/><ellipse cx="0" cy="-34" rx="21" ry="25" fill="{BL}"/>'
       f'<ellipse cx="-36" cy="-44" rx="10" ry="19" fill="{BR}" transform="rotate(18 -36 -44)"/>'
       f'<ellipse cx="38" cy="-58" rx="10" ry="19" fill="{BR}" transform="rotate(-48 38 -58)"/>'
       f'<circle cx="-23" cy="-110" r="11" fill="{BR}"/><circle cx="-23" cy="-110" r="6" fill="{BL}"/><circle cx="23" cy="-110" r="11" fill="{BR}"/><circle cx="23" cy="-110" r="6" fill="{BL}"/>'
       f'<circle cx="0" cy="-88" r="31" fill="{BR}"/><ellipse cx="0" cy="-80" rx="14" ry="11" fill="{BL}"/><ellipse cx="0" cy="-85" rx="5" ry="3.6" fill="{OL}"/>'
       f'<path d="M0 -81V-77M-6 -74Q0 -70 6 -74" stroke="{OL}" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
       f'<circle cx="-12" cy="-95" r="3.2" fill="{OL}"/><circle cx="12" cy="-95" r="3.2" fill="{OL}"/><circle cx="-11" cy="-96" r="1" fill="#fff"/><circle cx="13" cy="-96" r="1" fill="#fff"/>'
       f'<circle cx="-20" cy="-82" r="4.5" fill="#E58C9A" opacity=".5"/><circle cx="20" cy="-82" r="4.5" fill="#E58C9A" opacity=".5"/>'
       f'<path d="M0 -57L-13 -64V-50Z M0 -57L13 -64V-50Z" fill="#E8795A"/><circle cx="0" cy="-57" r="3.6" fill="#C85A40"/>')
    return s
def h6():
    H=170; o=[]
    for x,y,s,c,d in [(150,70,.6,'#E58C9A',0),(380,40,.45,'#E8795A',-1.6),(1000,56,.55,'#E58C9A',-3),(1250,90,.5,'#E8795A',-2),(1390,44,.4,'#E58C9A',-4)]:
        o.append(G(heart(0,0,s,c),x,y,0,1,'a-fl',f'--d:{d}s;--t:5s'))
    for x,y,r,d in [(270,104,7,0),(560,50,6,-1.2),(1130,38,7,-2.1),(1330,120,6,-.6)]:
        o.append(G(sparkle(0,0,r,'#fff'),x,y,0,1,'a-tw',f'--d:{d}s;--t:3s'))
    # kitaplar
    bk=''
    for k,(w,c) in enumerate([(78,'#2F6F62'),(66,'#F2C14E'),(72,'#E8795A')]):
        bk+=f'<rect x="{-w/2}" y="{-(k+1)*19}" width="{w}" height="18" rx="3" fill="{c}"/><rect x="{-w/2+6}" y="{-(k+1)*19+7}" width="{w-12}" height="3" rx="1.5" fill="#fff" opacity=".6"/>'
    o.append(G(bk,520,H,0,1))
    # plaj topu
    o.append(G('<circle r="23" fill="#fff"/><path d="M0 0L23 0A23 23 0 0 0 11.5 -19.9Z" fill="#E8795A"/><path d="M0 0L-11.5 -19.9A23 23 0 0 1 11.5 -19.9Z" fill="#F2C14E"/><path d="M0 0L-23 0A23 23 0 0 1 -11.5 -19.9Z" fill="#7EC3E6"/><path d="M0 0L-11.5 19.9A23 23 0 0 1 -23 0Z" fill="#E8795A"/><path d="M0 0L11.5 19.9A23 23 0 0 1 -11.5 19.9Z" fill="#F2C14E"/><path d="M0 0L23 0A23 23 0 0 1 11.5 19.9Z" fill="#7EC3E6"/><circle r="3" fill="#fff"/>',930,H-23,0,1))
    # minder + ayıcık
    o.append(f'<ellipse cx="720" cy="{H-14}" rx="74" ry="13" fill="#B7A8E0"/><ellipse cx="720" cy="{H-20}" rx="74" ry="11" fill="#CDBFF0"/>')
    o.append(G(bear(),720,H-20,0,1.05))
    o.append(G(f'<path d="M0 0C7 -6 12 -14 15 -24" fill="none" stroke="{OL}" stroke-width="1.6" stroke-opacity=".6"/>'+heart(16,-37,.95,'#E8795A'),775,H-91,0,1,'a-bob','--d:-.5s;--t:3.8s'))
    return dict(H=H,body=''.join(o),par='xMidYMax slice',lo='linear-gradient(180deg,#F1EFEF 0,#E1E9F4 100%)',mt=0,mb=0)

# ================================================================ HİKÂYE 7 · KÂĞIT BEBEKLER  (terapi -> ekibimiz)
def doll(kind,c,c2):
    SK='#F2CBA3'; hair='#7A4F2A' if kind=='b' else '#C0743A'
    s=(f'<path d="M-8 -62L-72 -56M8 -62L72 -56" stroke="{SK}" stroke-width="7" stroke-linecap="round" fill="none"/>'
       f'<circle cx="-73" cy="-56" r="5.5" fill="{SK}"/><circle cx="73" cy="-56" r="5.5" fill="{SK}"/>'
       f'<rect x="-9" y="-30" width="6" height="28" rx="3" fill="{SK}"/><rect x="3" y="-30" width="6" height="28" rx="3" fill="{SK}"/>'
       f'<ellipse cx="-8" cy="-1.5" rx="6.5" ry="3.4" fill="{OL}"/><ellipse cx="8" cy="-1.5" rx="6.5" ry="3.4" fill="{OL}"/>')
    if kind=='g': s+=f'<path d="M-9 -72H9L28 -26H-28Z" fill="{c}"/><path d="M-15 -40H15" stroke="#fff" stroke-width="2.2" stroke-dasharray="3 5" opacity=".75"/>'
    else: s+=f'<rect x="-13" y="-72" width="26" height="30" rx="6" fill="{c}"/><rect x="-13" y="-46" width="26" height="18" rx="4" fill="{c2}"/>'
    s+=f'<circle cx="0" cy="-88" r="15" fill="{SK}"/>'
    if kind=='g': s+=f'<path d="M-15 -90A15 15 0 0 1 15 -90Q0 -97 -15 -90Z" fill="{hair}"/><circle cx="-16" cy="-86" r="6" fill="{hair}"/><circle cx="16" cy="-86" r="6" fill="{hair}"/>'
    else: s+=f'<path d="M-15 -90A15 15 0 0 1 15 -90Q4 -99 -15 -90Z" fill="{hair}"/>'
    s+=f'<circle cx="-5" cy="-87" r="1.8" fill="{OL}"/><circle cx="5" cy="-87" r="1.8" fill="{OL}"/><path d="M-4 -81Q0 -77 4 -81" fill="none" stroke="{OL}" stroke-width="1.6" stroke-linecap="round"/>'
    return s
def h7():
    H=165; o=[]
    gc=['#E8795A','#9B8BC4','#E58C9A','#7EC3E6']; bc=[('#2F6F62','#1F3A5F'),('#F2A93B','#8DB580'),('#F2C14E','#E8795A'),('#6F8FD6','#1F3A5F')]
    x=-60; i=0
    while x<1500:
        if i%2==0: d=doll('g',gc[(i//2)%len(gc)],None)
        else: d=doll('b',*bc[(i//2)%len(bc)])
        o.append(G(d,x,H-3,0,1.25,'a-fl','--d:0s;--t:1.3s'))
        x+=180; i+=1
    for x,y,s,c,d in [(180,40,.45,'#E58C9A',0),(600,26,.4,'#E8795A',-1.4),(1010,40,.5,'#E58C9A',-2.6),(1330,24,.4,'#E8795A',-1)]:
        o.append(G(heart(0,0,s,c),x,y,0,1,'a-fl',f'--d:{d}s;--t:4.4s'))
    return dict(H=H,body=''.join(o),par='xMidYMax slice',lo='linear-gradient(180deg,#E1E9F4 0,#FFFFFF 100%)',mt=0,mb=0)

# ================================================================ HİKÂYE 8 · PERDE  (ekibimiz -> ön görüşme / film)
def h8():
    H=190; o=[]
    defs=('<linearGradient id="hs-beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".26"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
          '<clipPath id="hs-cl"><path d="M0 24H350C346 52 300 86 238 106C226 112 226 120 240 128C268 142 282 156 280 168H0Z"/></clipPath>'
          '<clipPath id="hs-cr"><path d="M1440 24H1090C1094 52 1140 86 1202 106C1214 112 1214 120 1200 128C1172 142 1158 156 1160 168H1440Z"/></clipPath>')
    # ışık hüzmeleri ve yıldızlar
    for x0,x1,xa,xb in [(660,720,470,610),(720,780,830,970),(690,750,650,790)]:
        o.append(f'<polygon points="{x0},24 {x1},24 {xb},{H} {xa},{H}" fill="url(#hs-beam)"/>')
    for x,y,r,d in [(560,84,9,0),(880,70,8,-1.2),(720,126,10,-2.2),(640,60,6,-.6),(800,140,7,-1.7)]:
        o.append(G(sparkle(0,0,r,'#F7D774'),x,y,0,1,'a-tw',f'--d:{d}s;--t:3s'))
    for x,y,r in [(600,150,2.4),(840,112,2.2),(700,56,2),(760,96,2)]:
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".7"/>')
    # perdeler
    for cid,path,mx in [('hs-cl','M0 24H350C346 52 300 86 238 106C226 112 226 120 240 128C268 142 282 156 280 168H0Z',1),('hs-cr','M1440 24H1090C1094 52 1140 86 1202 106C1214 112 1214 120 1200 128C1172 142 1158 156 1160 168H1440Z',-1)]:
        o.append(f'<path d="{path}" fill="#E8795A"/>')
        st=''
        for k in range(0,380,40):
            xx=k if mx==1 else 1440-k-20
            st+=f'<rect x="{xx}" y="24" width="20" height="150" fill="#B84A33" opacity=".17"/><rect x="{xx+20 if mx==1 else xx-20}" y="24" width="14" height="150" fill="#fff" opacity=".10"/>'
        st+=f'<rect x="{0 if mx==1 else 1160}" y="160" width="290" height="10" fill="#C95F46"/>'
        o.append(f'<g clip-path="url(#{cid})">{st}</g>')
        o.append(f'<path d="{path}" fill="none" stroke="#B84A33" stroke-width="2" stroke-opacity=".45"/>')
    # bağlama ipleri ve püskül
    for sx,tx in [(1,0),(-1,1440)]:
        def X(v): return tx+sx*v
        o.append(f'<path d="M{X(206)} 102Q{X(240)} 124 {X(262)} 110" fill="none" stroke="#F2C14E" stroke-width="6" stroke-linecap="round"/>')
        o.append(f'<circle cx="{X(262)}" cy="112" r="5" fill="#F2C14E"/><path d="M{X(262)} 117L{X(258)} 142M{X(262)} 117L{X(262)} 144M{X(262)} 117L{X(266)} 142" stroke="#F2C14E" stroke-width="3" stroke-linecap="round"/>')
    # üst kuşak (ahşap) ve sarkan üçgenler
    for x in range(-24,1470,48):
        c='#E8795A' if (x//48)%2==0 else '#F2C14E'
        o.append(f'<polygon points="{x},24 {x+48},24 {x+24},50" fill="{c}"/>')
    o.append('<rect x="-10" y="0" width="1460" height="24" fill="#C9A27A"/><rect x="-10" y="0" width="1460" height="6" fill="#fff" opacity=".28"/><rect x="-10" y="18" width="1460" height="6" fill="#000" opacity=".14"/>')
    return dict(H=H,body=''.join(o),defs=defs,par='xMidYMin slice',lo='linear-gradient(180deg,#fff 0,#fff 10px,#1F3A5F 10px)',mt=0,mb=0)

# ================================================================ RANDEVU 1 · BAYRAK DİZİSİ  (üst bilginin altında)
def r1():
    H=96; rng=random.Random(301); o=[]
    pal=['#E8795A','#F2C14E','#2F6F62','#7EC3E6','#9B8BC4','#E58C9A','#F2A93B']
    anchors=[-60,330,720,1110,1500]; y0=5; yc=62; k=0
    for a,b in zip(anchors,anchors[1:]):
        mid=(a+b)/2
        o.append(f'<path d="M{a} {y0}Q{mid} {yc} {b} {y0}" fill="none" stroke="#8B6B4A" stroke-width="2"/>')
        for i in range(1,8):
            t=i/8
            x=(1-t)**2*a+2*(1-t)*t*mid+t**2*b; y=(1-t)**2*y0+2*(1-t)*t*yc+t**2*y0
            sl=(2*(1-t)*(yc-y0)+2*t*(y0-yc))/(2*(1-t)*(mid-a)+2*t*(b-mid))
            c=pal[k%len(pal)]; k+=1
            tri=f'<polygon points="{-16:.1f},{-16*sl:.1f} {16:.1f},{16*sl:.1f} 0,{40}" fill="{c}"/><polygon points="{-16:.1f},{-16*sl:.1f} {16:.1f},{16*sl:.1f} 0,{40}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1.4" stroke-dasharray="3 4"/>'
            o.append(G(tri,x,y,0,1,'a-sw',f'--d:{-rng.uniform(0,4):.1f}s;--t:{rng.uniform(3.4,5):.1f}s'))
    return dict(H=H,body=''.join(o),par='xMidYMin slice',lo=None,mt=.1,mb=-.4)

# ================================================================ RANDEVU 2 · TEPELER VE BALONLAR  (sayfanın altı)
def r2():
    H=190; rng=random.Random(302); o=[]
    for x,y,s,d in [(150,60,1.0,0),(520,34,.8,-6),(980,56,1.1,-3),(1330,38,.9,-9)]:
        o.append(cloud(x,y,s,None,.9,d,17+abs(d),cls='wh'))
    def balloon(x,y,s,c1,c2,d):
        env=f'<path d="M0 -62C-44 -62 -52 -22 -34 6C-26 20 -16 30 -9 34H9C16 30 26 20 34 6C52 -22 44 -62 0 -62Z" fill="{c1}"/>'
        env+=f'<path d="M0 -62C-17 -62 -23 -22 -9 34H9C23 -22 17 -62 0 -62Z" fill="{c2}"/>'
        env+='<ellipse cx="-22" cy="-30" rx="5" ry="16" fill="#fff" opacity=".28" transform="rotate(12 -22 -30)"/>'
        env+=f'<path d="M-9 34L-7 54M9 34L7 54" stroke="{OL}" stroke-width="1.4" stroke-opacity=".6"/><rect x="-10" y="54" width="20" height="14" rx="3" fill="#D9B98C"/><rect x="-10" y="54" width="20" height="4" rx="2" fill="#fff" opacity=".3"/>'
        return G(env,x,y,0,s,'a-bob',f'--d:{d}s;--t:6s')
    o.append(balloon(300,62,.72,'#E8795A','#F7D774',0))
    o.append(balloon(760,58,.95,'#7EC3E6','#fff',-2.4))
    o.append(balloon(1150,66,.68,'#9B8BC4','#F7D774',-4.1))
    # küçük balonlar
    for x,y,c,d in [(520,92,'#E58C9A',0),(960,112,'#F2C14E',-1.8),(1340,88,'#2F6F62',-3)]:
        o.append(G(f'<ellipse cx="0" cy="-16" rx="12" ry="15" fill="{c}"/><path d="M0 -1L-3 3H3Z" fill="{c}"/><path d="M0 3Q-6 18 2 34" fill="none" stroke="{OL}" stroke-width="1.2" stroke-opacity=".6"/><ellipse cx="-4.5" cy="-22" rx="2.6" ry="4.4" fill="#fff" opacity=".4"/>',x,y,0,1,'a-bob',f'--d:{d}s;--t:4.4s'))
    # tepeler
    hb=lambda x:128+10*math.sin(x/230+.4)+6*math.sin(x/97)
    hf=lambda x:158+9*math.sin(x/190+2.1)+5*math.sin(x/83+1)
    for cls,fn in (('gr1',hb),('gr2',hf)):
        pts=[(x,fn(x)) for x in range(-10,1451,10)]
        o.append(f'<path class="{cls}" d="M-10 220V{pts[0][1]:.1f}'+''.join(f'L{x} {y:.1f}' for x,y in pts)+'V220Z"/>')
    for k in range(34):
        x=rng.uniform(10,1430); y=hf(x)+rng.uniform(10,32)
        c=['#E58C9A','#F2C14E','#fff','#9B8BC4','#E8795A'][rng.randrange(5)]
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rng.choice([2.4,3.2,4])}" fill="{c}" opacity=".9"/>')
    return dict(H=H,body=''.join(o),par='xMidYMax slice',lo=None,mt=-.45,mb=0)

HIKAYE=[h1,h2,h3,h4,h5,h6,h7,h8]
RANDEVU=[r1,r2]
