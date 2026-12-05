"""Render exported STL geometry without adding or modifying mechanical features.
Run: python render_gallery.py --root /path/to/folders --out /path/to/gallery
Requires vtk, Pillow. Inputs from original r03, r04, r05A and r05B archives.
"""
import argparse,json,math
from pathlib import Path
import vtk
from PIL import Image,ImageDraw,ImageFont
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path('/mnt/data'));p.add_argument('--out',type=Path,default=Path(__file__).parent);args=p.parse_args();R=args.root;O=args.out;O.mkdir(parents=True,exist_ok=True)
B=R/'zen_garden_r04';U=R/'acs_r05B_universal';S=R/'acs_r05_surfaces';G=R/'zen_garden_r03'
poses=json.loads((B/'poses.json').read_text()); colors=poses['colors']; colors.update(cradle=(.24,.26,.29),top_skin=(.32,.34,.37),bottom_skin=(.24,.26,.29),status_spine=(.20,.23,.26),fascia=(.74,.08,.055),caddy=(.58,.63,.67))
def actor(path,offset,color):
    assert path.exists(),path
    r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update(); assert r.GetOutput().GetNumberOfPoints()>0,path
    n=vtk.vtkPolyDataNormals();n.SetInputConnection(r.GetOutputPort());n.SetFeatureAngle(32);n.SplittingOn();n.ConsistencyOn();m=vtk.vtkPolyDataMapper();m.SetInputConnection(n.GetOutputPort());a=vtk.vtkActor();a.SetMapper(m);a.SetPosition(*offset)
    prop=a.GetProperty();prop.SetColor(*color);prop.SetInterpolationToPhong();prop.SetAmbient(.27);prop.SetDiffuse(.70);prop.SetSpecular(.23);prop.SetSpecularPower(32)
    return a

def scene(name,items,direction=(.8,-1.45,.85),up=(0,0,1),size=(1500,900)):
    ren=vtk.vtkRenderer();ren.SetBackground(.92,.93,.94);ren.SetBackground2(.77,.80,.83);ren.GradientBackgroundOn();ren.AutomaticLightCreationOff()
    for path,off,col in items:ren.AddActor(actor(path,off,col))
    bounds=ren.ComputeVisiblePropBounds();center=[(bounds[i*2]+bounds[i*2+1])/2 for i in range(3)];cam=ren.GetActiveCamera();cam.SetFocalPoint(*center);cam.SetPosition(*(center[i]+1000*direction[i] for i in range(3)));cam.SetViewUp(*up);cam.OrthogonalizeViewUp();cam.ParallelProjectionOn()
    # Fit projected bounds with consistent margins.
    import numpy as np,itertools
    f=np.array(direction,dtype=float);f/=np.linalg.norm(f);v=np.array(cam.GetViewUp());u=np.cross(v,f);u/=np.linalg.norm(u)
    corners=np.array(list(itertools.product(*[(bounds[i*2],bounds[i*2+1]) for i in range(3)])))-center
    x=np.ptp(corners@u);y=np.ptp(corners@v);cam.SetParallelScale(max(y/2,x/2/(size[0]/size[1]))*1.13);ren.ResetCameraClippingRange()
    for xyz,power,col in [((-350,-600,800),.85,(1,.96,.91)),((550,-180,300),.55,(.88,.94,1)),((0,450,650),.75,(1,1,1))]:
        l=vtk.vtkLight();l.SetLightTypeToSceneLight();l.SetPosition(*(center[i]+xyz[i] for i in range(3)));l.SetFocalPoint(*center);l.SetIntensity(power);l.SetColor(*col);ren.AddLight(l)
    w=vtk.vtkRenderWindow();w.SetOffScreenRendering(1);w.SetSize(*size);w.SetMultiSamples(8);w.AddRenderer(ren);w.Render();f=vtk.vtkWindowToImageFilter();f.SetInput(w);f.Update();wr=vtk.vtkPNGWriter();wr.SetFileName(str(O/(name+'.png')));wr.SetInputConnection(f.GetOutputPort());wr.Write();w.Finalize();print(name,flush=True)

def base(pose='locked',offset=(0,0,0),omit=(),extra=None,fascia=None):
    extra=extra or {};return [(B/'parts'/f'{n}.stl',tuple(t[i]+offset[i]+extra.get(n,(0,0,0))[i] for i in range(3)),fascia if n=='fascia' and fascia else colors[n]) for n,t in poses[pose].items() if n not in omit]
scene('01_r04_hero',base(),direction=(.68,-1.5,.68))
scene('02_r04_rear',base(),direction=(-.8,1.4,.7))
scene('03_r04_exploded',base('locked',extra={'top_skin':(0,0,85),'bottom_skin':(0,0,-42),'fascia':(0,-210,0),'port_insert_PROXY':(0,-210,0),'fascia_slider':(0,-210,0),'caddy':(0,-125,0),'board_envelope_PROXY':(0,-125,35),'rear_plate_PROXY':(0,-125,0)}),direction=(.8,-1.5,1.08))
scene('04_r04_service',base('caddy_extended',extra={'top_skin':(0,0,65)}),direction=(.8,-1.45,.85))
# Display arrangement only: no locking strips added to r04. r03 has actual grid assembly evidence separately.
stack=[]
for i,c in enumerate([(.74,.08,.055),(.15,.26,.48),(.82,.76,.62)]):stack+=base(offset=(0,0,i*55.3),fascia=c)
scene('05_r04_stack_preview',stack,direction=(.78,-1.45,.6))
uc={'tray':(.34,.38,.42),'band':(.92,.5,.10),'stop':(.15,.55,.66),'anchor':(.15,.55,.66),'pad':(.2,.22,.24),'device':(.30,.48,.35)}
def universal(name,off=(0,0,0)):
    return [(f,off,uc['tray' if f.stem=='universal_tray' else f.stem[len(name)+1:].split('_')[0]]) for f in [U/'parts/universal_tray.stl',*sorted((U/'parts').glob(name+'_*.stl'))]]
scene('06_r05B_universal_mini',universal('mini_pc'),direction=(.7,-1.15,1.1))
scene('07_r05B_universal_sbc',universal('sbc_carrier'),direction=(.7,-1.15,1.1))
# R05B service preview: substitute exact exported universal tray for original caddy; no rear plate, no cables. Assembled frame is r04, not r05A.
scene('08_r05B_caddy_in_context',base('fascia_removed',omit=('caddy','board_envelope_PROXY','rear_plate_PROXY'),extra={'top_skin':(0,0,70),'fascia':(0,-150,0),'fascia_slider':(0,-150,0),'port_insert_PROXY':(0,-150,0),'caddy_release':(0,0,-5)})+universal('mini_pc',(0,-105,0)),direction=(.8,-1.45,.9))
# Full sectional model from its actual exported meshes. 40 mm coupon length.
scene('09_r05A_surface_coupon',[(f,(0,0,0),(.74,.08,.055) if f.stem in ('top_section','bottom_section','left_section','right_section') else (.3,.33,.36)) for f in sorted((S/'parts').glob('*section*.stl'))],direction=(.50,-1.5,.65))
