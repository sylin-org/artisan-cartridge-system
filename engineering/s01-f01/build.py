"""S01 front study: mm, x width, y rearward, z up. Experimental geometry."""
from pathlib import Path
import cadquery as cq, json, itertools
P=Path(__file__).resolve().parent

def box(x,y,z,a,b,c): return cq.Solid.makeBox(a,b,c,cq.Vector(x,y,z))
def yz(poly,x,w): return cq.Workplane('YZ',origin=(x,0,0)).polyline(poly).close().extrude(w).val()
def xz(poly,y,d): return cq.Workplane('XZ',origin=(0,y,0)).polyline(poly).close().extrude(-d).val()
def cylx(x,y,z,r,d): return cq.Solid.makeCylinder(r,d,cq.Vector(x,y,z),cq.Vector(1,0,0))
def overlap(a,b): return a.intersect(b).Volume()
def build(H):
    # Square roof includes edge runners. Outer side walls add 4 mm per side.
    N=18 if H==40 else 36; D=220; X=104; O=114; K=91; gap=.30
    parts={}; color={}
    def put(n,s,c): parts[n]=s.clean();color[n]=c
    graphite=(.13,.15,.17); cap=(.09,.11,.13); red=(.78,.035,.025)
    def rail(top=False,mirror=False,clear=0):
        p=[(103,1),(106,1),(106,.6),(110,2),(110,4),(106,5.4),(106,5),(103,5)]
        if clear:
            from shapely.geometry import Polygon
            p=list(Polygon(p).buffer(clear,join_style=2).exterior.coords)[:-1]
        if top:p=[(x,H-z) for x,z in p]
        if mirror:p=[(-x,z) for x,z in p]
        return xz(p,0,D)
    top=box(-X,0,H-4,2*X,D,3.7);bottom=box(-X,-N,.3,2*X,D+N,3.7)
    for m in [False,True]:top=top.fuse(rail(True,m));bottom=bottom.fuse(rail(False,m))
    for i in range(13):top=top.cut(box(-78+i*12,65,H-5,3,130,7))
    put('top',top,graphite);put('bottom',bottom,graphite)
    for right in (False,True):
        side=yz([(-N,0),(D,0),(D,H),(0,H)],X if right else -O,O-X)
        for is_top in [False,True]:side=side.cut(rail(is_top,not right,gap))
        for i in range(10):
            y=124+i*7;z0=10;z1=H-10;skew=9 if H==40 else 15
            side=side.cut(yz([(y,z0),(y+2.6,z0),(y+2.6+skew,z1),(y+skew,z1)],X-1 if right else -O-1,O-X+2))
        put('side_R' if right else 'side_L',side,graphite)
    # Three-plane constant section cassette, not an extra plan wedge.
    outer=[(0,H-.3),(-24,H-.3),(-28,H-3),(-N-28,7),(-N-24,2),(-N,2)]
    inner=[(-N,4.4),(-N-22.6,4.4),(-N-25.2,7.5),(-26.2,H-4.5),(-23.3,H-2.7),(0,H-2.7)]
    fascia=yz(outer+inner,-K,2*K)
    io=fascia.intersect(box(-K+7,-N-40,7,83,N+45,10));fascia=fascia.cut(io)
    for x,w in [(-76,9),(-57,13),(-36,5),(-23,4)]:io=io.cut(box(x,-N-40,10,w,N+45,3.5))
    for i in range(13):
        for y in [-19,-12]:fascia=fascia.cut(box(-70+i*8,y,H-4,4,3,5))
    fascia=fascia.cut(box(61,-19,H-4,12,10,5))
    put('fascia',fascia,red);put('io_insert',io,(.035,.045,.055))
    slope=lambda z:-N*(1-z/H)
    contour=[(-.7,H-.3),(-24,H-.3),(-28,H-3),(-N-28,7),(-N-24,2),(slope(2)-.7,2),(slope(H-.3)-.7,H-.3)]
    for right in (False,True):
        x=K+.25 if right else -O
        end=yz(contour,x,O-K-.25)
        # Clearance relief at the lower plate nose, hidden behind the endcap.
        end=end.cut(box(-X-.3,-N-.3,0,2*X+.6, N+1,4.3))
        if right:
            def front_y(z):return -N-28+N*(z-7)/(H-10)
            for i,z in enumerate([H*.71,H*.60,H*.49,H*.38]):
                y=front_y(z);dy=N/(H-10)
                light=yz([(y-.45-dy,z-1),(y+1-dy,z-1),(y+1+dy,z+1),(y-.45+dy,z+1)],96,5)
                end=end.cut(light);put('led_'+str(i),light,[(.34,.75,1),(.34,.75,1),(.95,.76,.14),(.35,.92,.24)][i])
            z=H*.24;y=slope(z)-16
            button=cylx(O-1.3,y,z,4.6,1.5);end=end.cut(button);put('power',button,(.035,.045,.055))
            put('power_mark',cylx(O+.2,y,z,2.2,.12),(.35,.72,.92))
        put('endcap_R' if right else 'endcap_L',end,cap)
    put('rear_PROXY',box(-X,D-2,5,2*X,2,H-10),(.13,.15,.17))
    for i in range(H//40):
        z=7+40*i
        put('caddy_'+str(i),box(-96,2,z,192,210,2),(.29,.34,.38))
        put('payload_PROXY_'+str(i),box(-91,5,z+4,182,184,20),(.16,.32,.22))
    checks={'height_mm':H,'roof_bbox_mm':[top.BoundingBox().xlen,top.BoundingBox().ylen],'floor_bbox_mm':[bottom.BoundingBox().xlen,bottom.BoundingBox().ylen],'side_outer_width_mm':2*O,'nose_mm':N,'valid':{n:s.isValid() for n,s in parts.items()},'solid_counts':{n:len(s.Solids()) for n,s in parts.items()},'nominal_overlaps_mm3':{},'fascia_pull_samples_mm':{}}
    for a,b in itertools.combinations(parts,2):
        v=overlap(parts[a],parts[b]);
        if v>1e-5:checks['nominal_overlaps_mm3'][a+'|'+b]=round(v,6)
    for d in [0,1,5,15,30,60]:
        hits={}
        for a in ['fascia','io_insert']:
            s=parts[a].translate(cq.Vector(0,-d,0))
            for b in parts:
                if b in ['fascia','io_insert']:continue
                v=overlap(s,parts[b]);
                if v>1e-5:hits[a+'|'+b]=round(v,6)
        checks['fascia_pull_samples_mm'][str(d)]=hits
    folder=P/f'H{H//40}';folder.mkdir(exist_ok=True);(folder/'parts').mkdir(exist_ok=True)
    ass=cq.Assembly()
    for n,s in parts.items():
        cq.exporters.export(s,str(folder/'parts'/f'{n}.step'))
        cq.exporters.export(s,str(folder/'parts'/f'{n}.stl'),tolerance=.12,angularTolerance=.15)
        ass.add(s,name=n,color=cq.Color(*color[n]))
    ass.save(str(folder/'assembly.step'))
    (folder/'colors.json').write_text(json.dumps(color,indent=2));(folder/'checks.json').write_text(json.dumps(checks,indent=2));print(json.dumps(checks),flush=True)
if __name__=='__main__':
    for H in [40,80]:build(H)
