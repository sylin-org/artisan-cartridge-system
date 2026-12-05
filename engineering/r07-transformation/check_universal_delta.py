"""Conservative added-volume regression relative to recorded r06B samples.
New cradle/spine volumes are bounded by the added boxes; later cuts cannot add matter.
This is not a full independent re-run of every unchanged r06B solid pair.
"""
from pathlib import Path
import sys,json,cadquery as cq
P=Path(__file__).resolve().parent
U=Path(sys.argv[1]); O=P/'parts'
def load(p):return cq.importers.importStep(str(p)).val()
def box(x0,x1,y0,y1,z0,z1):return cq.Workplane('XY').box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,y0,z0)).val()
def overlap(a,b):
 A,B=a.BoundingBox(),b.BoundingBox()
 if any(getattr(A,k+'max')<=getattr(B,k+'min')+1e-6 or getattr(B,k+'max')<=getattr(A,k+'min')+1e-6 for k in 'xyz'):return 0
 return round(a.intersect(b).Volume(),6)
old=json.loads((P/'inputs/r06B_universal_checks.json').read_text())
add={'nose_left_bound':box(-90,-8,-18,8,-24,-22.75),'nose_right_bound':box(8,90,-18,8,-24,-22.75),'rear_top_bound':box(-95,95,218.3,220,24,27.5),'rear_bottom_bound':box(-95,95,218.3,220,-27.5,-24),'spine_pad_bound':box(103.2,109.7,-24,-10,-22.5,-13.5)}
add.update({n:load(O/(n+'.step')) for n in ['top_skin','bottom_skin','left_skin','right_skin','power_button_PROXY']})
checks={'scope':'conservative added-volume test, relies on recorded r06B sample results; no physical or cable qualification','configurations':{}}
for name in ['mini_pc','sbc_carrier']:
 assert not old[name]['locked_enclosure_hits'] and all(not x['hits'] for x in old[name]['withdrawal'])
 parts={p.stem:load(p) for p in U.glob(name+'_*.step')};parts['tray']=load(U/'universal_tray.step')
 def hits(dx):return {a+'|'+b:v for a,p in parts.items() for b,q in add.items() if (v:=overlap(p.translate((0,-dx,0)),q))>1e-5}
 checks['configurations'][name]={'seated_added_volume_hits':hits(0),'withdrawal':[{'mm':d['mm'],'added_volume_hits':hits(d['mm'])} for d in old[name]['withdrawal']]}
 print(name,checks['configurations'][name],flush=True)
(P/'universal_delta_checks.json').write_text(json.dumps(checks,indent=2)+'\n')
