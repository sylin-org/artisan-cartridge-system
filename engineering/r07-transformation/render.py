from pathlib import Path
import vtk,json
P=Path(__file__).resolve().parent;O=P
colors=json.loads((P/'colors.json').read_text())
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


F={'fascia_red_finish','fascia_dark_finish','port_insert_PROXY','fascia_slider'}
N={'top_skin','bottom_skin','left_skin','right_skin'}
T={'caddy','board_envelope_PROXY','rear_plate_PROXY'}
def assembly(draw=0,skins=None,off=(0,0,0),face=(.72,.035,.022),finish=(.20,.23,.27),tray=0):
    skins=skins or {}; result=[]
    for p in sorted((P/'parts').glob('*.stl')):
        n=p.stem
        if n=='fascia':continue
        c=face if n=='fascia_red_finish' else (.09,.11,.13) if n=='fascia_dark_finish' else finish if n in N else colors[n]
        dx=5 if draw and n=='fascia_slider' else 0
        dy=-draw if n in F else -skins.get(n,0) if n in N else -tray if n in T else 0
        dz=-5 if tray and n=='caddy_release' else 0
        result.append((p,(off[0]+dx,off[1]+dy,off[2]+dz),c))
    return result
scene('hero',assembly(),direction=(.85,-1.5,.48),size=(1400,840))
scene('transformation',assembly(draw=260,skins={n:110 for n in N},finish=(.76,.68,.52)),direction=(.85,-1.5,.8),size=(1500,920))
scene('colony',sum([assembly(off=(i*220.3,0,j*55.3),face=face,finish=finish,draw=260 if (i,j)==(1,0) else 0,skins={n:100 for n in N} if (i,j)==(1,0) else None) for i,j,face,finish in [(0,0,(.72,.035,.022),(.18,.2,.23)),(0,1,(.22,.38,.63),(.18,.2,.23)),(1,0,(.75,.68,.52),(.75,.68,.52)),(1,1,(.72,.035,.022),(.18,.2,.23))]],[]),direction=(.8,-1.5,.7),size=(1500,1000))
scene('alternate_finish',assembly(face=(.76,.68,.52),finish=(.76,.68,.52)),direction=(.85,-1.5,.48),size=(1400,840))
scene('front',assembly(),direction=(0,-1,0),size=(1400,650))
