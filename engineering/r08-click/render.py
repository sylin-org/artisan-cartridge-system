from pathlib import Path
import vtk,json
P=Path(__file__).resolve().parent;O=P

def actor(path,offset,color):
    assert path.exists(),path
    r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update(); assert r.GetOutput().GetNumberOfPoints()>0,path
    n=vtk.vtkPolyDataNormals();n.SetInputConnection(r.GetOutputPort());n.SetFeatureAngle(32);n.SplittingOn();n.ConsistencyOn();m=vtk.vtkPolyDataMapper();m.SetInputConnection(n.GetOutputPort());a=vtk.vtkActor();a.SetMapper(m);a.SetPosition(*offset)
    prop=a.GetProperty();prop.SetColor(*color[:3]);prop.SetOpacity(color[3] if len(color)>3 else 1);prop.SetInterpolationToPhong();prop.SetAmbient(.27);prop.SetDiffuse(.70);prop.SetSpecular(.23);prop.SetSpecularPower(32)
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



C=P/'central_parts'; A=P/'parts'
frame=(.24,.29,.34,.22);skin=(.84,.18,.12,.27);bolt=(.97,.57,.08);leaf=(.60,.67,.74);anchor=(.32,.38,.45)
for name,d,dy in [('central_locked',0,0),('central_released',1.8,0),('central_withdrawn',1.8,-20)]:
 scene(name,[(C/'frame_coupon.stl',(0,0,0),frame),(C/'skin_coupon.stl',(0,dy,0),skin),(C/'bolt.stl',(0,0,-d),bolt),(C/('spring_released_PROXY.stl' if d else 'spring_locked_PROXY.stl'),(0,0,0),leaf),(C/'anchor_PROXY.stl',(0,0,0),anchor)],direction=(.65,-1.15,1.35),size=(1100,730))
scene('edge_candidate',[(A/'frame_coupon.stl',(0,0,0),frame),(A/'skin_coupon.stl',(0,0,0),skin),(A/'bolt.stl',(0,0,0),bolt),(A/'spring_locked_PROXY.stl',(0,0,0),leaf),(A/'anchor_PROXY.stl',(0,0,0),anchor)],direction=(1.0,-1.1,1.4),size=(1100,730))
from PIL import Image,ImageDraw,ImageFont
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
f=lambda n,b=False:ImageFont.truetype(bold if b else font,n)
canvas=Image.new('RGB',(1800,1050),'#eef1f4'); dr=ImageDraw.Draw(canvas)
dr.text((50,30),'ACS / R08  •  CENTRAL TOP-PANEL CATCH',font=f(38,True),fill='#192a39')
dr.text((52,82),'Geometry study from exact r07 solids  |  translucent panels reveal the mechanism  |  not a qualified assembly',font=f(21),fill='#53616d')
for i,(file,title,desc) in enumerate([('central_locked','01 / LOCKED','Raised hook engages the blind panel notch.'),('central_released','02 / PRESS','1.8 mm downward travel clears the panel.'),('central_withdrawn','03 / SLIDE','Panel withdraws along its original captive guides.')]):
 x=45+i*580; im=Image.open(P/(file+'.png')).convert('RGB'); im.thumbnail((560,390));canvas.paste(im,(x,156));dr.text((x,550),title,font=f(26,True),fill='#192a39');dr.text((x,594),desc,font=f(17),fill='#53616d')
# Use the bottom section for a CAD-derived alternate view and candid notes.
img=Image.open(P/'edge_candidate.png').convert('RGB');img.thumbnail((475,310));canvas.paste(img,(50,680));dr.text((550,690),'Rejected edge location',font=f(27,True),fill='#192a39');dr.text((550,735),'Only 0.56 mm nominal separation from a docking pocket.',font=f(22),fill='#53616d');dr.text((550,780),'Central candidate: 56.36 mm separation; 0.8 mm release margin.',font=f(22),fill='#53616d');dr.text((550,825),'Amber = slider   /   Silver = leaf spring proxy   /   Red = skin',font=f(22),fill='#53616d');dr.text((550,870),'Guide cap, anchor attachment, hard stops and finger access remain open.',font=f(22),fill='#53616d')
canvas.save(P/'click_study.png')
