"""Site logo: the golden infinity snake (H3 head position, brush nib, near-closed).
Writes flat logos + favicon, and the ink-tone (浓淡/飞白) brush versions, to docs/public/brand/.
Run: python3 brand/make_assets.py   (needs: pip install shapely)"""
import math, os, sys, random
HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'snake_geom.py')).read())
from shapely.geometry import LineString
OUT=os.path.join(HERE,'..','docs','public','brand'); os.makedirs(OUT,exist_ok=True)
S=STYLES['brush']; TH=math.pi-0.75; GAP=0.30
FB_N,FB_S,FB_LEN,FB_W,FB_OFF=4,(0.10,0.26),(0.05,0.10),(0.10,0.20),0.40   # 飞白 streaks

def layers(th,gap,S,feibai):
    t0=th+2*math.pi-gap; pts,ts=path(t0,th); n=len(pts)-1
    pieces=[];press=[];scale_end=1;normals=[]
    for i in range(n+1):
        s=i/n; a=pts[max(i-1,0)]; b=pts[min(i+1,n)]; dd=max(math.dist(a,b),1e-9); tx,ty=(b[0]-a[0])/dd,(b[1]-a[1])/dd
        p=S['tip']+(1-S['tip'])*sm(s/S['taper'])**0.8
        p*=1-S['grav']*ty
        scale_end=p; press.append(p); normals.append((-ty,tx))
        pieces.append(ell(*pts[i],S['a']*p,S['b']*p,S['nib']))
    x,y=pts[-1]; q=pts[-10]; ux,uy=x-q[0],y-q[1]; d=math.hypot(ux,uy); ux,uy=ux/d,uy/d
    nx,ny=-uy,ux; t=math.radians(S['nib']); pa=nx*math.cos(t)+ny*math.sin(t); pb=-nx*math.sin(t)+ny*math.cos(t)
    rn=math.hypot(S['a']*pa,S['b']*pb)*scale_end; hw=rn*(1+S['head']); Lh=hw*S['hl']
    head=[]
    for k in range(1,121):
        u=k/120; r=rn+(hw-rn)*sm(u/0.42) if u<=0.42 else hw*math.sqrt(max(0.0,1-((u-0.42)/0.58)**2)); r=max(r,hw*0.12)
        head.append(ell(x+ux*Lh*u,y+uy*Lh*u,S['a']*scale_end*r/rn,S['b']*scale_end*r/rn,S['nib']))
    cs=sorted(c for c in [math.pi/2+k*math.pi for k in range(-4,8)] if th<c<t0)
    over_c,under_c=cs[0],cs[1]; mid=(over_c+under_c)/2
    under=unary_union([pieces[i] for i in range(n+1) if ts[i]>=mid])
    over=unary_union([pieces[i] for i in range(n+1) if ts[i]<mid]+head)
    core=unary_union([pieces[i] for i in range(n+1) if abs(ts[i]-over_c)<0.35])
    geom=unary_union([under.difference(core.buffer(1.5,16)),over])
    lx=CX+A*0.62*(1 if x>CX else -1)
    if (x-lx)*nx+(y-CY)*ny<0: nx,ny=-nx,-ny
    geom=geom.difference(Point(x+ux*Lh*0.45+nx*hw*0.30,y+uy*Lh*0.45+ny*hw*0.30).buffer(hw*0.30,24))
    if feibai:
        # dry-brush streaks: thin gaps running along the stroke where the brush runs out of ink (tail end)
        # few, fine, inside the stroke, and only where the brush is running dry (late in the travel)
        rnd=random.Random(11); cuts=[]
        for j in range(FB_N):
            off=rnd.uniform(-FB_OFF,FB_OFF); s0=rnd.uniform(*FB_S); s1=s0+rnd.uniform(*FB_LEN)
            seg=[(pts[i][0]+normals[i][0]*off*S['a']*press[i], pts[i][1]+normals[i][1]*off*S['a']*press[i]) for i in range(int(s0*n),min(int(s1*n),n))]
            if len(seg)>2: cuts.append(LineString(seg).buffer(rnd.uniform(*FB_W),8))
        geom=geom.difference(unary_union(cuts))
    # paint bins from tail to head: the brush travels head -> tail, so ink is richest at the head
    bins=[]; NB=160
    for b in range(NB):
        lo,hi=int(b*n/NB),int((b+1)*n/NB)+3
        poly=unary_union(pieces[lo:min(hi,n+1)])
        s=(lo+hi)/2/n; w=1-s                                  # w: how far the writer has travelled
        pm=sum(press[lo:min(hi,n+1)])/max(1,len(press[lo:min(hi,n+1)]))
        tone=(0.30+0.70*(1-w)**0.85)*(0.82+0.18*min(pm,1.2)/1.2)
        bins.append((poly,tone))
    bins.append((unary_union(head),1.0))
    return geom,bins

def hexmix(c1,c2,t):
    a=[int(c1[i:i+2],16) for i in (1,3,5)]; b=[int(c2[i:i+2],16) for i in (1,3,5)]
    return '#'+''.join(f'{round(x+(y-x)*t):02x}' for x,y in zip(a,b))

geom,bins=layers(TH,GAP,S,False)
_,bins_fb=layers(TH,GAP,S,True)
geom_fb=_
x0,y0,x1,y1=geom.bounds; sc=min(92/(x1-x0),92/(y1-y0))
T=lambda g: affinity.translate(affinity.scale(g,sc,sc,origin=(x0,y0)),50-(x1-x0)*sc/2-x0,50-(y1-y0)*sc/2-y0)
G=T(geom); d=to_d(G)
bx0,by0,bx1,by1=G.bounds; m=1.0
tight=f'{bx0-m:.2f} {by0-m:.2f} {bx1-bx0+2*m:.2f} {by1-by0+2*m:.2f}'
def save(name,inner,vb='0 0 100 100'):
    open(os.path.join(OUT,name),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{inner}</svg>')
GOLD,GOLD_DARK,GOLD_ICON='#A8832F','#D9B35A','#9A7726'
save('logo.svg',f'<path fill="{GOLD}" fill-rule="evenodd" d="{d}"/>',tight)
save('logo-dark.svg',f'<path fill="{GOLD_DARK}" fill-rule="evenodd" d="{d}"/>',tight)
save('favicon.svg',f'<style>path{{fill:{GOLD_ICON}}}@media (prefers-color-scheme:dark){{path{{fill:{GOLD_DARK}}}}}</style><path fill-rule="evenodd" d="{d}"/>')
def to_d_light(g):
    """coarser outline for the ink-tone bands: 160 overlapping bands, so 0.1-unit precision is plenty"""
    g=g.simplify(0.06,preserve_topology=True); ps=[g] if g.geom_type=='Polygon' else list(g.geoms); out=[]
    for pg in ps:
        for r in [pg.exterior,*pg.interiors]:
            c=list(r.coords); out.append('M'+' '.join(f'{x:.1f} {y:.1f}' for x,y in c[:-1])+'Z')
    return ''.join(out)
def toned(gm,bs,light,dark):
    Gm=T(gm); out=''
    for p,tone in bs:
        q=T(p).intersection(Gm)
        if not q.is_empty: out+=f'<path fill="{hexmix(light,dark,tone)}" d="{to_d_light(q)}"/>'
    return out
save('snake-brush.svg',toned(geom_fb,bins_fb,'#D9B864','#7A5A12'),tight)
save('snake-brush-dark.svg',toned(geom_fb,bins_fb,'#8F7032','#F2D58A'),tight)
save('snake-ink.svg',toned(geom,bins,'#D9B864','#7A5A12'),tight)
print('viewBox',tight)
