"""ACS r08-A: spring-return transverse skin catch, r07 top guide pilot. mm.
A local physical coupon and full-assembly geometry experiment; not production ready.
Input: exact ACS_r07_transformation.zip extracted into inputs/r07 or passed as --baseline.
"""
import argparse, itertools, json, math, shutil
from pathlib import Path
import cadquery as cq
from shapely.geometry import Polygon
P=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--baseline',type=Path,default=P/'inputs/r07');args=ap.parse_args()
B=args.baseline; O=P/'parts'; O.mkdir(exist_ok=True)
def box(x0,x1,y0,y1,z0,z1):return cq.Workplane('XY').box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,y0,z0))
def load(p):return cq.importers.importStep(str(p))
def vol(a):return sum(s.Volume() for s in a.solids().vals())
def ov(a,b):
 A,B=a.val().BoundingBox(),b.val().BoundingBox()
 if any(getattr(A,k+'max')<=getattr(B,k+'min')+1e-7 or getattr(B,k+'max')<=getattr(A,k+'min')+1e-7 for k in 'xyz'):return 0.
 return round(vol(a.intersect(b)),7)
def hits(a,b):return {n:v for n,p in b.items() if (v:=ov(a,p))>1e-5}
def poly(coords,z0,z1):return cq.Workplane('XY',origin=(0,0,z0)).polyline(coords).close().extrude(z1-z0)
base={p.stem:load(p) for p in (B/'parts').glob('*.step')}
# Locking hook: 45-degree ramp facing incoming leading edge, square back face.
# +x releases the catch, +y inserts the skin, z thickness 1.2.
travel=3.2; z0,z1=23.8,25.0
bolt=box(94.8,96.4,0,12,z0,z1).union(poly([(94.8,5),(94.8,9.8),(91.4,9.8),(91.4,8.4)],z0,z1)).union(box(95.8,96.4,11.9,13.5,24.0,25.0))
# Rectangular sliding guide/keeper pocket and additional longitudinal leaf spring corridor.
# Sweep is bounded by both the locked and released bolt positions. Only notch region is open into skin.
body_pocket=box(94.65,99.75,-.05,12.25,23.6,25.2)
hook_pocket=box(91.2,98.3,4.8,10.05,23.6,25.2)
leaf_pocket=box(95.55,100.05,11.8,43,23.55,25.3)
pocket=body_pocket.union(hook_pocket).union(leaf_pocket)
# A small fixed cap/guide is a separate future retention feature; currently use machined pocket as guide.
# Add notch to the actual panel (no projecting keeper). Clearance on all 3 axes.
notch=box(91.15,94.75,4.65,10.15,23.55,25.25)
panel=base['top_skin'].cut(notch); frame=base['cradle'].cut(pocket)
# Candidate spring: a 0.40mm stainless strip with fixed rear root. The free end follows bolt, plus 0.5 mm nominal preload.
# This is a clearance proxy based on an Euler-Bernoulli tip-loaded beam, not a stress/FEA result.
E=193000.; t=.4; w=1.0; L=28.; preload=.5
# leaf tip at x=96.1+dx; unloaded tip x=95.6; rear root x=95.6 at y=40.
def spring(dx):
 pts=[]
 for i in range(29):
  s=i/28 # root to tip
  y=41.5-L*s; x=96.1+(preload+dx)*s*s*(3-s)/2
  pts.append((x,y))
 pts.append((96.6+dx,12.0))
 return poly([(x-t/2,y) for x,y in pts]+[(x+t/2,y) for x,y in pts[::-1]],24.0,25.0)
# fixed anchor proxy, union to frame only after proof of clearances; not production attachment.
anchor=box(95.65,96.5,41.0,42.8,23.65,25.2)
# spring tip intentionally meets/overlaps bolt; anchor intentionally holds root. Model spring/bolt as independent parts.
others={n:p for n,p in base.items() if n not in ['cradle','top_skin']}
F=['fascia','fascia_slider','port_insert_PROXY']
check={'scope':'r08-A top panel catch pilot on exact r07 exports; no other panel retainers or physical qualification','parameters_mm':{'travel':travel,'spring_length':L,'spring_thickness':t,'spring_width':w,'spring_preload':preload},'valid':{n:p.val().isValid() for n,p in {'frame':frame,'panel':panel,'bolt':bolt,'anchor':anchor,'spring':spring(0)}.items()},'locked_overlaps':{},'actuation':[],'withdrawal_locked':[],'released_sweep':{},'insertion_ramp':[],'spring_clearance':[],'dock_corridors':{},'frame_removed_mm3':round(vol(base['cradle'])-vol(frame),4),'panel_removed_mm3':round(vol(base['top_skin'])-vol(panel),4)}
check['locked_overlaps']={'frame|panel':ov(frame,panel),'bolt|frame':ov(bolt,frame),'bolt|panel':ov(bolt,panel),'anchor|panel':ov(anchor,panel),'anchor|frame':ov(anchor,frame),'bolt|anchor':ov(bolt,anchor)}
check['locked_other_hits']={n:hits(p,others) for n,p in {'bolt':bolt,'anchor':anchor,'spring':spring(0)}.items()}
obs={**others,'frame':frame,'panel':panel,'anchor':anchor}; obs={k:v for k,v in obs.items() if k not in F}
for i in range(17):
 dx=round(travel*i/16,3); b=bolt.translate((dx,0,0));sp=spring(dx)
 check['actuation'].append({'dx':dx,'hits':hits(b,obs)})
 check['spring_clearance'].append({'dx':dx,'hits':hits(sp,{k:v for k,v in obs.items() if k!='anchor'}),'tip_overlap_mm3':ov(sp,b),'nominal_tip_side_gap_mm':round((96.6+dx-t/2)-(96.4+dx),6)})
