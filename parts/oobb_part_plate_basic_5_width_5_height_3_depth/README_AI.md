# 5 × 5 OOBB plate, 3 mm

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_part_plate_basic_5_width_5_height_3_depth/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_part_plate_basic_5_width_5_height_3_depth/working.yaml) · [Project workflow](../../README_AI.md)

Full ID `oobb_part_plate_basic_5_width_5_height_3_depth`

The plate measures 74 × 74 × 3 mm. The hole pitch is 15 mm. The outer hole centres span 60 mm across the width. They span 60 mm along the height.

Input | Value
---|---
`item_specific` | `basic`
`width` | `5` OOBB
`height` | `5` OOBB
`depth` | `3` mm
`fabrication.form` | `plate`
`fabrication.cut_stock` | `False`
`fabrication.assembly` | `False`
`fabrication.grid_mm` | `15`
`fabrication.edge_allowance_mm` | `1`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_plate_basic_5_width_5_height_3_depth"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = ['3dpr.scad', 'part_1/3dpr.scad']
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

To rebuild from the editable definition, run `python action_make_all.py --filter oobb_part_plate_basic_5_width_5_height_3_depth` from the repository root. This updates published files and can also refresh shared indexes.

**Check the result** — Compare the hole pitch with 15 mm and the outside dimensions with 15 × the grid count minus 1 mm per axis. Use the native mesh as the print reference. Measure between opposite corner hole centres along one edge before fitting the spacers. Leave clearance for the nuts below the lower plate. Check printed hole clearances and mounting fit on your printer.

[Layout SCAD](3dpr.scad) · [Native print mesh](3dpr_solidcraft.stl) · [Printer project](working.3mf) · [Plate assignments](plates.yaml) · [First of 1 indexed pieces](part_1/)
<!-- workshop:end -->

[Source dimensions](../../config/part_details/oobb_part_plate_basic_5_width_5_height_3_depth/working.yaml) · [Project workflow](../../README_AI.md) · [Print record](plates.yaml)

Use the full ID below to select just this design. Width and height are grid units. Depth is in millimetres.

~~~powershell
python action_make_all.py --filter oobb_part_plate_basic_5_width_5_height_3_depth --slice
~~~

One printed object uses [piece 1](part_1/). The [production STL](3dpr_solidcraft.stl) is the print reference. The [nominal STL](true_solidcraft.stl) and [laser outline](laser_flat.dxf) are alternatives. Keep the hole grid and print orientation when comparing exports.

Check printed hole clearances and mounting fit on your printer.
