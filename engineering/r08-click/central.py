"""ACS r08-B under-panel catch, top panel only. Exact r07 inputs; mm.
Spring is a beam-deflection clearance proxy. Guide retention, load and human tests pending.
"""
import argparse,json,math,sys
from pathlib import Path
import cadquery as cq
from shapely.geometry import Polygon,box as rect
from shapely.ops import unary_union
P=Path(__file__).resolve().parent;O=P/'central_parts';O.mkdir(exist_ok=True)
ap=argparse.ArgumentParser();ap.add_argument('--baseline',type=Path,default=P/'inputs/r07');args=ap.parse_args();B=args.baseline

def box(x0,x1,y0,y1,z0,z1):return cq.Workplane('XY').box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,y0,z0))
def load(p):return cq.importers.importStep(str(p))
def vol(a):return sum(s.Volume() for s in a.solids().vals())
def ov(a,b):
 A,B=a.val().BoundingBox(),b.val().BoundingBox()
 if any(getattr(A,k+'max')<=getattr(B,k+'min')+1e-7 or getattr(B,k+'max')<=getattr(A,k+'min')+1e-7 for k in 'xyz'):return 0.
 return round(vol(a.intersect(b)),7)
def hits(a,b):return {n:v for n,p in b.items() if (v:=ov(a,p))>1e-5}
base={p.stem:load(p) for p in (B/'parts').glob('*.step')}
XOFF=-30.; travel=1.8; E=193000.; t=.4; width=5.; L=28.; preload=.6
# Bolt is supported in the front crossbar; leaf bears against its lower face.
# Ramp faces incoming (+y) panel; rear face resists forward extraction.
bolt=box(64,74,0,10,22.4,24.15).union(box(67.8,74,9.8,15,22.4,24.15)).union(cq.Workplane('YZ',origin=(66,0,0)).polyline([(4,24.0),(6.2,25.6),(9,25.6),(9,24.0)]).close().extrude(6))
# Blind notch (leaves 1.4mm of original top surface). Rear wall is retaining face.
bolt=bolt.translate((XOFF,0,0))
notch=box(65.7,72.3,3.75,9.35,24.35,26.1).translate((XOFF,0,0))
panel=base['top_skin'].cut(notch)
# Main vertical stroke and under-panel spring channel; top rail interfaces unaffected.
bolt_pocket=box(63.75,74.25,-.05,10.25,20.35,24.4).union(box(67.55,74.25,9.55,15.25,20.35,24.4)).union(box(65.75,72.25,3.75,9.25,24.0,25.85))
leaf_pocket=box(35.5,69.25,9.75,15.25,20.0,23.3)
pocket=bolt_pocket.union(leaf_pocket).translate((XOFF,0,0))
frame=base['cradle'].cut(pocket)
# Fixed root nominal x=38, tip at 66. Free-tip center z=22.8; assembled center z=22.2.
# Beam envelope is discretized; flat tip extension ensures nominal contact under slider.
def spring(d):
 pts=[]
 for i in range(29):
  s=i/28; x=38+L*s; z=22.8-(preload+d)*s*s*(3-s)/2;pts.append((x,z))
 pts.append((69,22.2-d))
 section=[(x,z-t/2) for x,z in pts]+[(x,z+t/2) for x,z in pts[::-1]]
 return cq.Workplane('XZ',origin=(0,15,0)).polyline(section).close().extrude(width).translate((XOFF,0,0))
anchor=box(36,39,10,15,21.9,23.05).translate((XOFF,0,0))
F=['fascia','fascia_slider','port_insert_PROXY'];T=['caddy','board_envelope_PROXY','rear_plate_PROXY'];others={n:p for n,p in base.items() if n not in ['cradle','top_skin']}
obs={**others,'cradle':frame,'top_skin':panel,'anchor_PROXY':anchor};
q=unary_union([rect(-90,24.6,90,27.5),Polygon([(89,24.7),(92,24.7),(94.5,22.8),(94.5,26.0),(92,25.5),(89,25.5)]),Polygon([(-89,24.7),(-92,24.7),(-94.5,22.8),(-94.5,26.0),(-92,25.5),(-89,25.5)])]);sweep=cq.Workplane('XZ',origin=(0,218,0)).polyline(list(q.exterior.coords)[:-1]).close().extrude(441)
checks={'scope':'central top-panel catch alternative; actual r07 exports; frame loses material; not a complete retained cassette or four-surface implementation','parameters_mm':{'x_offset':XOFF,'travel':travel,'spring_length':L,'spring_thickness':t,'spring_width':width,'preload':preload,'nominal_vertical_release_margin':.8},'valid':{n:p.val().isValid() for n,p in {'frame':frame,'panel':panel,'bolt':bolt,'spring':spring(0),'anchor':anchor}.items()},'locked_overlaps':{},'motion':[],'locked_pull':[],'ramp':[],'released_sweep':{},'fascia_samples':[],'caddy_samples':[],'dock_corridors':{},'tolerance_probes':[]}
for n,p in {'bolt':bolt,'spring':spring(0),'anchor':anchor}.items():checks['locked_overlaps'][n]=hits(p,{k:v for k,v in obs.items() if k!='anchor_PROXY'})
checks['locked_overlaps']['frame_panel_mm3']=ov(frame,panel)
for i in range(19):
 d=round(travel*i/18,3); b=bolt.translate((0,0,-d));sp=spring(d); checks['motion'].append({'press_mm':d,'bolt_hits':hits(b,{k:v for k,v in obs.items() if k not in F}),'spring_hits':hits(sp,{k:v for k,v in obs.items() if k not in F+['anchor_PROXY']}),'spring_bolt_overlap_mm3':ov(sp,b)})
