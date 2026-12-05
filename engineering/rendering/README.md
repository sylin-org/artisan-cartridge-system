# Reproduce the CAD gallery

The supplied `render_inputs.zip` contains the exact exported STL mesh inputs and r0.4 pose definitions used to render the gallery, plus the script. This is a rendering snapshot, not the editable parametric CAD source or a complete mechanical assembly qualification.

```sh
python -m pip install vtk Pillow numpy
python -m zipfile -e render_inputs.zip render_inputs
python render_gallery.py --root render_inputs --out gallery
```

The script renders all nine views using VTK offscreen rendering. Hardware/driver support for an OpenGL context is required. Images in the repository are WebP presentation copies. No Blender or generative imagery is used. The original complete CAD archives still need importing.
