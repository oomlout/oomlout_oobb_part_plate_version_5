<!-- oobb-presentation:start -->
# OOBB plates

AI-generated CAD images and instructions. Errors possible.

## Summary

Mount components on the 15 mm hole grid used by the [OOBB system](https://github.com/oomlout/oomlout_oobb_version_5). This repository includes editable SolidCraft and OpenSCAD sources, print-adjusted STL files and laser-cut outlines.

This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.

[![CAD preview of an OOBB plate](parts/oobb_part_plate_basic_5_width_5_height_3_depth/3dpr_presentation.png)](parts/oobb_part_plate_basic_5_width_5_height_3_depth/)

Representative plate: [oobb_part_plate_basic_5_width_5_height_3_depth](parts/oobb_part_plate_basic_5_width_5_height_3_depth/).

## Details

The current generated catalogue contains **195 parts**. [Browse OOBB navigation by size](navigation_oobb/oobb/part/plate/basic/).

Run `python action_make_all.py` to rebuild the configured selection. Run `python working_navigation.py` to refresh only documentation and navigation.

OpenSCAD STL export is disabled in make-all; printable meshes come from SolidCraft. Each size folder in navigation includes its print-adjusted STL.

Run `python render_plates.py` to refresh the studio renders and documentation. Unchanged meshes reuse their existing renders.

Width and height use the 15 mm OOBB grid. Depth is in millimetres. Plate corners have a 7 mm radius. One-cell-wide strips have semicircular ends, and 1×1 plates are 14 mm diameter discs. The files have been checked digitally. Physical fit has not been tested for this release.

## Parts

Choose one plate for the required size. Native nominal and print-adjusted models are alternatives. Application-specific mounting hardware is not included in this catalogue.

## 3D Print

For a Bambu Lab P1S with a 0.4 mm nozzle and PLA, use the [plate index](output/main/README.md) to find a design in the [combined 3MF files](output/main/). Each part folder also has a single-design `working.3mf`.

Run `python working_3mf.py --slice` to rebuild and slice the printer projects from the production STLs.

## Assembly

Each plate is a single piece. Download its print-adjusted STL and prepare it in your slicer, or use the flat DXF for laser cutting.
<!-- oobb-presentation:end -->
