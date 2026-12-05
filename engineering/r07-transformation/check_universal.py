"""Cross-revision rigid geometry regression for existing r05B universal caddy.
Usage: python check_universal.py path/to/r05B/parts
Not a physical or cable-clearance test.
"""
from pathlib import Path
import sys,json,cadquery as cq
P=Path(__file__).resolve().parent
U=Path(sys.argv[1]); O=P/'parts'
def load(p):return cq.importers.importStep(str(p)).val()
def overlap(a,b):
 A,B=a.BoundingBox(),b.BoundingBox()
 if any(getattr(A,k+'max')<=getattr(B,k+'min')+1e-6 or getattr(B,k+'max')<=getattr(A,k+'min')+1e-6 for k in 'xyz'):return 0
 return round(a.intersect(b).Volume(),6)
fixed={n:load(O/(n+'.step')) for n in ['cradle','top_skin','bottom_skin','left_skin','right_skin','status_spine','power_button_PROXY','led_0_PROXY','led_1_PROXY','led_2_PROXY','led_3_PROXY','caddy_release']}
closed=dict(fixed); closed.update({n:load(O/(n+'.step')) for n in ['fascia','fascia_slider','port_insert_PROXY']})
fixed['caddy_release']=fixed['caddy_release'].translate((0,0,-5))
checks={}
for name in ['mini_pc','sbc_carrier']:
 parts={p.stem:load(p) for p in U.glob(name+'_*.step')};parts['tray']=load(U/'universal_tray.step')
 def hits(dx,obs):return {a+'|'+b:v for a,p in parts.items() for b,q in obs.items() if (v:=overlap(p.translate((0,-dx,0)),q))>1e-5}
 checks[name]={'locked_enclosure_hits':hits(0,closed),'withdrawal':[{'mm':d,'hits':hits(d,fixed)} for d in [0,5,20,50,100,150,200,225]]}
 print(name,checks[name],flush=True)
(P/'universal_checks.json').write_text(json.dumps(checks,indent=2)+'\n')
