"""Dibuja el logotipo de fbc-labs: letra propia "A. Contraste" y la yod.

No usa ningún archivo de fuente ni librerías externas.
Uso: python marca/generar_logo.py   -> escribe los SVG en assets/img/ y assets/favicon.svg
Explicación completa en marca/TIPOGRAFIA.md
"""
import math
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ASFALTO, NARANJA, BLANCO = "#1F2225", "#FF5A1F", "#F6F6F3"

# Letra hebrea yod. NO deformar, girar, reflejar ni alargar.
YOD = "M.7 0C1.5 1.9 3.2 2.1 4.7 2.75C6.5 3.5 7.2 4.7 7.2 6.4C7.2 8.3 6.2 9.8 5 11C5.2 9.2 4.9 8.3 3.6 7.6C2.4 7 1.3 6.7 .55 5.6C-.3 4.3 .1 1.9 .7 0Z"

# Parámetros de la letra (la tabla de TIPOGRAFIA.md explica cada uno)
CONTRASTE = dict(x=60, asc=97, T=12.6, t=3, rx=23.5, flare=0, cut=7, open=46, tip=1.7, fr=14.5, fbar=9, fend=52, sw=38, hy=23, sp=15, hw=3.6, sg=.23, sk=1.12)
# La misma letra con los trazos finos reforzados, para tamaños pequeños
CONTRASTE_PEQUENA = dict(x=62, asc=96, T=12.6, t=5.6, rx=24, flare=0, cut=6, open=46, tip=1.2, fr=14.5, fbar=9, fend=52, sw=39, hy=22, sp=18, hw=6.5, sg=.22, sk=1.0)


# --- Herramientas de dibujo: curvas, arcos y trazos de grosor variable ---
def bez(p,n):
    o=[]
    for i in range(n+1):
        t=i/n;u=1-t
        o.append(tuple(u**3*p[0][k]+3*u*u*t*p[1][k]+3*u*t*t*p[2][k]+t**3*p[3][k] for k in(0,1)))
    return o
