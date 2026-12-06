"""Render exact placed CAD STL exports with VTK; no generative illustration."""
from pathlib import Path
import json, vtk
P=Path(__file__).resolve().parent
colors=json.loads((P/'colors.json').read_text())
for name,items in colors.items():
 r=vtk.vtkRenderer();r.SetBackground(.94,.95,.96)
 win=vtk.vtkRenderWindow();win.SetOffScreenRendering(1);win.AddRenderer(r);win.SetSize(1100,780)
 for n,col in items.items():
  rd=vtk.vtkSTLReader();rd.SetFileName(str(P/'scenes'/f'{name}__{n}.stl'));rd.Update()
  mp=vtk.vtkPolyDataMapper();mp.SetInputConnection(rd.GetOutputPort());a=vtk.vtkActor();a.SetMapper(mp);a.GetProperty().SetColor(*col);a.GetProperty().SetSpecular(.25);a.GetProperty().SetSpecularPower(20);r.AddActor(a)
 r.ResetCamera();cam=r.GetActiveCamera();fp=cam.GetFocalPoint();
 # View ends of longitudinal rails and front of fascia fixture.
 direction=(1.4,-2.5,1.3) if not name.startswith('F_') else (-1.6,-2,1.0)
 if name.startswith('E_'):direction=(.65,-3,1.2)
 cam.SetPosition(*(fp[i]+direction[i]*180 for i in range(3)));cam.SetViewUp(0,0,1);cam.ParallelProjectionOn();r.ResetCamera();cam.Zoom(.82);r.ResetCameraClippingRange();win.Render()
 w=vtk.vtkWindowToImageFilter();w.SetInput(win);w.Update();out=vtk.vtkPNGWriter();out.SetInputConnection(w.GetOutputPort());out.SetFileName(str(P/(name+'.png')));out.Write();win.Finalize()
