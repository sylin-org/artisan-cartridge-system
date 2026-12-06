from pathlib import Path
import vtk,json
P=Path(__file__).resolve().parent;O=P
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


def assembly(h, explode=False, pull=0, off=(0,0,0), red=None):
    folder=P/h; colors=json.loads((folder/'colors.json').read_text()); result=[]
    for p in sorted((folder/'parts').glob('*.stl')):
        n=p.stem; col=colors[n]; dx=dy=dz=0
        if n=='fascia' and red:col=red
        if n in ('fascia','io_insert'):dy=-pull
        if explode:
            if n=='top':dz=55
            if n=='endcap_L':dx=-37;dy=-40
            if n in ('endcap_R','power','power_mark') or n.startswith('led_'):dx=37;dy=-40
        result.append((p,(off[0]+dx,off[1]+dy,off[2]+dz),col))
    return result
scene('H1_hero',assembly('H1'),direction=(.9,-1.45,.48),size=(1500,850))
scene('H2_hero',assembly('H2'),direction=(.9,-1.45,.48),size=(1500,850))
scene('H2_exploded',assembly('H2',explode=True,pull=85),direction=(.85,-1.5,.8),size=(1600,1000))
scene('H1_service',assembly('H1',pull=70),direction=(.85,-1.5,.55),size=(1500,850))
scene('H2_side',assembly('H2'),direction=(1,0,0),size=(1500,650))
scene('H2_front',assembly('H2'),direction=(0,-1,0),size=(1500,650))
scene('family',assembly('H1',off=(-145,0,0))+assembly('H2',off=(145,0,0),red=(.72,.68,.58)),direction=(.65,-1.6,.5),size=(1700,950))