def line(a,b,n=8):return [(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(n+1)]
def arc(cx,cy,rx,ry,a0,a1,n=24,sq=1.0):
    o=[]
    for i in range(n+1):
        a=math.radians(a0+(a1-a0)*i/n);c,s=math.cos(a),math.sin(a);e=2/ (2*sq)
        o.append((cx+rx*math.copysign(abs(c)**e,c),cy+ry*math.copysign(abs(s)**e,s)))
    return o
def smooth(P,close=False):
    # Catmull-Rom a cúbicas
    n=len(P);s=''
    g=(lambda i:P[i%n]) if close else (lambda i:P[max(0,min(n-1,i))])
    for i in range(n if close else n-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        s+=f"C{b[0]+(c[0]-a[0])/6:.2f} {-(b[1]+(c[1]-a[1])/6):.2f} {c[0]-(d[0]-b[0])/6:.2f} {-(c[1]-(d[1]-b[1])/6):.2f} {c[0]:.2f} {-c[1]:.2f}"
    return s
def stroke(P,w,close=False):
    n=len(P);L=[];R=[]
    for i,(x,y) in enumerate(P):
        a=P[(i-1)%n] if close else P[max(0,i-1)];b=P[(i+1)%n] if close else P[min(n-1,i+1)]
        dx,dy=b[0]-a[0],b[1]-a[1];m=math.hypot(dx,dy) or 1;dx/=m;dy/=m
        k=w(i/(n if close else n-1),abs(dy))/2
        L.append((x-dy*k,y+dx*k));R.append((x+dy*k,y-dx*k))
    if close:
        R=R[::-1]
        return f"M{L[0][0]:.2f} {-L[0][1]:.2f}"+smooth(L,1)+"Z"+f"M{R[0][0]:.2f} {-R[0][1]:.2f}"+smooth(R,1)+"Z"
    R=R[::-1]
    return f"M{L[0][0]:.2f} {-L[0][1]:.2f}"+smooth(L)+f"L{R[0][0]:.2f} {-R[0][1]:.2f}"+smooth(R)+"Z"
def ell(cx,cy,rx,ry,rev=False):
    k=.5523;f=lambda x,y:f"{x:.2f} {-y:.2f}";d=-1 if rev else 1
    p=lambda a,b:f(cx+a*rx,cy+d*b*ry)
    return f"M{p(1,0)}C{p(1,k)} {p(k,1)} {p(0,1)}C{p(-k,1)} {p(-1,k)} {p(-1,0)}C{p(-1,-k)} {p(-k,-1)} {p(0,-1)}C{p(k,-1)} {p(1,-k)} {p(1,0)}Z"
def aro(cx,cy,ox,oy,ix,iy,a0,a1,n=12):
    # arco entre dos elipses: grueso a los lados, fino arriba y abajo
    h=lambda rx,ry,r:[(cx+rx*math.cos(math.radians(r[0]+(r[1]-r[0])*i/n)),cy+ry*math.sin(math.radians(r[0]+(r[1]-r[0])*i/n))) for i in range(n+1)]
    L=h(ox,oy,(a0,a1));R=h(ix,iy,(a1,a0))
    return f"M{L[0][0]:.2f} {-L[0][1]:.2f}"+smooth(L)+f"L{R[0][0]:.2f} {-R[0][1]:.2f}"+smooth(R)+"Z"


# --- Las letras ---
def letters(q):
    X,A,T,t,rx,fl,sq=q['x'],q['asc'],q['T'],q['t'],q['rx'],q['flare'],q.get('sq',1)
    pw=q.get('pow',1.6);st=lambda u,v:T*(1+fl*abs(2*u-1)**4)
    cv=lambda u,v:t+(T-t)*v**pw
    ry=X/2-t/2+.8;cy=X/2
    cut=q.get('cut',0)
    def stem(x,h):
        # asta con remate inclinado: la punta izquierda sube, como en la yod
        a=T/2;f=a*fl;c=cut if h>X else cut*.0;k=h*.3
        if not fl:return f"M{x-a:.2f} 0V{-h:.2f}L{x+a:.2f} {-(h-c):.2f}V0Z"
        return (f"M{x-a-f:.2f} 0C{x-a:.2f} {-k*.5:.2f} {x-a:.2f} {-k:.2f} {x-a:.2f} {-h/2:.2f}C{x-a:.2f} {-(h-k):.2f} {x-a:.2f} {-(h-k*.5):.2f} {x-a-f:.2f} {-h:.2f}"
                f"L{x+a+f*.6:.2f} {-(h-c):.2f}C{x+a:.2f} {-(h-c-k*.4):.2f} {x+a:.2f} {-(h-k):.2f} {x+a:.2f} {-h/2:.2f}C{x+a:.2f} {-k:.2f} {x+a:.2f} {-k*.5:.2f} {x+a+f:.2f} 0Z")
    G={}
    G['l']=([stem(T/2,A)],T,'II')
    OX,OY,IX,IY=rx+T/2,X/2+.9,rx-T/2,X/2+.9-t;bowl=lambda cx:ell(cx,cy,OX,OY)+ell(cx,cy,IX,IY,True)
    G['b']=([stem(T/2,A),bowl(T/2+rx)],T+2*rx,'IO')
    G['a']=([bowl(T/2+rx),stem(T/2+2*rx,X)],T+2*rx,'OI')
    e=q['open'];tw=q.get('tip',1)
    def cw(u,v):
        k=max(0,1-min(u,1-u)/.12);return cv(u,v)*(1-k)+k*max(cv(u,v),t*tw)
    G['c']=([aro(T/2+rx,cy,OX,OY,IX,IY,e,360-e,18)],T/2+rx+OX*math.cos(math.radians(e)),'OC')
    r=q['fr'];fx=q['fbar'];ft=lambda u,v:cw(u,v) if u>.5 else cv(u,v)
    fs=line((fx+T/2,0),(fx+T/2,A-r-t/2),6)[:-1]+arc(fx+T/2+r,A-r-t/2,r,r,180,q['fend'],10)
    def fw(u,v):
        base=cv(u,v);k=max(0,(u-.86)/.14);return max(base*(1+fl*max(0,1-u/.25)**3),t*(1+(tw-1)*k))
    rr=r+T*.12;cxf=fx+T/2+rr;cyf=A-rr*1.05
    G['f']=([f"M{fx} 0V{-cyf-.8:.2f}H{fx+T}V0Z",aro(cxf,cyf,rr+T/2,A-cyf+.6,rr-T/2,A-cyf+.6-t,180,q['fend'],10),stroke(line((0,X-t/2),(cxf+rr*.35,X-t/2),2),lambda u,v:t)],cxf+(rr+T/2)*math.cos(math.radians(q['fend']))*.9,'CF')
    sw=q['sw'];h=X;ov=.9;
    S=bez([(sw*.93,h*.80),(sw*.84,h*.95),(sw*.70,h-t/2+ov),(sw*.50,h-t/2+ov)],7)[:-1]+bez([(sw*.50,h-t/2+ov),(sw*.24,h-t/2+ov),(sw*.09,h*.88),(sw*.09,h*.74)],6)[:-1]+bez([(sw*.09,h*.74),(sw*.09,h*.48),(sw*.93,h*.55),(sw*.93,h*.265)],10)[:-1]+bez([(sw*.93,h*.265),(sw*.93,h*.11),(sw*.76,t/2-ov),(sw*.50,t/2-ov)],6)[:-1]+bez([(sw*.50,t/2-ov),(sw*.27,t/2-ov),(sw*.11,h*.06),(sw*.03,h*.215)],7)
    def ss(u,v):
        k=math.exp(-((u-.5)/q.get('sg',.2))**2);b=t+(T*q.get('sk',1.1)-t)*k
        e_=max(0,1-min(u,1-u)/.1);return max(b,t*(1+(tw-1)*e_))
    G['s']=([stroke(S,ss)],sw*.93+T*.5,'CC')
    hl=q['hy'];G['-']=([stroke(line((0,X*.47),(hl,X*.47),2),lambda u,v:q.get('hw',t))],hl,'HH')
    return G


# --- Palabra y logo ---
SB={'F':-.1,'I':1,'O':.55,'C':.5,'H':.75}
def word(q,s="fbc-labs"):
    G=letters(q);x=0;o=[]
    pr=None
    for ch in s:
        d,w,sd=G[ch]
        if pr:x+=q['sp']*(SB[pr]+SB[sd[0]])
        o.append(f'<g transform="translate({x:.2f} 0)">'+''.join(f'<path fill-rule="evenodd" d="{p}"/>' for p in d)+'</g>');x+=w;pr=sd[1]
    return ''.join(o),x


def n(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def logo(q, tinta, acento, escala_yod):
    letras, ancho = word(q)
    alto = q["asc"] + 6
    x = 7.2 * escala_yod + 24
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-0.5 {n(-alto - 1)} {n(x + ancho + 2)} {n(alto + 4)}" role="img" aria-label="fbc-labs">'
            f'<path fill="{acento}" transform="translate(0 {n(-alto)}) scale({escala_yod})" d="{YOD}"/>'
            f'<g transform="translate({n(x)} 0)" fill="{tinta}">{letras}</g></svg>\n')


def favicon():
    e = 4
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="{ASFALTO}"/>'
            f'<path fill="{NARANJA}" transform="translate({n(32 - 3.6 * e)} {n(32 - 5.5 * e)}) scale({e})" d="{YOD}"/></svg>\n')


def main():
    img = RAIZ / "assets" / "img"
    img.mkdir(parents=True, exist_ok=True)
    for ruta, svg in {
        img / "fbc-labs.svg": logo(CONTRASTE, ASFALTO, NARANJA, 7.6),
        img / "fbc-labs-sobre-oscuro.svg": logo(CONTRASTE, BLANCO, NARANJA, 7.6),
        img / "fbc-labs-negro.svg": logo(CONTRASTE, "#000000", "#000000", 7.6),
        img / "fbc-labs-pequeno.svg": logo(CONTRASTE_PEQUENA, ASFALTO, NARANJA, 8),
        RAIZ / "assets" / "favicon.svg": favicon(),
    }.items():
        ruta.write_text(svg, encoding="utf-8", newline="\n")
        print("ok:", ruta.relative_to(RAIZ).as_posix())


if __name__ == "__main__":
    main()
