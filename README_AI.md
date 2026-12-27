# Plate catalogue regeneration

<!-- workshop:start -->
## Recreate the featured design

[Design](parts/oobb_part_plate_basic_5_width_5_height_3_depth/README.md) · [Part notes](parts/oobb_part_plate_basic_5_width_5_height_3_depth/README_AI.md) · [Edit inputs](config/part_details/oobb_part_plate_basic_5_width_5_height_3_depth/working.yaml) · [Resolved record](parts/oobb_part_plate_basic_5_width_5_height_3_depth/working.yaml) · [Populated record](parts_source/oobb_part_plate_basic_5_width_5_height_3_depth/working.yaml)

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

[Layout SCAD](parts/oobb_part_plate_basic_5_width_5_height_3_depth/3dpr.scad) · [Native print mesh](parts/oobb_part_plate_basic_5_width_5_height_3_depth/3dpr_solidcraft.stl) · [Printer project](parts/oobb_part_plate_basic_5_width_5_height_3_depth/working.3mf) · [Plate assignments](parts/oobb_part_plate_basic_5_width_5_height_3_depth/plates.yaml) · [First of 1 indexed pieces](parts/oobb_part_plate_basic_5_width_5_height_3_depth/part_1/)

## Rebuild the documentation

Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy.

Edit [working_ai.yaml](working_ai.yaml) for descriptions, links and individual design notes. The [templates](showcase/templates/) control the layout. Install the documentation dependencies with `python -m pip install -r showcase/requirements.txt`.

Each design has its own `parts/<full-id>/README_AI.md`. Run `python working_showcase.py` to refresh the workshop sections and `python working_showcase.py --check` to detect drift. Run `python working_showcase.py --render` to rebuild the [Blender scene](showcase/workshop.blend).
<!-- workshop:end -->

Edit one [size record](config/part_details/) per grid and depth. For a new size, copy a record and change the folder name, taxonomy, dimensions and fabrication form together. Use the matching numeric width, height and depth. The two CAD backends use the same 15 mm pitch.

Populate validates all selected records. The OOMP stage writes metadata and labels. The SCAD stage provides editable sources and alternate laser outlines. SolidCraft exports the production meshes. The print stage uses one physical object per plate. The studio sheet supplies the thumbnail for each indexed piece.

Run from the repository root with the [build tools](presentation/) installed.

~~~powershell
python action_make_all.py --filter oobb_part_plate_basic_5_width_5_height_3_depth --slice
python action_make_all.py --slice
python working_verify.py --scad --require-slice
~~~

For a metadata change on a complete checkout, run `python action_make_all.py --reuse-cad`. This skips CAD export and studio rendering. For an existing size, follow the [native regeneration notes](SOLIDCRAFT_MIGRATION.md) before the full build. Native files already present are skipped. Use `python action_generate_readmes.py` for a documentation refresh.

The P1S writer retains the plate-specific placement rule for the front-left exclusion. The print indexes retain slicer evidence only for unchanged archives. A single print needs no joining or stock cutting. Laser outlines are an alternative manufacturing route.
