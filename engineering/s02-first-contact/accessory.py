"""S02 E/F isolated accessory coupon and appearance sample. Not full fascia fit."""
from pathlib import Path
import json, zipfile, tempfile
import cadquery as cq
from shapely.geometry import Polygon
P=Path(__file__).resolve().parent
checks={}; shapes={}; scenes={}
def box(x,y,z,a,b,c):return cq.Solid.makeBox(a,b,c,cq.Vector(x,y,z))
def yz(p,x,w):return cq.Workplane('YZ',origin=(x,0,0)).polyline(p).close().extrude(w).val()
def off(p,c):return list(Polygon(p).buffer(c,join_style=2).exterior.coords)[:-1]
def move(s,x=0,y=0,z=0):return s.translate(cq.Vector(x,y,z))
def ov(a,b):return round(a.intersect(b).Volume(),8)
def save(n,s):
 s=s.clean();assert s.isValid() and len(s.Solids())==1,n; shapes[n]=s
 for ext in ['step','stl']:cq.exporters.export(s,str(P/'parts'/f'{n}.{ext}'))
 return s
# transverse rail, isolated fixture 80 mm long. Each rail is 4 mm deep and 4 mm high.
def prof(z):return [(0.3,z-1),(-1,z-1),(-4,z-2),(-4,z+2),(-1,z+1),(0.3,z+1)]
rail=box(0,0,0,80,3,6).fuse(box(0,0,34,80,3,6)).fuse(box(0,0,5,3,3,30)).fuse(box(77,0,5,3,3,30))
for z in [3,37]:rail=rail.fuse(yz(prof(z),0,80))
rail=save('E_rail_fixture',rail)
def carrier(x,w,opening):
 s=box(x,-16,1,w,10,38)
 for z in [3,37]:s=s.fuse(box(x,-6.2,z-2.7,w,5.8,5.4)).cut(yz(off(prof(z),.3),x-.1,w+.2))
 if opening=='fan':s=s.cut(box(x+2,-17,5,30,12,30))
 else:s=s.cut(box(x+2,-17,11,w-4,12,18))
 return s.clean()
fan=save('E_fan_carrier',carrier(12,34,'fan')); usb=save('E_USB_carrier_PROXY',carrier(53,20,'usb'))
# Solid envelope gauges, NOT electrical parts. End stop is an unretained fixture block.
fp=save('E_3010_envelope_gauge',box(14,-16,5,30,10,30));up=save('E_USB_envelope_gauge',box(55,-16,11,16,10,18));stop=save('E_end_stop_PROXY',box(-3,-7,0,3,10,40));stopR=move(stop,x=83)
checks['E']={'fit_overlaps':[ov(rail,fan),ov(rail,usb),ov(fan,fp),ov(usb,up),ov(fan,usb)],'fan_standalone_loading_samples':[ov(rail,move(fan,x=t)) for t in [-46,-30,-15,0]],'USB_standalone_loading_samples':[ov(rail,move(usb,x=t)) for t in [-73,-50,-25,0]],'fan_pull_off_2mm_overlap':ov(rail,move(fan,y=-2)),'USB_pull_off_2mm_overlap':ov(rail,move(usb,y=-2)),'left_stop_escape_probe_overlap':ov(stop,move(fan,x=-14)),'right_stop_escape_probe_overlap':ov(stopR,move(usb,x=9)),'clamps_endcap_latches_not_implemented':True}
scenes['E_accessory']=[('rail',rail,(.22,.27,.32)),('fan',fan,(.85,.56,.17)),('fan_gauge',fp,(.4,.45,.48)),('usb',usb,(.85,.56,.17)),('usb_gauge',up,(.55,.58,.62)),('stop_L',move(stop,x=-5),(.15,.17,.19)),('stop_R',stopR,(.15,.17,.19))]
# F exact H1 endcap exterior from S01-F01 archive; hollow from the inner face.
# The only required binary dependency is copied into this kit and committed in the archive.
base=P/'baseline_H1_endcap_R.step'
if not base.exists():
 with zipfile.ZipFile(P.parent/'ACS_S01_F01.zip') as z:base.write_bytes(z.read('H1/parts/endcap_R.step'))
orig=cq.importers.importStep(str(base)).val(); H=40;N=18;slope=lambda z:-N*(1-z/H)
contour=[(-.7,H-.3),(-24,H-.3),(-28,H-3),(-N-28,7),(-N-24,2),(slope(2)-.7,2),(slope(H-.3)-.7,H-.3)]
cavity=list(Polygon(contour).buffer(-2,join_style=2).exterior.coords)[:-1]
cap=orig.cut(yz(cavity,90.9,21.0))
z=H*.24;y=slope(z)-16
cap=cap.cut(cq.Solid.makeCylinder(4.6,4,cq.Vector(111.0,y,z),cq.Vector(1,0,0)))
# Extend the original LED openings into the cavity where the original proxy intersects.
for i,z in enumerate([H*.71,H*.60,H*.49,H*.38]):
 y=-N-28+N*(z-7)/(H-10);dy=N/(H-10)
 cap=cap.cut(yz([(y-1-dy,z-1),(y+4-dy,z-1),(y+4+dy,z+1),(y-1+dy,z+1)],96,5))
cap=save('F_hollow_endcap_appearance',cap)
checks['F']={'original_volume_mm3':orig.Volume(),'hollow_volume_mm3':cap.Volume(),'removed_fraction':1-cap.Volume()/orig.Volume(),'added_volume_mm3':ov(cap,orig.cut(orig)) if False else round(cap.cut(orig).Volume(),8),'exterior_bbox_mm':[cap.BoundingBox().xlen,cap.BoundingBox().ylen,cap.BoundingBox().zlen],'not_qualified_for_assembly':True}
scenes['F_endcap']=[('cap',cap,(.78,.035,.025))]
for n,s in shapes.items():assert cq.importers.importStep(str(P/'parts'/f'{n}.step')).val().isValid()
checks['valid_parts']=len(shapes)
(P/'accessory_checks.json').write_text(json.dumps(checks,indent=2))
colors=json.loads((P/'colors.json').read_text())
for name,items in scenes.items():
 a=cq.Assembly();colors[name]={}
 for n,s,c in items:
  a.add(s,name=n,color=cq.Color(*c));colors[name][n]=c;cq.exporters.export(s,str(P/'scenes'/f'{name}__{n}.stl'))
 a.save(str(P/'scenes'/f'{name}.step'))
(P/'colors.json').write_text(json.dumps(colors,indent=2));print(json.dumps(checks,indent=2))
