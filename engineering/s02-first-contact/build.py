"""S02-A pilot. mm, x lateral, y longitudinal, z vertical. Inert test coupons only."""
from pathlib import Path
import cadquery as cq, json, itertools, math
from shapely.geometry import Polygon
P=Path(__file__).resolve().parent
PART=P/'parts'; PART.mkdir(exist_ok=True)
checks={}; solids={}; scenes={}
L=50; H=40; X=104; O=116; C=.35

def box(x,y,z,a,b,c): return cq.Solid.makeBox(a,b,c,cq.Vector(x,y,z))
def xz(p,y=0,d=L): return cq.Workplane('XZ',origin=(0,y,0)).polyline(p).close().extrude(-d).val()
def offset(p,c): return list(Polygon(p).buffer(c,join_style=2).exterior.coords)[:-1] if c else p
def move(s,x=0,y=0,z=0): return s.translate(cq.Vector(x,y,z))
def ov(a,b): return round(a.intersect(b).Volume(),8)
def save(n,s):
    s=s.clean(); assert s.isValid() and len(s.Solids())==1,n
    solids[n]=s
    cq.exporters.export(s,str(PART/(n+'.step')))
    cq.exporters.export(s,str(PART/(n+'.stl')),tolerance=.08,angularTolerance=.12)
    return s
# Exact S01-F01 corner runner polygon, copied without rescaling.
corner=[(103,1),(106,1),(106,.6),(110,2),(110,4),(106,5.4),(106,5),(103,5)]
def corner_male(d):return box(86,0,.3,18,d,3.7).fuse(xz(corner,d=d)).clean()
def corner_female(c,d,w=10):return box(X,0,-1,w,d,14).cut(xz(offset(corner,c),d=d)).clean()
for d in [50,220]:
    m=save(f'A_male_{d}',corner_male(d))
    for c in ([.2,.35,.5,.65] if d==50 else [.35]):
        f=save(f'A_female_{d}_c{int(c*100):02}',corner_female(c,d))
        key=f'A_{d}_{c}'
        checks[key]={'seated_overlap':ov(m,f),'slide_samples':[ov(move(m,y=t),f) for t in [-d,-d*.7,-d*.25,0,d*.25,d]],'transverse_pull_2mm_overlap':ov(move(m,x=-2),f),'up_2mm_overlap':ov(move(m,z=2),f),'down_2mm_overlap':ov(move(m,z=-2),f)}
scenes['A_corner']=[('A_male_50',solids['A_male_50'],(0.78,.08,.05)),('A_female_50_c35',solids['A_female_50_c35'],(.22,.27,.32))]
# A2: deeper undercut with 1.5 mm nominal shoulders, keeps 1 mm root floor.
robust=[(103,2.5),(106,2.5),(106,1),(110,2),(110,6),(106,7),(106,5.5),(103,5.5)]
def robust_male(d):return box(86,0,.3,18,d,3.7).fuse(xz(robust,d=d)).clean()
def robust_female(c,d):return box(X,0,0,12,d,14).cut(xz(offset(robust,c),d=d)).clean()
for d in [50,220]:
    m=save(f'A2_male_{d}',robust_male(d))
    for c in ([.2,.35,.5,.65] if d==50 else [.35]):
        f=save(f'A2_female_{d}_c{int(c*100):02}',robust_female(c,d))
        checks[f'A2_{d}_{c}']={'seated_overlap':ov(m,f),'slide_samples':[ov(move(m,y=t),f) for t in [-d,-d*.5,0,d*.5,d]],'transverse_pull_samples_mm3':{str(t):ov(move(m,x=-t),f) for t in [.25,.5,.75,1,1.5,2,2.5,3,4,5,6,7]},'up_2mm_overlap':ov(move(m,z=2),f),'down_2mm_overlap':ov(move(m,z=-2),f)}
scenes['A2_corner']=[('male',solids['A2_male_50'],(.78,.08,.05)),('female',solids['A2_female_50_c35'],(.22,.27,.32))]
# New docking profile candidate: 2.7 mm-deep dovetail head, open to outside.
# 12 mm structural wall vs S01 10 mm; this is coupon geometry only.
def head(x,z):return [(x+.2,z-1.25),(x-1,z-1.25),(x-2.7,z-2.2),(x-2.7,z+2.2),(x-1,z+1.25),(x+.2,z+1.25)]
def caddy_head(z):return [(103.7,z-1.2),(105,z-1.2),(107,z-2.1),(107,z+2.1),(105,z+1.2),(103.7,z+1.2)]
def side_section(h=40,w=12,d=L,register=True):
    outer=X+w;s=box(X,0,0,w,d,h)
    for top in [False,True]:
        p=[(x,h-z if top else z) for x,z in robust];s=s.cut(xz(offset(p,C),d=d))
    for z in range(10,h,20):s=s.cut(xz(offset(head(outer,z),C),d=d))
    for z in range(12,h,40):s=s.cut(xz(offset(caddy_head(z),C),d=d))
    if register:
        for y in [12,32]:
            boss=box(112,y,-1.2,2.4,6,1.4)
            s=s.fuse(boss).cut(box(112-C,y-C,h-1.65,2.4+2*C,6+2*C,2))
    return s.clean()
