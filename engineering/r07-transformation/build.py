"""ACS r07 four forward-sliding skins experiment. mm, +y rear, F0=0.
Exact r06B inputs. Unqualified design; no physical or cable tests.
"""
from pathlib import Path
import json,itertools
import cadquery as cq
from shapely.geometry import Polygon,box as rect
from shapely.affinity import scale,translate
from shapely.ops import unary_union
import rail_grid as r
P=Path(__file__).resolve().parent; O=P/'parts'; O.mkdir(exist_ok=True)
def load(p):return cq.importers.importStep(str(p))
def box(x0,x1,y0,y1,z0,z1):return cq.Workplane('XY').box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,y0,z0))
def vol(a):return sum(s.Volume() for s in a.solids().vals())
def ov(a,b):
 A,B=a.val().BoundingBox(),b.val().BoundingBox()
 if any(getattr(A,k+'max')<=getattr(B,k+'min')+1e-6 or getattr(B,k+'max')<=getattr(A,k+'min')+1e-6 for k in 'xyz'):return 0.
 return round(vol(a.intersect(b)),6)
def solid(p,y,L):
 if p.geom_type!='Polygon':
  return cq.Workplane(obj=cq.Compound.makeCompound([solid(q,y,L).val() for q in p.geoms if q.area>1e-8]))
 a=r.xz(p,y,L)
 for h in p.interiors:a=a.cut(r.xz(Polygon(h),y,L))
 return a
def hits(a,b):return {n+'|'+m:v for n,p in a.items() for m,q in b.items() if (v:=ov(p,q))>1e-5}
base={p.stem:load(p) for p in (P/'inputs').glob('*.step') if 'finish' not in p.stem}
# Keep the r05A top and mirrored bottom profiles; reinforce nose above its skin pocket.
top=unary_union([rect(-90,24.6,90,27.5),Polygon([(89,24.7),(92,24.7),(94.5,22.8),(94.5,26.0),(92,25.5),(89,25.5)]),Polygon([(-89,24.7),(-92,24.7),(-94.5,22.8),(-94.5,26.0),(-92,25.5),(-89,25.5)])])
bottom=scale(top,yfact=-1,origin=(0,0))
# Retain original side panel height and trim the narrow capture ribs inward extent to keep LEDs.
side=unary_union([rect(108,-12,110,12),Polygon([(108,9),(107,9),(105.5,7.8),(105.5,11.2),(107,10),(108,10)]),Polygon([(108,-9),(107,-9),(105.5,-7.8),(105.5,-11.2),(107,-10),(108,-10)])])
profiles={'top_skin':top,'bottom_skin':bottom,'right_skin':side,'left_skin':scale(side,xfact=-1,origin=(0,0))}
# rear 1.5 mm stop region, retained front release is a pending design
L=218.; clear=.25
pockets={n:q.buffer(clear,quad_segs=6) for n,q in profiles.items()}
skins={n:solid(q,0,L) for n,q in profiles.items()}
# Side skins expose matching diagonal openings; do not rely on side vents for dense colony cooling.
for y in range(125,190,6):
 for n,x0,x1 in [('right_skin',104.9,111),('left_skin',-111,-104.9)]:
  cutter=cq.Workplane('YZ',origin=(x0,0,0)).polyline([(y,-10),(y+3,-10),(y+15,10),(y+12,10)]).close().extrude(x1-x0)
  skins[n]=skins[n].cut(cutter)
frame=base['cradle']; spine=base['status_spine']
# Add independent rear stops; then cut matching slots only through forward travel corridor.
# The underside nose gets local reinforcement above the panel before pocket subtraction.
# Central latch corridor excluded to preserve full press travel.
frame=frame.union(box(-90,-8,-18,8,-24,-22.75)).union(box(8,90,-18,8,-24,-22.75))
# Reinforced rear stop strips occupy only the panel tracks. Connect to existing side members by ledges.
frame=frame.union(box(-95,95,218.3,220,24,27.5)).union(box(-95,95,218.3,220,-27.5,-24))
for n,q in pockets.items():frame=frame.cut(solid(q,-45,L+45+.2))
# side passage through fixed spine, while power control is reoriented on the lower forward face.
spine=spine.cut(solid(pockets['right_skin'],-45,45.1))
# Candidate front-facing side-spine control in the lower non-skin band; original side proxy replaced.
# Use a small front pad attached to existing spine and a 3 mm radius button proxy.
# x width is deliberately limited by the existing fixed spine, no incursion into fascia.
pad=box(103.2,109.7,-24,-10,-22.5,-13.5)
spine=spine.union(pad)
button=cq.Workplane('XZ',origin=(105.6,-24,-18)).circle(2.8).extrude(.7)
# Relieve the fascia interior along the nose reinforcement's forward withdrawal corridor.
relief=box(-90.25,-7.75,-18.25,20,-24.25,-22.50).union(box(7.75,90.25,-18.25,20,-24.25,-22.50))
fascia=base['fascia'].cut(relief)
parts={**base,**skins,'cradle':frame,'status_spine':spine,'power_button_PROXY':button,'fascia':fascia}
F=['fascia','fascia_slider','port_insert_PROXY']; T=['caddy','board_envelope_PROXY','rear_plate_PROXY']; N=list(skins)
checks={'scope':'r07 candidate four forward sliding panels, exact r06B inputs; no axial latch hardware, material/thermal or physical qualification','valid':{n:p.val().isValid() for n,p in parts.items()},'solid_counts':{n:len(p.solids().vals()) for n,p in parts.items()},'locked_overlaps':{},'front_sweeps':{},'fascia_motion':[],'caddy_motion':[],'caddy_press':[],'external_key_corridors':{},'skin_section_capture':{},'skin_rear_stop_probe':{},'fascia_actuation':[],'locked_fascia_probe':[],'grid_skin_sweeps':{}}
# all pair checks
for a,b in itertools.combinations(parts,2):
 v=ov(parts[a],parts[b]);
 if v>1e-5:checks['locked_overlaps'][a+'|'+b]=v
