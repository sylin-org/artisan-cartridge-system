"""r03 compact recessed undercut rail study. millimetres. Geometry only."""
from pathlib import Path
from itertools import product,combinations
import json, math
import cadquery as cq
from shapely.geometry import Polygon, box as rect
from shapely.affinity import affine_transform, translate
from shapely.ops import unary_union
P=Path(__file__).resolve().parent
W,H,D,G=220.,55.,220.,.3
PX,PZ=W+G,H+G
# Same double-hook topology as r02; compact and buried behind outside face.
# x normal to external face, z across join. The outer web is not ornamental.
KEY=[(-3.6,9.5),(0,13.1),(3.1,10),(3.1,-10),(0,-13.1),(-3.6,-9.5),(-.8,-9.5),(.55,-10.85),(.55,10.85),(-.8,9.5)]
K=Polygon([(x*.65,z*.36) for x,z in KEY]); CLEAR=.25; INSET=6.8
C=K.buffer(CLEAR,quad_segs=6,join_style=1)
# Original beam envelope, local widening 1.5 mm for pocket wall. No component inside x +/-100.5.
BASE=unary_union([rect(-110,-27.5,-100.5,27.5),rect(100.5,-27.5,110,27.5)]+[rect(x0,z0,x1,z1) for x0,x1 in [(-110,-91),(91,110)] for z0,z1 in [(-27.5,-21.5),(21.5,27.5)]])
# Use same global orientation on opposite halves of a seam (sign translates center only).
def mat(mode,side,sign=1):
 if mode=='v':return (side,0,0,1,side*(W/2-INSET),sign*PZ/2)
 return (0,1,side,0,sign*PX/2,side*(H/2-INSET))
def poly(p,m):return affine_transform(p,m)
POCKETS=[poly(C,mat(mode,side,sign)) for mode,side,sign in product(['v','h'],[-1,1],[-1,1])]
SECTION=BASE.difference(unary_union(POCKETS))
def xz(p,y=0,L=D):return cq.Workplane('XZ',origin=(0,y+L,0)).polyline(list(p.exterior.coords)[:-1]).close().extrude(L)
def key(mode,side,dx=0,dz=0):return translate(poly(K,mat(mode,side)),dx,dz)
def case(dx,dz):return translate(SECTION,dx,dz)
CASES={(i,j):case(i*PX,j*PZ) for i,j in product(range(2),repeat=2)}
KEYS={}
for i in range(2):
 for side in [-1,1]:
  KEYS[f'v{i}_{side}']=key('v',side,dx=i*PX)
for j in range(2):
 for side in [-1,1]:
  KEYS[f'h{j}_{side}']=key('h',side,dz=j*PZ)
def make_checks():
 allcase=unary_union(list(CASES.values()))
 overlaps={n:round(k.intersection(allcase).area,7) for n,k in KEYS.items()}
 pairs={f'{a}|{b}':round(KEYS[a].intersection(KEYS[b]).area,7) for a,b in combinations(KEYS,2)}
 min_key_gap=min(KEYS[a].distance(KEYS[b]) for a,b in combinations(KEYS,2))
 # Translate one case away from the joint, or slide it laterally while retaining other case and key.
 # Report first rigid interference in sampled displacements, not load/strength.
 capture={}
 for mode in ['v','h']:
  a=case(0,0); b=case(0,PZ) if mode=='v' else case(PX,0)
  ks=unary_union([key(mode,s) for s in [-1,1]])
  for d,(ux,uz) in {'separation':(0,1) if mode=='v' else (1,0),'positive_shear':(1,0) if mode=='v' else (0,1),'negative_shear':(-1,0) if mode=='v' else (0,-1)}.items():
   vals=[(round(t*.025,3),round(translate(b,ux*t*.025,uz*t*.025).intersection(ks).area,6)) for t in range(1,81)]
   capture[f'{mode}_{d}']={'first_interference_mm':next((t for t,a in vals if a>1e-6),None),'overlap_at_1mm_mm2':vals[39][1]}
 # independent longitudinal sweeps of constant sections: zero intersection means zero along any overlap length.
 return {'key_bounds_local_mm':K.bounds,'pocket_clearance_mm':CLEAR,'recess_center_inset_mm':INSET,'grid_case_key_overlap_mm2':overlaps,'grid_key_key_overlap_mm2':pairs,'min_key_key_gap_mm':round(min_key_gap,5),'minimum_pocket_to_pocket_ligament_mm':round(min(a.distance(b) for a,b in combinations(POCKETS,2)),5),'minimum_nominal_key_case_clearance_mm':round(min(k.distance(allcase) for k in KEYS.values()),5),'section_capture_samples':capture,'axial_sweep_scope':'constant-section channels only; no end stops, detents, lead-ins, cables or mounting hardware','limitations':['no load rating, no physical print or fatigue test','pocket topology differs from external rail: recessed rear-entry slot','long channel manufacturability and debris removal untested','no axial retention implemented','finite tolerance, material and assembly alignment unresolved']}
def export(p,name):
 for ext in ['step','stl']:cq.exporters.export(p,str(P/'parts'/f'{name}.{ext}'))
def build():
 (P/'parts').mkdir(exist_ok=True)
 checks=make_checks();(P/'rail_checks.json').write_text(json.dumps(checks,indent=2));print(json.dumps(checks,indent=2))
 # Four corner coupons together as a 2x2 joint: actual mating geometry, 40 mm axial length.
 ass=cq.Assembly(name='r03-four-node-corner-coupon')
 # local central crossing from x 110.15, z 27.65; crop each case around that intersection.
 cx,cz=PX/2,PZ/2
 crop=rect(cx-17,cz-17,cx+17,cz+17)
 for (i,j),c in CASES.items():
  # coupon uses actual candidate beam section; cropping is for test fixture only.
  s=c.intersection(crop)
  a=xz(s,0,40);export(a,f'corner_{i}_{j}');ass.add(a,name=f'case_{i}_{j}',color=cq.Color(.25,.28,.31))
 for n,k in KEYS.items():
  if crop.covers(k):
   a=xz(k,0,40);export(a,f'corner_key_{n}');ass.add(a,name=n,color=cq.Color(.84,.19,.08))
 ass.save(str(P/'grid_corner_coupon.step'))
 # canonical key centred in local coordinates: separate tolerance coupon strips
 for t in [0,.10,.20]:export(xz(K.buffer(-t,join_style=2),0,40),f'key_inset_{t:.2f}')
if __name__=='__main__':build()