for d in [.1,.3,.5,1,2]:checks['locked_pull'].append({'pull_mm':d,'overlap_mm3':ov(panel.translate((0,-d,0)),bolt)})
checks['released_sweep']=hits(sweep,{**{k:v for k,v in obs.items() if k not in F+['top_skin']},'bolt':bolt.translate((0,0,-travel)),'spring':spring(travel)})
for lead in [3.5,4,4.5,5,5.5,6,6.5,7,8,9,10,12,217,218]:
 moving=panel.translate((0,lead-218,0));lo,hi=0.,travel
 if ov(moving,bolt)<1e-5:hi=0.
 elif ov(moving,bolt.translate((0,0,-hi)))>1e-5:hi=None
 else:
  for _ in range(12):
   mid=(lo+hi)/2
   if ov(moving,bolt.translate((0,0,-mid)))>1e-5:lo=mid
   else:hi=mid
 checks['ramp'].append({'leading_edge_y_mm':lead,'minimum_press_mm':None if hi is None else round(hi,4)})
new={'bolt':bolt,'spring':spring(0),'anchor':anchor}
for d in [0,1,5,12,35,55,75]:checks['fascia_samples'].append({'pull_mm':d,'hits':{f'{n}|{k}':v for n in F for k,p in new.items() if (v:=ov(base[n].translate((5 if n=='fascia_slider' else 0,-d,0)),p))>1e-5}})
for d in [0,1,5,15,40,100,180,240]:checks['caddy_samples'].append({'pull_mm':d,'hits':{f'{n}|{k}':v for n in T for k,p in new.items() if (v:=ov(base[n].translate((0,-d,0)),p))>1e-5}})
sys.path.insert(0,str(B));import rail_grid as r
for n,k in r.KEYS.items():
 key=r.xz(k,12,391);checks['dock_corridors'][n]={f'{i},{j}:{m}':v for i,j in r.CASES for m,p in {**new,'bolt_pressed':bolt.translate((0,0,-travel)),'spring_pressed':spring(travel)}.items() if (v:=ov(key,p.translate((i*r.PX,0,j*r.PZ))))>1e-5}
for e in [-.4,-.2,0,.2,.4]:
 # relative vertical error (panel displaced upward/downward); isolated hook clearance and lock engagement, not whole-fit tolerance.
 pp=panel.translate((0,0,e));ss=sweep.translate((0,0,e));checks['tolerance_probes'].append({'panel_z_error_mm':e,'released_hook_overlap_mm3':ov(ss,bolt.translate((0,0,-travel))),'seated_hook_overlap_mm3':ov(pp,bolt),'locked_pull_1mm_overlap_mm3':ov(pp.translate((0,-1,0)),bolt)})
checks['pocket_to_external_pocket_mm']=round(min(rect(35.5+XOFF,20,74.25+XOFF,25.85).distance(p) for p in r.POCKETS),5)
checks['frame_removed_mm3']=round(vol(base['cradle'])-vol(frame),4);checks['panel_removed_mm3']=round(vol(base['top_skin'])-vol(panel),4)
checks['spring_estimates']=[{'thickness_mm':tt,'k_N_per_mm':round(E*width*tt**3/(4*L**3),4),'locked_force_N':round(E*width*tt**3/(4*L**3)*preload,4),'release_force_N':round(E*width*tt**3/(4*L**3)*(preload+travel),4),'root_stress_MPa':round(1.5*E*tt*(preload+travel)/L**2,2)} for tt in [.3,.4,.5]]
checks['spring_caveats']='Ideal elastic cantilever, E=193 GPa assumed; not a material approval, no friction, preload tolerance, fatigue, formed end stress or physical validation. Spring tip contact is modeled, anchor is a proxy; assembly and positive slider retention unresolved.'
(P/'central_checks.json').write_text(json.dumps(checks,indent=2)+'\n')
clip=box(32+XOFF,79+XOFF,0,45,19.5,27.5)
parts={'cradle_pilot':frame,'top_skin_pilot':panel,'bolt':bolt,'spring_locked_PROXY':spring(0),'spring_released_PROXY':spring(travel),'anchor_PROXY':anchor,'frame_coupon':frame.intersect(clip),'skin_coupon':panel.intersect(clip)}
for n,p in parts.items():
 for ext in ['step','stl']:cq.exporters.export(p,str(O/f'{n}.{ext}'))
colors={'frame_coupon':(.26,.29,.33),'skin_coupon':(.78,.18,.12),'bolt':(.96,.61,.1),'anchor_PROXY':(.55,.58,.6),'spring':(.65,.7,.73)}
for label,d,dy in [('locked',0,0),('released',travel,0),('withdrawn',travel,-20)]:
 a=cq.Assembly(name=label)
 for n,p in {'frame_coupon':parts['frame_coupon'],'skin_coupon':parts['skin_coupon'].translate((0,dy,0)),'bolt':bolt.translate((0,0,-d)),'anchor_PROXY':anchor,'spring':spring(d)}.items():a.add(p,name=n,color=cq.Color(*colors[n]))
 a.save(str(P/f'central_{label}.step'))
print(json.dumps(checks,indent=2),flush=True)
