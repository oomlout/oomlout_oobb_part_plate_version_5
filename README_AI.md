# Plate catalogue regeneration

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