# Conservative continuous linear corridor: full unperforated panel section swept from seated to fully removed.
# Check all non-moving solids after removing fascia; other panels stay seated.
for n,q in profiles.items():
 sweep=solid(q,-L-5,2*L+5)
 checks['front_sweeps'][n]=hits({n:sweep},{k:p for k,p in parts.items() if k not in F+[n]})
 checks['skin_rear_stop_probe'][n]=hits({n:skins[n].translate((0,2,0))},{'cradle':frame})
for dx in range(6):
 checks['fascia_actuation'].append({'mm':dx,'hits':hits({'slider':parts['fascia_slider'].translate((dx,0,0))},{n:p for n,p in parts.items() if n!='fascia_slider'})})
for d in [.5,1,2]:
 checks['locked_fascia_probe'].append({'mm':d,'hits':hits({n:parts[n].translate((0,-d,0)) for n in F},{n:p for n,p in parts.items() if n not in F})})
for n,q in profiles.items():
 sweep=solid(q,-L-5,2*L+5)
 for i,j in r.CASES:
  key=f'{i},{j}:{n}'; shifted=sweep.translate((i*r.PX,0,j*r.PZ)); obs={f'{a},{b}:{m}':p.translate((a*r.PX,0,b*r.PZ)) for a,b in r.CASES if (a,b)!=(i,j) for m,p in parts.items()}
  obs.update({f'key:{k}':r.xz(p,12,195) for k,p in r.KEYS.items()})
  checks['grid_skin_sweeps'][key]=hits({key:shifted},obs)
for d in [0,1,5,12,35,55,75]:
 m={n:parts[n].translate((5 if n=='fascia_slider' else 0,-d,0)) for n in F};checks['fascia_motion'].append({'mm':d,'hits':hits(m,{n:p for n,p in parts.items() if n not in F})})
for d in [0,1,5,15,40,100,180,240]:
 m={n:parts[n].translate((0,-d,0)) for n in T};fixed={n:p for n,p in parts.items() if n not in F+T+['caddy_release']};fixed['caddy_release']=parts['caddy_release'].translate((0,0,-5));checks['caddy_motion'].append({'mm':d,'hits':hits(m,fixed)})
for z in [0,1,2,3,4,5]:checks['caddy_press'].append({'mm':z,'hits':hits({'release':parts['caddy_release'].translate((0,0,-z))},{n:p for n,p in parts.items() if n not in F+['caddy_release']})})
for n,k in r.KEYS.items():
 sweep=r.xz(k,12,391)
 checks['external_key_corridors'][n]={f'{i},{j}:{m}':v for i,j in r.CASES for m,p in parts.items() if (v:=ov(sweep,p.translate((i*r.PX,0,j*r.PZ))))>1e-5}
from shapely.affinity import affine_transform
half=r.K.intersection(rect(-10,0,10,10)); internal=[affine_transform(half,(0,s,1,0,s*98,-19)).buffer(.25) for s in [-1,1]]
section=r.SECTION.difference(unary_union(internal+list(pockets.values())))
for n,q in profiles.items():checks['skin_section_capture'][n]={k:round(translate(q,xoff=x,yoff=z).intersection(section).area,6) for k,(x,z) in {'up':(0,1),'down':(0,-1),'left':(-1,0),'right':(1,0)}.items()}
(P/'checks.json').write_text(json.dumps(checks,indent=2)+'\n');print(json.dumps(checks,indent=2),flush=True)
if '--export' in __import__('sys').argv:
 colors=json.loads((P/'inputs/colors.json').read_text());colors.update(top_skin=[.18,.2,.23],bottom_skin=[.18,.2,.23],left_skin=[.18,.2,.23],right_skin=[.18,.2,.23])
 (P/'colors.json').write_text(json.dumps(colors,indent=2))
 for n,p in parts.items():
  for ext in ['step','stl']:cq.exporters.export(p,str(O/f'{n}.{ext}'))
 # Update finish meshes to reflect relief; these are not physical separate parts.
 for n in ['fascia_red_finish','fascia_dark_finish']:
  p=load(P/'inputs'/f'{n}.step').cut(relief);cq.exporters.export(p,str(O/f'{n}.stl'))
 for name,draw in [('assembled',0),('skins_withdrawn',95)]:
  a=cq.Assembly(name=name)
  for n,p in parts.items():
   off=(5 if draw and n=='fascia_slider' else 0,-245 if draw and n in F else -draw if n in N else 0,0)
   a.add(p.translate(off),name=n,color=cq.Color(*colors[n]))
  a.save(str(P/f'{name}.step'))
