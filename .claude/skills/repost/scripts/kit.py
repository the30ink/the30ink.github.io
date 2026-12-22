"""Drawing kit for covers: palette, paper grain, cut-paper edges, the little figure.

A cover is 1600x1000. The article page crops it to 21:9, so keep what matters between y=170 and y=830.
See covers.py for three finished covers. Draw into a string, then call save(slug, body).
"""
import math, os, random, subprocess

W,H=1600,1000
# cream, apricot, ochre, terracotta, brick, plum, and 石青 for one small accent
CREAM,APR,OCH,TER,BRK,PLUM,BLUE='#f8ead2','#f3bd86','#e6a23f','#d8734a','#a9432f','#43222b','#2e6a86'
DEFS='''<defs><filter id="st" x="0" y="0" width="1600" height="1000" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="2" seed="4" result="n"/>
<feColorMatrix in="n" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 2.6 0 0 0 -.8" result="na"/>
<feComposite in="SourceAlpha" in2="na" operator="arithmetic" k2="1" k3="1" k4="-1"/><feComponentTransfer result="m"><feFuncA type="linear" slope="6"/></feComponentTransfer>
<feComponentTransfer in="SourceGraphic" result="s"><feFuncA type="linear" slope="200"/></feComponentTransfer><feComposite in="s" in2="m" operator="in"/></filter>
<filter id="cut" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="9"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>GR</defs>'''
gid=0;G=[]
def grad(c,x1,y1,x2,y2,a=.75,b=0):
    global gid; gid+=1
    G.append(f'<linearGradient id="g{gid}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"><stop stop-color="{c}" stop-opacity="{a}"/><stop offset="1" stop-color="{c}" stop-opacity="{b}"/></linearGradient>'); return f'url(#g{gid})'
def rad(c,x,y,r0,r,a=.75):
    global gid; gid+=1
    G.append(f'<radialGradient id="g{gid}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="{r}"><stop offset="{r0/r}" stop-color="{c}" stop-opacity="{a}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'); return f'url(#g{gid})'
def shape(d,c,*sh):
    # flat colour c, then grainy shading: each sh is a grad() or rad() fill
    o=f'<path d="{d}" fill="{c}" filter="url(#cut)"/>'
    for s in sh: o+=f'<path d="{d}" fill="{s}" filter="url(#st)"/>'
    return o
RECT='M-30 -30H1630V1030H-30Z'
circ=lambda x,y,r:f'M{x-r} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z'
def poly(f,x0=-30,x1=1630,n=166): 
    p=[(x0+(x1-x0)*i/n) for i in range(n+1)]
    return 'M'+' L'.join(f'{x:.1f} {f(x):.1f}' for x in p)+f' L{x1} 1030 L{x0} 1030Z'
# arm=(x,y) raises a hand to that point, in units where the figure is 100 tall
def person(x,y,h,coat,skin=PLUM,arm=None,walk=0,face=1):
    k=h/100; f=face
    o=f'<g transform="translate({x} {y}) scale({k*f} {k})" stroke-linecap="round" stroke-linejoin="round">'
    o+=f'<path d="M-6 -34L{-7-walk} -1M6 -34L{7+walk} -1" stroke="{PLUM}" stroke-width="8" fill="none"/>'
    o+=f'<path d="M-8 -76Q0 -82 8 -76L16 -28Q0 -22 -16 -28Z" fill="{coat}"/>'
    if arm: o+=f'<path d="M5 -70L{arm[0]} {arm[1]}" stroke="{coat}" stroke-width="8"/>'
    o+=f'<circle cx="1" cy="-90" r="9.5" fill="{skin}"/></g>'
    return o
def save(name, body, folder='src/assets/covers', look='/tmp/covers'):
    """Write <folder>/<name>.webp, and <look>/<name>.png with the full cover, the 21:9 crop and a thumbnail."""
    os.makedirs(look, exist_ok=True); svg = f'{look}/{name}.svg'
    open(svg, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + DEFS.replace('GR', ''.join(G)) + body + '</svg>'); G.clear()
    subprocess.run(['node', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'render.cjs'), svg, f'{folder}/{name}.webp', f'{look}/{name}.png'], check=True)
