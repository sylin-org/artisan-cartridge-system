"""Reimport the exported central latch solids; check additions against actual r07 inputs."""
from pathlib import Path
import argparse,json,sys
import cadquery as cq
P=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--baseline',type=Path,required=True);args=ap.parse_args();B=args.baseline

def load(p):return cq.importers.importStep(str(p)).val()
def ov(a,b):
 A,B=a.BoundingBox(),b.BoundingBox()
 if any(getattr(A,k+'max')<=getattr(B,k+'min')+1e-7 or getattr(B,k+'max')<=getattr(A,k+'min')+1e-7 for k in 'xyz'):return 0.
 return round(sum(s.Volume() for s in a.intersect(b).Solids()),7)
parts={p.stem:load(p) for p in (P/'central_parts').glob('*.step')}
base={p.stem:load(p) for p in (B/'parts').glob('*.step')}
frame,panel,bolt=map(parts.get,['cradle_pilot','top_skin_pilot','bolt'])
anchor=parts['anchor_PROXY']; sl=parts['spring_locked_PROXY'];sr=parts['spring_released_PROXY'];br=bolt.translate((0,0,-1.8));
new={'bolt':bolt,'anchor':anchor,'spring':sl};released={'bolt':br,'anchor':anchor,'spring':sr}
# Compare frame and skin against baseline, including additions introduced by any boolean artifact.
checks={'scope':'independent STEP re-import and added-volume regression; does not qualify complete caddy/cabling or load','valid':{k:v.isValid() for k,v in parts.items()},'frame_added_volume_mm3':round(frame.cut(base['cradle']).Volume(),7),'skin_added_volume_mm3':round(panel.cut(base['top_skin']).Volume(),7),'locked_pull_1mm_overlap_mm3':ov(panel.translate((0,-1,0)),bolt),'locked_pair_overlap':{'panel|bolt':ov(panel,bolt),'frame|bolt':ov(frame,bolt),'frame|panel':ov(frame,panel),'spring|bolt':ov(sl,bolt)},'released_panel_samples':[],'universal':{},'captivity_probes':{}}
# New bolt/leaf collision only; frame/panel change is subtractive, prior r07 checks remain applicable to unchanged geometry.
for d in [0,1,5,15,40,100,180,223]:
 p=panel.translate((0,-d,0));checks['released_panel_samples'].append({'pull_mm':d,'hits':{k:v for k,q in {'frame':frame,**released}.items() if (v:=ov(p,q))>1e-5}})
for name in ['mini_pc','sbc_carrier']:
 u={p.stem:load(p) for p in (B/'universal_inputs').glob(name+'_*.step')};u['tray']=load(B/'universal_inputs/universal_tray.step')
 checks['universal'][name]=[{'pull_mm':d,'hits':{a+'|'+b:v for a,p in u.items() for b,q in new.items() if (v:=ov(p.translate((0,-d,0)),q))>1e-5}} for d in [0,5,20,50,100,150,200,225]]
# Deliberate negative probes: geometric stops not present. Spring is not a hard stop.
for name,delta in {'forward_2mm':(0,-2,0),'up_0.6mm':(0,0,.6),'down_2.5mm':(0,0,-2.5),'side_1mm':(1,0,0),'rear_1mm':(0,1,0)}.items():
 checks['captivity_probes'][name]={'frame_interference_mm3':ov(bolt.translate(delta),frame),'top_panel_interference_mm3':ov(bolt.translate(delta),panel)}
(P/'export_checks.json').write_text(json.dumps(checks,indent=2)+'\n');print(json.dumps(checks,indent=2))
