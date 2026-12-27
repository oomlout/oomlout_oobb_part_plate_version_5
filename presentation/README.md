# Plate catalogue presentation

AI-generated images and instructions. Errors possible.

Run `python render_plates.py` from the repository root to render all 195 active
part sizes and refresh their READMEs and navigation. For one size, use
`python render_plates.py --filter oobb_part_plate_basic_5_width_5_height_3_depth`.
The script also works from another working directory using its absolute path.
`python action_make_all.py` runs presentation after CAD publication.

Python dependencies: NumPy, Pillow and PyYAML. Blender is discovered on PATH or
under the standard Windows installation folder; override with `BLENDER_EXE`
or `--blender`. The current build uses Blender 5.2.
Two Blender workers render separate meshes; use `--workers 1` to reduce GPU
memory use. Interrupted runs resume from complete cached view pairs.

The worker is vendored from `oomlout_oobb_version_5/presentation/scripts/render_catalogue.py`.
The local worker enables GPU denoising when an OptiX device is available.
It follows the base `RENDER_STYLE.md`, `presentation/STYLE.md` and
`presentation/CATALOGUE.md`: unchanged production STL meshes, orthographic
angled and top views, satin teal PLA (#00B1B7 converted from sRGB to linear),
soft lights and an open warm-white background that keeps holes clear.
These are single-piece plates; no hardware or assembly setting is invented.
The image envelope is measured from the mesh, not a hole-spacing specification.

Each part has `3dpr_presentation.png` and `true_presentation.png`, 1600 × 1000 px,
beside the production meshes. Both include an AI notice. Canonical part pages
show the print-adjusted sheet; both variants are available in the part folder.
Navigation links to those images. Each size leaf also contains the print-adjusted
`3dpr_solidcraft.stl`, copied byte for byte from its canonical part folder.

## Editing dimensions and refreshing existing plates

Each [source record](../config/part_details/) declares the dimensions, units,
taxonomy, one physical piece and its manufacturing route. The 15 mm pitch and
1 mm total edge allowance are shared across this family. The laser outline
is an optional way to make the same plate. A printed plate requires no stock
cutting, joining or additional hardware.

For the full CAD pipeline, use the [native build setup](../SOLIDCRAFT_MIGRATION.md)
with the shared OOBB, OOMP and Roboclick libraries on the Python path.
For a metadata refresh on the complete checkout, use the following commands.
Keep the plate-specific P1S placement rule in project_summary.py when updating
shared print tools. It moves the 224 mm square clear of the front-left exclusion.

~~~powershell
python action_make_all.py --reuse-cad
python action_make_all.py --reuse-cad --filter oobb_part_plate_basic_5_width_5_height_3_depth --slice
python working_verify.py --require-slice --scad
python -m unittest discover -s tests
~~~

The first command reuses previously exported meshes and studio sheets and
rebuilds print projects in width, height and depth order. The second refreshes
and slices one selected size. A changed 3MF needs a fresh slice. Run the
full build with `python action_make_all.py --slice` after a geometry edit.
Use OpenSCAD with the Manifold backend for the independent SCAD checks.

## Editable printer projects

The [print index](../output/main/README.md) lists the plate number and download
for each size. Each part folder also contains a single-plate `working.3mf`.
These Bambu Studio projects use the P1S profile, a 0.4 mm nozzle and PLA.
The 15 × 15 plates sit slightly right of centre to clear the excluded bed area.

Install the writer dependencies with
`python -m pip install -r components/print_profiles/requirements.txt`.
Make-all rebuilds the projects after exporting the production STLs.
Run `python working_3mf.py --slice` for a release check, or add
`--filter <full-part-id>` to rebuild and slice one part. Bambu Studio writes
the plate-level slice results to each project's `plates.yaml`.

`catalogue.json` records source and image SHA256 hashes, measured dimensions,
the Blender version and worker hash. Unchanged published sheets are reused.
Changed geometry, renderer or Blender version invalidates the cache. `--force`
also refreshes lighting/driver-dependent output. Raw views and logs are under
ignored `build/presentation/`; only final sheets and provenance are published.
No duplicate images or Blender scene files are stored in the catalogue.

Review the representative 5 × 5 × 3 plate before the batch, then review contact
sheets including small, thin, long and thick plates. Digital rendering does not
establish physical print quality or fit.

Run `python presentation/scripts/verify_plates.py` after generation. It checks
all source/image hashes, image sizes, local README links and navigation STL hashes,
then writes contact sheets and an audit to ignored `build/presentation/qa/`.

## Build review — 14 November 2026

All 195 sizes have two finished sheets (390 sheets, 780 views; 120,560,374
published PNG bytes). All nine contact sheets were visually reviewed, together
with full-size 5 × 5 × 3 and tall 1 × 1 × 63 examples. No missing or clipped
geometry was observed. The audit verified all 780 presentation source/image
hashes and 12,154 local README links. All 2,730 existing native artifact hashes
still match, and all 33 unit tests pass. A second full presentation run reused
every sheet and required zero renders. This is digital validation only.
