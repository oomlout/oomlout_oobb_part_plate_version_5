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
