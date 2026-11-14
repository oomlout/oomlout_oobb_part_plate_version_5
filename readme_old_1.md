# OOBB plates

## Make-all catalogue build

Run `python action_make_all.py` to generate all 195 plate sizes.
The complete `parts_source` catalog remains available; the part filter is applied
before population/materialization and passed to both CAD backends and actions.
For a single-part selection, call `action_make_all.main(filter="<part id>")`;
an empty filter selects the full catalog.

Make-all keeps OpenSCAD source, PNG previews and laser DXF, but does not export
OpenSCAD STL files. SolidCraft still exports native models, STEP, PNG and STL.
Existing files are not deleted merely because their generation is disabled.

The pre-pilot `parts` snapshot is stored locally in `.archives/parts_2026-11-14/`,
with a SHA-256 inventory beside it. `.archives/` is ignored by Git.

## Flat DXF output

Every SCAD build (including fast builds and the `action_make_*` SCAD actions) creates
`laser_flat.dxf` in each plate's `parts/<id>/` folder. Navigation README pages
link to these canonical files. `laser.scad` and `laser_flat.scad` are the
corresponding editable sources.

Each DXF contains one flat plate outline with its holes, even for thick plates
and spacers. Geometry uses the OOBB library's nominal laser dimensions (6 mm
and 3 mm holes), with coordinates in millimetres and no added kerf compensation.
Curves use the existing exporter resolution of 50 facets.

To generate DXFs for all existing plates without rendering STLs or previews,
run from this repository's root using the existing OOBB Python environment and
OpenSCAD on PATH:

```powershell
python working_scad.py
```

This refreshes SCAD files, part metadata, and navigation as usual. DXF export is
enabled by default; pass `generate_dxf=False` when calling the Python entry
points to explicitly skip it.

## Lightweight navigation

Run `python working_navigation.py` to regenerate the root and part READMEs and
the `navigation_oobb` taxonomy tree without running CAD. Make-all refreshes it
after native outputs are published. Each leaf contains only `README.md` and
`oomp_id.txt`; category folders contain a README linking to their children.
The leaf README includes the full OOMP ID, all metadata and relative links to
the canonical part README, preview and downloads. Only active parts are listed.
The navigation directory is wholly generated and obsolete files are removed.
Manual text outside the generated markers in canonical READMEs is preserved.

README structure follows the OOBB base presentation guidance: Summary, Details,
Parts and Assembly, the AI-generated notice, relative asset links and the
explanation of the project's AI-generated coding origin.
