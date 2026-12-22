"""The first three covers. Redraw one: python3 covers.py kites (from the repo root)."""
import sys
sys.dont_write_bytecode = True
from kit import *


def kites(*where):
    # Claude Projects: one coordinator holds many threads, one figure holds many kites
    b=shape(RECT,APR,grad(TER,0,0,300,760,.85),grad(CREAM,0,900,0,420,.7))
    b+=shape(circ(470,640,215),CREAM,grad(OCH,470,900,470,520,.6))
    b+=shape(poly(lambda x:745+60*math.sin(x/420+2.2)),TER,grad(BRK,1500,700,500,820,.7))
    hill=lambda x:850-95*math.exp(-((x-330)/360)**2)+25*math.sin(x/300)
    b+=shape(poly(hill),BRK,grad(PLUM,900,1000,700,800,.85))
    px=350;py=hill(px)+4;ph=135;hx,hy=px+30*ph/100,py-104*ph/100
    kites=[(640,330,62,CREAM,BRK,-12),(850,215,54,BRK,CREAM,10),(935,470,66,BLUE,CREAM,-6),(1150,300,74,CREAM,TER,14),(1330,520,58,OCH,BRK,2),(1430,235,64,BRK,OCH,20)]
    for i,(x,y,s,c,c2,r) in enumerate(kites):
        mx,my=(hx+x)/2,(hy+y)/2+70+i*8
        b+=f'<path d="M{hx} {hy}Q{mx} {my} {x} {y}" fill="none" stroke="{PLUM}" stroke-width="2.4" opacity=".8"/>'
    for i,(x,y,s,c,c2,r) in enumerate(kites):
        b+=f'<g transform="translate({x} {y}) rotate({r+18})"><path d="M0 {s*1.25}q{-s*.5} {s*.45} 0 {s*.9}t0 {s*.9}" fill="none" stroke="{PLUM}" stroke-width="3"/>'
        for t in (.45,.95,1.4): 
            yy=s*1.25+s*t; xx=-s*.24 if t<.9 else (s*.06 if t<1.2 else s*.22)
            b+=f'<path d="M{xx} {yy}l-14 -8v16ZM{xx} {yy}l14 -8v16Z" fill="{c2}"/>'
        b+=f'<path d="M0 {-s}L{s*.78} {-s*.1}L0 {s*1.25}L{-s*.78} {-s*.1}Z" fill="{c}"/><path d="M0 {-s}L{s*.78} {-s*.1}L0 {-s*.1}ZM0 {-s*.1}L0 {s*1.25}L{-s*.78} {-s*.1}Z" fill="{c2}"/></g>'
    b+=person(px,py,ph,BLUE,arm=(30,-104))
    save('kites', b, *where)


def punchcard(*where):
    # Software singularity: from 1948 punch cards to the event horizon
    random.seed(7)
    cx,cy=1110,500
    b=shape(RECT,BRK,rad(TER,cx,cy,180,760,.95),grad(PLUM,0,0,700,520,.9),grad(PLUM,0,1000,500,700,.8))
    b+=shape(circ(cx,cy,262),OCH,rad(CREAM,cx,cy,150,270,1))
    b+=shape(circ(cx,cy,150),PLUM,grad(BRK,cx+150,cy+150,cx-40,cy-40,.7))
    rot=-7; ca,sa=math.cos(math.radians(rot)),math.sin(math.radians(rot)); ox,oy=370,520
    def T(u,v): return ox+u*ca-v*sa, oy+u*sa+v*ca
    CW,CH=300,215
    pts=[(-CW+60,-CH),(CW,-CH),(CW,CH),(-CW,CH),(-CW,-CH+60)]
    b+=shape('M'+' L'.join('%.1f %.1f'%T(*p) for p in pts)+'Z',CREAM,grad(APR,120,760,560,380,.8))
    def chip(x,y,a,s,c): return f'<rect x="{-7*s:.1f}" y="{-13*s:.1f}" width="{14*s:.1f}" height="{26*s:.1f}" rx="{2*s:.1f}" fill="{c}" transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})"/>'
    for r in range(9):
        for c in range(20):
            u=-CW+32+c*28.3; v=-CH+38+r*43
            if u<-CW+75 and v<-CH+70: continue
            x,y=T(u,v)
            if random.random()<.30+.028*c: b+=chip(x,y,rot,1,BRK if random.random()<.85 else BLUE)
            else: b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.8" fill="{TER}"/>'
    # stream: logarithmic arms from the card edge, winding around the disc
    for k in range(9):
        x0,y0=T(CW+6,-CH+38+k*43)
        r0=math.hypot(x0-cx,y0-cy); t0=math.atan2(y0-cy,x0-cx)
        if t0<0: t0+=2*math.pi
        n=30
        for i in range(1,n):
            f=i/n+random.uniform(-.008,.008); r=r0+(285-r0)*(1-(1-f)**1.7)+ (k-4)*5*f; t=t0+ (f**1.5)*5.2
            if random.random()<.16: continue
            x,y=cx+r*math.cos(t),cy+r*math.sin(t)*.98
            b+=chip(x,y,math.degrees(t)+ (1-f)*(rot-math.degrees(t0))+random.uniform(-9,9)*f*2,1-.58*f,CREAM if random.random()<.8 else OCH)
    x,y=T(-70,-CH); b+=person(x,y+3,112,BLUE,skin=CREAM).replace(f'stroke="{PLUM}"',f'stroke="{CREAM}"')
    save('punchcard', b, *where)


def ridge(*where):
    # AI 10X in 2027: people walk a straight, gentle slope while the ridge behind rises exponentially
    b=shape(RECT,CREAM,grad(APR,0,0,0,900,.95),grad(OCH,1600,0,900,500,.5))
    b+=shape(circ(560,390,150),TER,grad(OCH,560,250,560,560,.85))
    E=lambda base,a,s,x0:(lambda x:base-a*math.exp((x-x0)/s)+7*math.sin(x/75)+4*math.sin(x/31))
    b+=shape(poly(E(720,560,215,1400)),TER,grad(BRK,1600,300,1000,760,.85))
    b+=shape(poly(E(765,430,270,1500)),BRK,grad(PLUM,1600,600,1050,800,.75))
    road=lambda x:800-.085*x+5*math.sin(x/160)
    b+=shape(poly(lambda x:770-.02*x+10*math.sin(x/210)),APR,grad(TER,1600,800,200,790,.7))
    b+=shape(poly(road),OCH,grad(TER,0,1000,300,790,.8),grad(BRK,1600,1000,1000,760,.6))
    for x,h,c in((250,92,BRK),(400,88,BLUE),(520,84,CREAM),(700,78,BRK),(1040,70,CREAM)):
        y=road(x)+16
        b+=f'<path d="M{x} {y}l{h*1.5} {h*.32}l10 -6l{-h*1.45} {-h*.32}Z" fill="{BRK}" opacity=".45"/>'+person(x,y,h,c,walk=6)
    b+=''.join(f'<path d="M{x} {y}q9 -10 18 0q9 -10 18 0" fill="none" stroke="{PLUM}" stroke-width="3.5" stroke-linecap="round"/>' for x,y in((890,300),(950,265),(985,330)))
    save('ridge', b, *where)


if __name__ == '__main__':
    globals()[sys.argv[1]](*sys.argv[2:])
