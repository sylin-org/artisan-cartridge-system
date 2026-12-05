"""ACS form reconciliation B experiment, millimetres. Uses the exact r04 STEP inputs.
Run python build.py. Not a manufacturing release. All changed geometry is modeled, not image generated.
"""
from pathlib import Path
import itertools,json,math
import cadquery as cq
import rail_grid as rail
P=Path(__file__).resolve().parent; O=P/'parts'; O.mkdir(exist_ok=True)
def box(x0,x1,y0,y1,z0,z1): return cq.Workplane('XY').box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,y0,z0))
def yz(p,x0,x1):return cq.Workplane('YZ',origin=(x0,0,0)).polyline(p).close().extrude(x1-x0)
def volume(p):return sum(s.Volume() for s in p.solids().vals())
def overlap(a,b):
 A=a.val().BoundingBox(); B=b.val().BoundingBox()
 if any(getattr(A,k+'max')<=getattr(B,k+'min')+1e-6 or getattr(B,k+'max')<=getattr(A,k+'min')+1e-6 for k in 'xyz'):return 0
 return round(volume(a.intersect(b)),6)
def loft(sections):
 w=cq.Workplane('XY'); old=0
 for z,points in sections:w=w.workplane(offset=z-old).polyline(points).close();old=z
 return w.loft(ruled=True,combine=True)
base={p.stem:cq.importers.importStep(str(p)) for p in (P/'inputs').glob('*.step') if 'coupon' not in p.stem}
# Equal width/depth cutback at each level: 45 degrees in the XY section.
# Transition at upper and lower bevels narrows the cutback without changing the angle.
levels=[(-27.5,-24,10),(-22,-32,18),(-16,-35,23),(18,-29,23),(23,-26,16),(27.5,-20,10)]
def outline(y,w):return [(-107,y), (100-w,y), (100,y+w), (100,20), (-110,20),(-110,y+3)]
contract=loft([(z,outline(y,w)) for z,y,w in levels])
outer=contract.intersect(box(-112,101,-40,-4,-28,28))
# Preserve the original rear guides; trim only to the revised exterior envelope.
nose=outer.cut(box(-106,76,-24,1,-20,20))
back=base['fascia'].intersect(box(-112,101,-17,20,-28,28)).intersect(contract)
fascia=nose.union(back)
fascia=fascia.cut(box(-100.8,100.8,-20.35,-4,-28,-23.65))
# Restore the exact r04 rearward interface envelope: new external mass is confined
# to the front of y=-12 except for material already present in the original fascia.
fascia=fascia.intersect(box(-112,101,-40,-12,-28,28).union(base['fascia']))
# Existing front-access slider and its 5 mm transverse movement, not an invented new latch.
fascia=fascia.cut(box(-95,-65,-40,-19,10,23.5)).cut(box(-91,-64,-23,.1,19.6,23.6))
# Shield the lower part of the release pocket without fouling the sliding arm.
fascia=fascia.union(box(-109,-64,-21,-19.5,10,19.5))
# Upper baffle shields the recess while leaving the moving arm corridor clear.
fascia=fascia.union(box(-96,-64,-21,-19.5,21.6,23.4))
# New recessed connectivity bay. Insert follows the face slope, with recessed lip.
bay=yz([(-42,-15),(-42,-1),(-25,-1),(-25,-15)],-99,13)
fascia=fascia.cut(bay)
insert=yz([(-32.0,-13.7),(-29.8,-2.3),(-27.0,-2.3),(-29.2,-13.7)],-97.5,11.5)
# Cut illustrative connector mouths in the insert. No actual connectors implied.
for a,b,z0,z1 in [(-90,-78,-9.7,-6.4),(-65,-49,-10.8,-5.7),(-37,-21,-10.8,-5.7)]:insert=insert.cut(box(a,b,-35,-29.3,z0,z1))
insert=insert.cut(cq.Workplane('XZ',origin=(0,-34,0)).center(-8,-8).circle(2.8).extrude(-4.7))
# Two finish regions of the same fascia, not separate validated mechanical parts.
mask=cq.Workplane('XY',origin=(0,0,-28)).polyline([(77,-40),(102,-40),(102,20),(93,20)]).close().extrude(56)
cheek=fascia.intersect(mask);red=fascia.cut(mask)
# Replace the existing vertical side perforations with a slanted grille, entirely inside the
# same side-wall region. Fill only the original cut volume, then cut the new slots.
frame=base['cradle']
for y in range(125,200,6):
 for x0,x1 in [(-110,-100.5),(100.5,110)]:frame=frame.union(box(x0,x1,y,y+3,-8,8))
for y in range(125,190,6):
 for x0,x1 in [(-111,-100),(100,111)]:
  frame=frame.cut(yz([(y,-10),(y+3,-10),(y+15,10),(y+12,10)],x0,x1))
