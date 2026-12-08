"""Geometry of the infinity snake: a broad nib stamped along a lemniscate (tail -> head),
head grown from the same nib, over-under weave at the crossing. Used by make_assets.py."""
import math, os, sys
from shapely.geometry import Point
from shapely.ops import unary_union
from shapely import affinity
A,SY,CX,CY=42.0,1.55,50.0,50.0
def lem(t):
    d=1+math.sin(t)**2
    return (CX+A*math.cos(t)/d, CY+SY*A*math.sin(t)*math.cos(t)/d)
def path(t0,t1,n=1400):
    raw=[lem(t0+(t1-t0)*i/n) for i in range(n+1)]
    L=[0.0]
    for a,b in zip(raw,raw[1:]): L.append(L[-1]+math.dist(a,b))
    pts=[];ts=[];j=0
    for i in range(n+1):
        s=L[-1]*i/n
        while j<n-1 and L[j+1]<s: j+=1
        f=(s-L[j])/max(L[j+1]-L[j],1e-12)
        pts.append((raw[j][0]+f*(raw[j+1][0]-raw[j][0]),raw[j][1]+f*(raw[j+1][1]-raw[j][1]))); ts.append(t0+(t1-t0)*(j+f)/n)
    return pts,ts
sm=lambda x:(lambda y:y*y*(3-2*y))(min(max(x,0.0),1.0))
U=Point(0,0).buffer(1,20)
def ell(x,y,a,b,ang): return affinity.translate(affinity.rotate(affinity.scale(U,a,b,origin=(0,0)),ang,origin=(0,0)),x,y)

STYLES={
 'uniform': dict(a=4.1,b=4.1,nib=0,  tip=0.28,taper=0.16,grav=0.0, head=0.38,hl=2.1),
 'brush':   dict(a=5.6,b=2.3,nib=-38,tip=0.04,taper=0.32,grav=0.22,head=0.30,hl=1.9),
}
def build(th, gap, S, weave=True):
    """th: lemniscate parameter where the head ends; traversal runs with decreasing t (tail -> head)."""
    t0=th+2*math.pi-gap; pts,ts=path(t0,th); n=len(pts)-1
    pieces=[]; scale_end=1
    for i in range(n+1):
        s=i/n; a=pts[max(i-1,0)]; b=pts[min(i+1,n)]; ty=(b[1]-a[1])/max(math.dist(a,b),1e-9)
        p=S['tip']+(1-S['tip'])*sm(s/S['taper'])**0.8           # tail: sharp exit (出锋)
        p*=1+S['grav']*ty*-1 if S['grav'] else 1                  # brush presses on the down-strokes (writer goes head -> tail)
        scale_end=p
        pieces.append(ell(*pts[i],S['a']*p,S['b']*p,S['nib']))
    # head: keep stamping the same nib past the end, swelling then rounding off to the snout
    x,y=pts[-1]; q=pts[-10]; ux,uy=x-q[0],y-q[1]; d=math.hypot(ux,uy); ux,uy=ux/d,uy/d
    nx,ny=-uy,ux; t=math.radians(S['nib']); pa=nx*math.cos(t)+ny*math.sin(t); pb=-nx*math.sin(t)+ny*math.cos(t)
    rn=math.hypot(S['a']*pa,S['b']*pb)*scale_end; hw=rn*(1+S['head']); Lh=hw*S['hl']
    for k in range(1,121):
        u=k/120
        r=rn+(hw-rn)*sm(u/0.42) if u<=0.42 else hw*math.sqrt(max(0.0,1-((u-0.42)/0.58)**2))
        r=max(r,hw*0.12)
        pieces.append(ell(x+ux*Lh*u,y+uy*Lh*u,S['a']*scale_end*r/rn,S['b']*scale_end*r/rn,S['nib']))
    geom=unary_union(pieces)
    cs=sorted(c for c in [math.pi/2+k*math.pi for k in range(-4,8)] if th<c<t0)
    if weave and len(cs)>=2:
        # crossings at t = pi/2 + k*pi; the one reached last (smallest t) carries the head half on top
        cs=sorted(c for c in [math.pi/2+k*math.pi for k in range(-4,8)] if th<c<t0)
        over_c,under_c=cs[0],cs[1]; mid=(over_c+under_c)/2
        idx_over=[i for i in range(n+1) if ts[i]<mid]
        over=unary_union([pieces[i] for i in idx_over]+pieces[n+1:])
        under=unary_union([pieces[i] for i in range(n+1) if ts[i]>=mid])
        core=unary_union([pieces[i] for i in range(n+1) if abs(ts[i]-over_c)<0.35])
        geom=unary_union([under.difference(core.buffer(1.5,16)),over])
    # eye: on the outer flank of the head
    lx=CX+A*0.62*(1 if x>CX else -1)
    if (x-lx)*nx+(y-CY)*ny<0: nx,ny=-nx,-ny
    ex,ey=x+ux*Lh*0.45+nx*hw*0.30, y+uy*Lh*0.45+ny*hw*0.30
    geom=geom.difference(Point(ex,ey).buffer(hw*0.30,24))
    return geom
def to_d(g):
    g=g.simplify(0.02,preserve_topology=True); ps=[g] if g.geom_type=='Polygon' else list(g.geoms); out=[]
    for pg in ps:
        for r in [pg.exterior,*pg.interiors]:
            c=list(r.coords); out.append('M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in c[:-1])+'Z')
    return ' '.join(out)
def fit(g):
    """centre the drawing in the 100x100 box with a 4-unit margin"""
    x0,y0,x1,y1=g.bounds; s=min(92/(x1-x0),92/(y1-y0))
    g=affinity.scale(g,s,s,origin=(x0,y0)); x0,y0,x1,y1=g.bounds
    return affinity.translate(g,50-(x0+x1)/2,50-(y0+y1)/2)