for d in [.1,.3,.5,1,2]:check['withdrawal_locked'].append({'pull_mm':d,'overlap_mm3':ov(panel.translate((0,-d,0)),bolt)})
# Full unnotched panel section swept forward; this is conservative for the notched part.
# Use actual unperforated top skin as sweep by translating its exact constant section through 441 mm.
# Intersect a 1mm axial section, extrude it along y using exact original outer boundary via baseline r07 profile.
from shapely.geometry import box as rect
from shapely.ops import unary_union
q=unary_union([rect(-90,24.6,90,27.5),Polygon([(89,24.7),(92,24.7),(94.5,22.8),(94.5,26.0),(92,25.5),(89,25.5)]),Polygon([(-89,24.7),(-92,24.7),(-94.5,22.8),(-94.5,26.0),(-92,25.5),(-89,25.5)])])
sweep=cq.Workplane('XZ',origin=(0,218,0)).polyline(list(q.exterior.coords)[:-1]).close().extrude(441)
check['released_sweep']=hits(sweep,{**{k:v for k,v in obs.items() if k!='panel'},'bolt':bolt.translate((travel,0,0)),'spring':spring(travel)})
# Simulate incoming leading edge across the catch; sample transverse motion via bisection of overlap.
# Only the hook interaction is solved here; physical cam force, friction and automatic return are unverified.
for lead in [4.5,5,5.5,6,6.5,7,7.5,8,8.5,9,9.5,10,12,218]:
 moving=panel.translate((0,lead-218,0));lo,hi=0.,travel
 if ov(moving,bolt)<=1e-5: hi=0.
 elif ov(moving,bolt.translate((hi,0,0)))>1e-5:hi=None
 else:
  for _ in range(12):
   mid=(lo+hi)/2
   if ov(moving,bolt.translate((mid,0,0)))>1e-5:lo=mid
   else:hi=mid
 check['insertion_ramp'].append({'leading_edge_y_mm':lead,'minimum_retraction_mm':None if hi is None else round(hi,4)})
# Actual eight r07 docking strips: check new fixed solids and removed material against key envelopes.
import sys
sys.path.insert(0,str(B));import rail_grid as r
for n,k in r.KEYS.items():
 key=r.xz(k,12,391)
 check['dock_corridors'][n]={f'{i},{j}:{m}':v for i,j in r.CASES for m,p in {'bolt':bolt,'bolt_released':bolt.translate((travel,0,0)),'spring_released':spring(travel),'anchor':anchor}.items() if (v:=ov(key,p.translate((i*r.PX,0,j*r.PZ))))>1e-5}
# Caddy/board extraction previously clear; frame only loses material. Check new solids along sampled paths.
check['caddy_samples']=[{'pull':d,'hits':{f'{n}|{m}':v for n in ['caddy','board_envelope_PROXY','rear_plate_PROXY'] for m,s in {'bolt':bolt,'anchor':anchor,'spring':spring(0)}.items() if (v:=ov(base[n].translate((0,-d,0)),s))>1e-5}} for d in [0,1,5,15,40,100,180,240]]
# Analytical spring sensitivity: small-deflection elastic tip load, no friction or stress concentrations.
check['spring_estimates']=[{'thickness_mm':tt,'k_N_per_mm':round(E*w*tt**3/(4*L**3),4),'locked_force_N':round(E*w*tt**3/(4*L**3)*preload,4),'release_force_N':round(E*w*tt**3/(4*L**3)*(preload+travel),4),'root_stress_MPa':round(1.5*E*tt*(preload+travel)/L**2,2)} for tt in [.3,.4,.5]]
check['spring_estimate_caveats']='Ideal cantilever, E=193 GPa assumed, tip deflection/length=0.132; no specific alloy/temper, fatigue, yield, friction or physical test. Low preload may not overcome friction.'
(P/'checks.json').write_text(json.dumps(check,indent=2)+'\n')
# Export exact mechanism + frame/skin coupon cropped from real solids.
parts={'cradle_pilot':frame,'top_skin_pilot':panel,'bolt':bolt,'spring_locked_PROXY':spring(0),'spring_released_PROXY':spring(travel),'anchor_PROXY':anchor}
clip=box(80,100.2,0,50,20.7,27.5)
parts.update(frame_coupon=frame.intersect(clip),skin_coupon=panel.intersect(clip))
for n,p in parts.items():
 for ext in ['step','stl']:cq.exporters.export(p,str(O/f'{n}.{ext}'))
colors={'frame_coupon':(.26,.29,.33),'skin_coupon':(.78,.18,.12),'bolt':(.96,.61,.1),'anchor_PROXY':(.55,.58,.6),'spring':(.65,.7,.73)}
for label,dx,dy in [('locked',0,0),('released',travel,0),('withdrawn',travel,-20)]:
 a=cq.Assembly(name=label)
 for n,p in {'frame_coupon':parts['frame_coupon'],'skin_coupon':parts['skin_coupon'].translate((0,dy,0)),'bolt':bolt.translate((dx,0,0)),'anchor_PROXY':anchor,'spring':spring(dx)}.items():a.add(p,name=n,color=cq.Color(*colors[n]))
 a.save(str(P/f'{label}.step'))
print(json.dumps({k:v for k,v in check.items() if k not in ['actuation','spring_clearance','caddy_samples']},indent=2),flush=True)