# Narrow fixed transition baffle, above the caddy rail envelope.
# Does not extend across the 45-degree moving cheek or relocate controls.
spine=base['status_spine'].union(yz([(-18,-12.5),(-18,16),(-14,24),(0,24),(0,-12.5)],100.15,101.4))
parts=dict(base);parts['fascia']=fascia;parts['port_insert_PROXY']=insert;parts['cradle']=frame;parts['status_spine']=spine
colors=json.loads((P/'inputs/poses.json').read_text())['colors'];colors.update(fascia=(.66,.035,.025),cradle=(.14,.16,.18),top_skin=(.21,.23,.26),bottom_skin=(.15,.17,.19),status_spine=(.09,.11,.13),port_insert_PROXY=(.035,.04,.045),fascia_slider=(.24,.25,.27),caddy=(.46,.51,.56))
F=['fascia','port_insert_PROXY','fascia_slider'];T=['caddy','board_envelope_PROXY','rear_plate_PROXY'];S=[n for n in parts if n not in F+T+['caddy_release']]
def coll(moving,static):return {f'{n}|{m}':v for n,p in moving.items() for m,q in static.items() if (v:=overlap(p,q))>1e-5}
# The original r04 actuator keeper and internal geometry are unchanged, but the new fascia is tested again.
checks={'scope':'r04 fascia correction B; r05A surfaces and r05B caddy not integrated','valid':{n:p.val().isValid() for n,p in parts.items()},'fascia_solid_count':len(fascia.solids().vals()),'finish_partition_volume_error_mm3':round(abs(volume(fascia)-volume(red)-volume(cheek)),6),'locked':{},'actuation':[],'released_fascia':[],'locked_withdrawal':[],'released_caddy':[]}
for n,m in itertools.combinations(parts,2):
 if n not in F+['cradle','status_spine'] and m not in F+['cradle','status_spine']:continue
 v=overlap(parts[n],parts[m]);
 if v>1e-5:checks['locked'][f'{n}|{m}']=v
for x in range(6):checks['actuation'].append({'mm':x,'hits':coll({'slider':parts['fascia_slider'].translate((x,0,0))},{n:parts[n] for n in parts if n!='fascia_slider'})})
for draw in [0,.5,1,2,4,8,12,20,35,55,75]:
 for state,x in [('released',5),('locked',0)]:
  if state=='locked' and draw not in [.5,1,2]:continue
  moving={n:parts[n].translate((x if n=='fascia_slider' else 0,-draw,0)) for n in F}
  checks['released_fascia' if state=='released' else 'locked_withdrawal'].append({'mm':draw,'hits':coll(moving,{n:parts[n] for n in parts if n not in F})})
for draw in [0,1,5,15,40,100,180,240]:
 moving={n:parts[n].translate((0,-draw,0)) for n in T}; fixed={n:parts[n] for n in S};fixed['caddy_release']=parts['caddy_release'].translate((0,0,-5));checks['released_caddy'].append({'mm':draw,'hits':coll(moving,fixed)})
checks['external_key_corridors']={}
for n,k in rail.KEYS.items():
 sweep=rail.xz(k,12,391)
 checks['external_key_corridors'][n]={f'{i},{j}:{m}':v for i,j in rail.CASES for m,p in parts.items() if (v:=overlap(sweep,p.translate((i*rail.PX,0,j*rail.PZ))))>1e-5}
checks['cradle_solid_count']=len(frame.solids().vals());checks['spine_solid_count']=len(spine.solids().vals())
checks['fascia_dimensions_mm']={k:round(getattr(fascia.val().BoundingBox(),k),5) for k in ['xmin','xmax','ymin','ymax','zmin','zmax']};checks['parameters']={'levels_z_front_y':levels,'right_plan_cutback_width_mm':23,'right_plan_cutback_depth_mm':23,'nominal_section_angle_deg':45,'F0_y_mm':0,'nominal_core_mm':[220,220,55]}
(P/'checks.json').write_text(json.dumps(checks,indent=2));print(json.dumps(checks,indent=2),flush=True)
# Exact STEP/STL exports. Two finish meshes only for render; assembly retains one physical fascia.
for n,p in {**parts,'fascia_red_finish':red,'fascia_dark_finish':cheek}.items():
 for ext in ['step','stl']:cq.exporters.export(p,str(O/f'{n}.{ext}'))
for name,draw,t in [('assembled',0,0),('service',145,100)]:
 a=cq.Assembly(name=name)
 for n,p in parts.items():
  off=(5 if draw and n=='fascia_slider' else 0,-draw if n in F else -t if n in T else 0,-5 if t and n=='caddy_release' else 0)
  a.add(p.translate(off),name=n,color=cq.Color(*colors[n]))
 a.save(str(P/f'{name}.step'))
(P/'colors.json').write_text(json.dumps(colors,indent=2))