side=save('BC_side_H1',side_section()); tall=save('D_side_H2',side_section(80))
# Compare critical corner cavity and registration pocket distances in XZ slice
pocket=Polygon(offset(robust,C));reg=Polygon([(112-C,.0),(114.4+C,.0),(114.4+C,1.65),(112-C,1.65)])
checks['section']={'wall_mm':12,'provisional_width_if_mirrored_mm':232,'S01_F01_width_mm':228,'corner_to_registration_section_gap_mm':round(pocket.distance(reg),4),'dock_to_caddy_section_gap_mm':round(Polygon(offset(head(O,10),C)).distance(Polygon(offset(caddy_head(12),C))),4),'bearing_land_area_per_side_mm2':round(12*L-2*(2.4+2*C)*(6+2*C),3),'boss_tip_clearance_mm':.45}
# Vertical registration, upper side translated by 40. Boss is in recess.
up=move(side,z=40)
checks['B_registration']={'seated_overlap':ov(side,up),'vertical_seating_samples':[ov(side,move(up,z=z)) for z in [0,.2,.5,1,2,5]],'horizontal_shift_overlap':{str((x,y)):ov(side,move(up,x=x,y=y)) for x,y in [(.5,0),(-.5,0),(0,.5),(0,-.5),(1,0),(0,1)]}}
scenes['B_registration']=[('lower',side,(.23,.28,.32)),('upper',move(up,z=6),(.38,.44,.49))]
# Direct slide overlay: male heads on inward face, replicated outward grooves +6 mm.
# Use a 0.35mm body clearance at the original side mating plane.
def overlay():
    # 0.5 mm seam clear on both bearing edges
    s=box(O+.2,0,.5,5.8,L,39)
    for z in [10,30]:
        p=head(O,z);p=[(x+.05 if x>O else x,z) for x,z in p]
        s=s.fuse(xz(p))
        s=s.cut(xz(offset(head(O+6,z),C)))
    return s.clean()
# Gold ribbon spans the two seam-adjacent slots at z=30 and 50.
def ribbon():
    s=box(O+.2,0,28.8,2.3,L,22.4)
    for z in [30,50]:s=s.fuse(xz([(x+.05 if x>O else x,h) for x,h in head(O,z)]))
    return s.clean()
deco=save('C_decorative_plate',overlay());key=save('C_joining_ribbon',ribbon())
scenes['C_bare']=[('lower',side,(.23,.28,.32)),('upper',up,(.38,.44,.49)),('ribbon',key,(.83,.55,.14))]
scenes['C_decorated']=[('lower',side,(.23,.28,.32)),('upper',up,(.38,.44,.49)),('deco',deco,(.78,.08,.05)),('upper_deco',move(deco,z=40),(.12,.38,.67)),('ribbon',move(key,x=6),(.83,.55,.14))]
for decorated in [False,True]:
    fixed=[side,up]+([deco,move(deco,z=40)] if decorated else []);r=move(key,x=6 if decorated else 0)
    checks['C_decorated' if decorated else 'C_bare']={'stationary_pair_max_overlap':max(ov(a,b) for a,b in itertools.combinations(fixed,2)),'ribbon_seated_max_overlap':max(ov(r,b) for b in fixed),'ribbon_axial_samples_max_overlap':[max(ov(move(r,y=t),b) for b in fixed) for t in [0,1,10,25,40,50]],'ribbon_outward_pull_2mm_overlap':sum(ov(move(r,x=2),b) for b in fixed),'ribbon_retains_upper_lift_1mm_overlap':ov(r,move(up,z=1)) if not decorated else ov(r,move(deco,z=41))}
checks['C_direct_slide']={'seated_overlap':ov(deco,side),'axial_samples':[ov(move(deco,y=t),side) for t in [-50,-30,-10,0,10,30,50]],'outward_pull_2mm_overlap':ov(move(deco,x=2),side),'decorative_seam_mm':1,'same_ribbon_translation_mm':6}
# D: short caddy edge specimen. Exact same solid repeated one pitch higher.
edge=save('D_caddy_edge',box(86,0,11.3,18,L,1.4).fuse(xz(caddy_head(12))).clean()); e2=move(edge,z=40)
checks['D']={'H1_seated_overlap':ov(edge,side),'H2_same_caddy_seated_overlaps':[ov(edge,tall),ov(e2,tall),ov(edge,e2)],'rear_extraction_each_max_overlap':[[max(ov(move(e,y=t),tall),ov(move(e,y=t),other)) for t in [0,1,10,25,40,50]] for e,other in [(edge,e2),(e2,edge)]],'rail_pitch_mm':40,'caddy_capture_2mm_overlap':ov(move(edge,x=-2),tall)}
scenes['D_dual_caddy']=[('side',tall,(.23,.28,.32)),('lower',edge,(.14,.48,.75)),('upper',move(e2,y=15),(.14,.48,.75))]
# Record source-level and export-level integrity, not physical qualification.
checks['valid_parts']=len(solids);checks['reimport_valid']={n: cq.importers.importStep(str(PART/(n+'.step'))).val().isValid() for n in solids}
(P/'checks.json').write_text(json.dumps(checks,indent=2))
# Export scene parts in exact placed poses to avoid renderer inventing geometry.
scene_dir=P/'scenes';scene_dir.mkdir(exist_ok=True)
colors={}
for name,items in scenes.items():
    a=cq.Assembly();colors[name]={}
    for n,s,c in items:
        a.add(s,name=n,color=cq.Color(*c));colors[name][n]=c
        cq.exporters.export(s,str(scene_dir/(name+'__'+n+'.stl')),tolerance=.1,angularTolerance=.15)
    a.save(str(scene_dir/(name+'.step')))
(P/'colors.json').write_text(json.dumps(colors,indent=2))
print(json.dumps(checks,indent=2))
