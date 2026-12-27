<!-- oobb-presentation:start -->
# OOBB plates

<!-- workshop:start -->
Build a frame on a 15 mm grid. Choose the footprint by counting holes along each edge, then choose the thickness for the joint.

[Example design](parts/oobb_part_plate_basic_5_width_5_height_3_depth/) · [Print project](parts/oobb_part_plate_basic_5_width_5_height_3_depth/working.3mf) · [Native STL](parts/oobb_part_plate_basic_5_width_5_height_3_depth/3dpr_solidcraft.stl) · [Browse sizes](navigation_oobb/)

[![A two-level plate frame](showcase/in-use.jpg)](showcase/workshop.blend)

*Two 5 × 5 plates form a frame. Four OOMP M6 × 30 mm hex bolts pass through 15 mm nylon spacers and into nuts underneath.* [Open the Blender scene](showcase/workshop.blend) · [Rebuild this example](README_AI.md)

**Before you print** — Measure the distance between the outer hole centres. A 5 × 5 plate spans 60 mm between centres and 74 mm across the outside.

[OOBB system](https://github.com/oomlout/oomlout_oobb_version_5) · [OOMP hardware sources](showcase/SOURCES.md) · AI-generated CAD illustration. Check physical fit before use.
<!-- workshop:end -->

[Choose a size](#choose-a-size) · [Find a printer project](output/main/)

AI-generated CAD images and instructions. Errors possible.

## Summary

Mount components on the 15 mm hole grid used by the [OOBB system](https://github.com/oomlout/oomlout_oobb_version_5). This repository includes editable SolidCraft and OpenSCAD sources, print-adjusted STL files and laser-cut outlines.

This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.

[![CAD preview of an OOBB plate](parts/oobb_part_plate_basic_5_width_5_height_3_depth/3dpr_presentation.png)](parts/oobb_part_plate_basic_5_width_5_height_3_depth/)

[Open the example plate](parts/oobb_part_plate_basic_5_width_5_height_3_depth/)

## Details

[Editable sizes](config/part_details/) · [Regeneration notes](README_AI.md) · [Build setup](presentation/)

The current generated catalogue contains **195 parts**. [Browse OOBB navigation by size](navigation_oobb/oobb/part/plate/basic/).

Run `python action_make_all.py` to rebuild the configured selection. Run `python working_navigation.py` to refresh only documentation and navigation.

SolidCraft generates the printable meshes. The OpenSCAD files are editable alternatives. Each size folder in navigation includes its print-adjusted STL.

Run `python render_plates.py` to refresh the studio renders and documentation. Unchanged meshes reuse their existing renders.

Width and height use the 15 mm OOBB grid. Depth is in millimetres. Plate corners have a 7 mm radius. One-cell-wide strips have semicircular ends, and 1×1 plates are 14 mm diameter discs. The files have been checked digitally. Physical fit has not been tested for this release.

## Parts

### Choose a size

Width and height count holes on the 15 mm grid. Choose a depth in millimetres to open the matching design. Turn a rectangular plate through 90° if you need the opposite orientation.

<details>
<summary>Width 1 · 14 mm</summary>

| Grid | Outside (mm) | Depth (mm) |
| --- | --- | --- |
| 1 × 1 | 14 × 14 | [3](parts/oobb_part_plate_basic_1_width_1_height_3_depth/) · [6](parts/oobb_part_plate_basic_1_width_1_height_6_depth/) · [9](parts/oobb_part_plate_basic_1_width_1_height_9_depth/) · [12](parts/oobb_part_plate_basic_1_width_1_height_12_depth/) · [15](parts/oobb_part_plate_basic_1_width_1_height_15_depth/) · [18](parts/oobb_part_plate_basic_1_width_1_height_18_depth/) · [21](parts/oobb_part_plate_basic_1_width_1_height_21_depth/) · [24](parts/oobb_part_plate_basic_1_width_1_height_24_depth/) · [27](parts/oobb_part_plate_basic_1_width_1_height_27_depth/) · [30](parts/oobb_part_plate_basic_1_width_1_height_30_depth/) · [36](parts/oobb_part_plate_basic_1_width_1_height_36_depth/) · [42](parts/oobb_part_plate_basic_1_width_1_height_42_depth/) · [45](parts/oobb_part_plate_basic_1_width_1_height_45_depth/) · [48](parts/oobb_part_plate_basic_1_width_1_height_48_depth/) · [54](parts/oobb_part_plate_basic_1_width_1_height_54_depth/) · [60](parts/oobb_part_plate_basic_1_width_1_height_60_depth/) · [63](parts/oobb_part_plate_basic_1_width_1_height_63_depth/) · [70](parts/oobb_part_plate_basic_1_width_1_height_70_depth/) · [75](parts/oobb_part_plate_basic_1_width_1_height_75_depth/) |
| 1 × 2 | 14 × 29 | [3](parts/oobb_part_plate_basic_1_width_2_height_3_depth/) · [6](parts/oobb_part_plate_basic_1_width_2_height_6_depth/) · [9](parts/oobb_part_plate_basic_1_width_2_height_9_depth/) · [12](parts/oobb_part_plate_basic_1_width_2_height_12_depth/) · [15](parts/oobb_part_plate_basic_1_width_2_height_15_depth/) |
| 1 × 3 | 14 × 44 | [3](parts/oobb_part_plate_basic_1_width_3_height_3_depth/) · [6](parts/oobb_part_plate_basic_1_width_3_height_6_depth/) · [9](parts/oobb_part_plate_basic_1_width_3_height_9_depth/) · [12](parts/oobb_part_plate_basic_1_width_3_height_12_depth/) · [15](parts/oobb_part_plate_basic_1_width_3_height_15_depth/) |
| 1 × 4 | 14 × 59 | [3](parts/oobb_part_plate_basic_1_width_4_height_3_depth/) · [6](parts/oobb_part_plate_basic_1_width_4_height_6_depth/) · [9](parts/oobb_part_plate_basic_1_width_4_height_9_depth/) · [12](parts/oobb_part_plate_basic_1_width_4_height_12_depth/) · [15](parts/oobb_part_plate_basic_1_width_4_height_15_depth/) |
| 1 × 5 | 14 × 74 | [3](parts/oobb_part_plate_basic_1_width_5_height_3_depth/) · [6](parts/oobb_part_plate_basic_1_width_5_height_6_depth/) · [9](parts/oobb_part_plate_basic_1_width_5_height_9_depth/) · [12](parts/oobb_part_plate_basic_1_width_5_height_12_depth/) · [15](parts/oobb_part_plate_basic_1_width_5_height_15_depth/) |
| 1 × 6 | 14 × 89 | [3](parts/oobb_part_plate_basic_1_width_6_height_3_depth/) · [6](parts/oobb_part_plate_basic_1_width_6_height_6_depth/) · [9](parts/oobb_part_plate_basic_1_width_6_height_9_depth/) · [12](parts/oobb_part_plate_basic_1_width_6_height_12_depth/) · [15](parts/oobb_part_plate_basic_1_width_6_height_15_depth/) |
| 1 × 7 | 14 × 104 | [3](parts/oobb_part_plate_basic_1_width_7_height_3_depth/) · [6](parts/oobb_part_plate_basic_1_width_7_height_6_depth/) · [9](parts/oobb_part_plate_basic_1_width_7_height_9_depth/) · [12](parts/oobb_part_plate_basic_1_width_7_height_12_depth/) · [15](parts/oobb_part_plate_basic_1_width_7_height_15_depth/) |
| 1 × 8 | 14 × 119 | [3](parts/oobb_part_plate_basic_1_width_8_height_3_depth/) · [6](parts/oobb_part_plate_basic_1_width_8_height_6_depth/) · [9](parts/oobb_part_plate_basic_1_width_8_height_9_depth/) · [12](parts/oobb_part_plate_basic_1_width_8_height_12_depth/) · [15](parts/oobb_part_plate_basic_1_width_8_height_15_depth/) |
| 1 × 9 | 14 × 134 | [3](parts/oobb_part_plate_basic_1_width_9_height_3_depth/) · [6](parts/oobb_part_plate_basic_1_width_9_height_6_depth/) · [9](parts/oobb_part_plate_basic_1_width_9_height_9_depth/) · [12](parts/oobb_part_plate_basic_1_width_9_height_12_depth/) · [15](parts/oobb_part_plate_basic_1_width_9_height_15_depth/) |
| 1 × 10 | 14 × 149 | [3](parts/oobb_part_plate_basic_1_width_10_height_3_depth/) · [6](parts/oobb_part_plate_basic_1_width_10_height_6_depth/) · [9](parts/oobb_part_plate_basic_1_width_10_height_9_depth/) · [12](parts/oobb_part_plate_basic_1_width_10_height_12_depth/) · [15](parts/oobb_part_plate_basic_1_width_10_height_15_depth/) |
| 1 × 11 | 14 × 164 | [3](parts/oobb_part_plate_basic_1_width_11_height_3_depth/) · [6](parts/oobb_part_plate_basic_1_width_11_height_6_depth/) · [9](parts/oobb_part_plate_basic_1_width_11_height_9_depth/) · [12](parts/oobb_part_plate_basic_1_width_11_height_12_depth/) · [15](parts/oobb_part_plate_basic_1_width_11_height_15_depth/) |
| 1 × 12 | 14 × 179 | [3](parts/oobb_part_plate_basic_1_width_12_height_3_depth/) · [6](parts/oobb_part_plate_basic_1_width_12_height_6_depth/) · [9](parts/oobb_part_plate_basic_1_width_12_height_9_depth/) · [12](parts/oobb_part_plate_basic_1_width_12_height_12_depth/) · [15](parts/oobb_part_plate_basic_1_width_12_height_15_depth/) |
| 1 × 13 | 14 × 194 | [3](parts/oobb_part_plate_basic_1_width_13_height_3_depth/) · [6](parts/oobb_part_plate_basic_1_width_13_height_6_depth/) · [9](parts/oobb_part_plate_basic_1_width_13_height_9_depth/) · [12](parts/oobb_part_plate_basic_1_width_13_height_12_depth/) · [15](parts/oobb_part_plate_basic_1_width_13_height_15_depth/) |
| 1 × 14 | 14 × 209 | [3](parts/oobb_part_plate_basic_1_width_14_height_3_depth/) · [6](parts/oobb_part_plate_basic_1_width_14_height_6_depth/) · [9](parts/oobb_part_plate_basic_1_width_14_height_9_depth/) · [12](parts/oobb_part_plate_basic_1_width_14_height_12_depth/) · [15](parts/oobb_part_plate_basic_1_width_14_height_15_depth/) |
| 1 × 15 | 14 × 224 | [3](parts/oobb_part_plate_basic_1_width_15_height_3_depth/) · [6](parts/oobb_part_plate_basic_1_width_15_height_6_depth/) · [9](parts/oobb_part_plate_basic_1_width_15_height_9_depth/) · [12](parts/oobb_part_plate_basic_1_width_15_height_12_depth/) · [15](parts/oobb_part_plate_basic_1_width_15_height_15_depth/) |

</details>

<details>
<summary>Width 2 · 29 mm</summary>

| Grid | Outside (mm) | Depth (mm) |
| --- | --- | --- |
| 2 × 2 | 29 × 29 | [3](parts/oobb_part_plate_basic_2_width_2_height_3_depth/) · [6](parts/oobb_part_plate_basic_2_width_2_height_6_depth/) |
| 2 × 3 | 29 × 44 | [3](parts/oobb_part_plate_basic_2_width_3_height_3_depth/) · [6](parts/oobb_part_plate_basic_2_width_3_height_6_depth/) |
| 2 × 4 | 29 × 59 | [3](parts/oobb_part_plate_basic_2_width_4_height_3_depth/) · [6](parts/oobb_part_plate_basic_2_width_4_height_6_depth/) |
| 2 × 5 | 29 × 74 | [3](parts/oobb_part_plate_basic_2_width_5_height_3_depth/) · [6](parts/oobb_part_plate_basic_2_width_5_height_6_depth/) |
| 2 × 6 | 29 × 89 | [3](parts/oobb_part_plate_basic_2_width_6_height_3_depth/) · [6](parts/oobb_part_plate_basic_2_width_6_height_6_depth/) |
| 2 × 7 | 29 × 104 | [3](parts/oobb_part_plate_basic_2_width_7_height_3_depth/) · [6](parts/oobb_part_plate_basic_2_width_7_height_6_depth/) |
| 2 × 8 | 29 × 119 | [3](parts/oobb_part_plate_basic_2_width_8_height_3_depth/) · [6](parts/oobb_part_plate_basic_2_width_8_height_6_depth/) |
| 2 × 9 | 29 × 134 | [3](parts/oobb_part_plate_basic_2_width_9_height_3_depth/) · [6](parts/oobb_part_plate_basic_2_width_9_height_6_depth/) |
| 2 × 10 | 29 × 149 | [3](parts/oobb_part_plate_basic_2_width_10_height_3_depth/) · [6](parts/oobb_part_plate_basic_2_width_10_height_6_depth/) |

</details>

<details>
<summary>Width 3 · 44 mm</summary>

| Grid | Outside (mm) | Depth (mm) |
| --- | --- | --- |
| 3 × 3 | 44 × 44 | [3](parts/oobb_part_plate_basic_3_width_3_height_3_depth/) · [6](parts/oobb_part_plate_basic_3_width_3_height_6_depth/) |
| 3 × 4 | 44 × 59 | [3](parts/oobb_part_plate_basic_3_width_4_height_3_depth/) · [6](parts/oobb_part_plate_basic_3_width_4_height_6_depth/) |
| 3 × 5 | 44 × 74 | [3](parts/oobb_part_plate_basic_3_width_5_height_3_depth/) · [6](parts/oobb_part_plate_basic_3_width_5_height_6_depth/) |
| 3 × 6 | 44 × 89 | [3](parts/oobb_part_plate_basic_3_width_6_height_3_depth/) · [6](parts/oobb_part_plate_basic_3_width_6_height_6_depth/) |
| 3 × 7 | 44 × 104 | [3](parts/oobb_part_plate_basic_3_width_7_height_3_depth/) · [6](parts/oobb_part_plate_basic_3_width_7_height_6_depth/) |
| 3 × 8 | 44 × 119 | [3](parts/oobb_part_plate_basic_3_width_8_height_3_depth/) · [6](parts/oobb_part_plate_basic_3_width_8_height_6_depth/) |
| 3 × 9 | 44 × 134 | [3](parts/oobb_part_plate_basic_3_width_9_height_3_depth/) · [6](parts/oobb_part_plate_basic_3_width_9_height_6_depth/) |
| 3 × 10 | 44 × 149 | [3](parts/oobb_part_plate_basic_3_width_10_height_3_depth/) · [6](parts/oobb_part_plate_basic_3_width_10_height_6_depth/) |

</details>

<details>
<summary>Width 4 · 59 mm</summary>

| Grid | Outside (mm) | Depth (mm) |
| --- | --- | --- |
| 4 × 4 | 59 × 59 | [3](parts/oobb_part_plate_basic_4_width_4_height_3_depth/) · [6](parts/oobb_part_plate_basic_4_width_4_height_6_depth/) |
| 4 × 5 | 59 × 74 | [3](parts/oobb_part_plate_basic_4_width_5_height_3_depth/) · [6](parts/oobb_part_plate_basic_4_width_5_height_6_depth/) |
| 4 × 6 | 59 × 89 | [3](parts/oobb_part_plate_basic_4_width_6_height_3_depth/) · [6](parts/oobb_part_plate_basic_4_width_6_height_6_depth/) |
| 4 × 7 | 59 × 104 | [3](parts/oobb_part_plate_basic_4_width_7_height_3_depth/) · [6](parts/oobb_part_plate_basic_4_width_7_height_6_depth/) |
| 4 × 8 | 59 × 119 | [3](parts/oobb_part_plate_basic_4_width_8_height_3_depth/) · [6](parts/oobb_part_plate_basic_4_width_8_height_6_depth/) |
| 4 × 9 | 59 × 134 | [3](parts/oobb_part_plate_basic_4_width_9_height_3_depth/) · [6](parts/oobb_part_plate_basic_4_width_9_height_6_depth/) |
| 4 × 10 | 59 × 149 | [3](parts/oobb_part_plate_basic_4_width_10_height_3_depth/) · [6](parts/oobb_part_plate_basic_4_width_10_height_6_depth/) |

</details>

<details>
<summary>Width 5 · 74 mm</summary>

| Grid | Outside (mm) | Depth (mm) |
| --- | --- | --- |
| 5 × 5 | 74 × 74 | [3](parts/oobb_part_plate_basic_5_width_5_height_3_depth/) · [6](parts/oobb_part_plate_basic_5_width_5_height_6_depth/) |
| 5 × 6 | 74 × 89 | [3](parts/oobb_part_plate_basic_5_width_6_height_3_depth/) · [6](parts/oobb_part_plate_basic_5_width_6_height_6_depth/) |
| 5 × 7 | 74 × 104 | [3](parts/oobb_part_plate_basic_5_width_7_height_3_depth/) · [6](parts/oobb_part_plate_basic_5_width_7_height_6_depth/) |
| 5 × 8 | 74 × 119 | [3](parts/oobb_part_plate_basic_5_width_8_height_3_depth/) · [6](parts/oobb_part_plate_basic_5_width_8_height_6_depth/) |
| 5 × 9 | 74 × 134 | [3](parts/oobb_part_plate_basic_5_width_9_height_3_depth/) · [6](parts/oobb_part_plate_basic_5_width_9_height_6_depth/) |
| 5 × 10 | 74 × 149 | [3](parts/oobb_part_plate_basic_5_width_10_height_3_depth/) · [6](parts/oobb_part_plate_basic_5_width_10_height_6_depth/) |

</details>

<details>
<summary>Width 6 · 89 mm</summary>

| Grid | Outside (mm) | Depth (mm) |
| --- | --- | --- |
| 6 × 6 | 89 × 89 | [3](parts/oobb_part_plate_basic_6_width_6_height_3_depth/) · [6](parts/oobb_part_plate_basic_6_width_6_height_6_depth/) |
| 6 × 7 | 89 × 104 | [3](parts/oobb_part_plate_basic_6_width_7_height_3_depth/) · [6](parts/oobb_part_plate_basic_6_width_7_height_6_depth/) |
| 6 × 8 | 89 × 119 | [3](parts/oobb_part_plate_basic_6_width_8_height_3_depth/) · [6](parts/oobb_part_plate_basic_6_width_8_height_6_depth/) |
| 6 × 9 | 89 × 134 | [3](parts/oobb_part_plate_basic_6_width_9_height_3_depth/) · [6](parts/oobb_part_plate_basic_6_width_9_height_6_depth/) |
| 6 × 10 | 89 × 149 | [3](parts/oobb_part_plate_basic_6_width_10_height_3_depth/) · [6](parts/oobb_part_plate_basic_6_width_10_height_6_depth/) |

</details>

<details>
<summary>Width 7 · 104 mm</summary>

| Grid | Outside (mm) | Depth (mm) |
| --- | --- | --- |
| 7 × 7 | 104 × 104 | [3](parts/oobb_part_plate_basic_7_width_7_height_3_depth/) · [6](parts/oobb_part_plate_basic_7_width_7_height_6_depth/) |
| 7 × 8 | 104 × 119 | [3](parts/oobb_part_plate_basic_7_width_8_height_3_depth/) · [6](parts/oobb_part_plate_basic_7_width_8_height_6_depth/) |
| 7 × 9 | 104 × 134 | [3](parts/oobb_part_plate_basic_7_width_9_height_3_depth/) · [6](parts/oobb_part_plate_basic_7_width_9_height_6_depth/) |
| 7 × 10 | 104 × 149 | [3](parts/oobb_part_plate_basic_7_width_10_height_3_depth/) · [6](parts/oobb_part_plate_basic_7_width_10_height_6_depth/) |

</details>

<details>
<summary>Width 8 · 119 mm</summary>

| Grid | Outside (mm) | Depth (mm) |
| --- | --- | --- |
| 8 × 8 | 119 × 119 | [3](parts/oobb_part_plate_basic_8_width_8_height_3_depth/) · [6](parts/oobb_part_plate_basic_8_width_8_height_6_depth/) |
| 8 × 9 | 119 × 134 | [3](parts/oobb_part_plate_basic_8_width_9_height_3_depth/) · [6](parts/oobb_part_plate_basic_8_width_9_height_6_depth/) |
| 8 × 10 | 119 × 149 | [3](parts/oobb_part_plate_basic_8_width_10_height_3_depth/) · [6](parts/oobb_part_plate_basic_8_width_10_height_6_depth/) |

</details>

<details>
<summary>Width 9 · 134 mm</summary>

| Grid | Outside (mm) | Depth (mm) |
| --- | --- | --- |
| 9 × 9 | 134 × 134 | [3](parts/oobb_part_plate_basic_9_width_9_height_3_depth/) · [6](parts/oobb_part_plate_basic_9_width_9_height_6_depth/) |
| 9 × 10 | 134 × 149 | [3](parts/oobb_part_plate_basic_9_width_10_height_3_depth/) · [6](parts/oobb_part_plate_basic_9_width_10_height_6_depth/) |

</details>

<details>
<summary>Width 10 · 149 mm</summary>

| Grid | Outside (mm) | Depth (mm) |
| --- | --- | --- |
| 10 × 10 | 149 × 149 | [3](parts/oobb_part_plate_basic_10_width_10_height_3_depth/) · [6](parts/oobb_part_plate_basic_10_width_10_height_6_depth/) |

</details>

<details>
<summary>Width 11 · 164 mm</summary>

| Grid | Outside (mm) | Depth (mm) |
| --- | --- | --- |
| 11 × 3 | 164 × 44 | [3](parts/oobb_part_plate_basic_11_width_3_height_3_depth/) · [6](parts/oobb_part_plate_basic_11_width_3_height_6_depth/) |
| 11 × 5 | 164 × 74 | [3](parts/oobb_part_plate_basic_11_width_5_height_3_depth/) · [6](parts/oobb_part_plate_basic_11_width_5_height_6_depth/) |
| 11 × 11 | 164 × 164 | [3](parts/oobb_part_plate_basic_11_width_11_height_3_depth/) · [6](parts/oobb_part_plate_basic_11_width_11_height_6_depth/) |

</details>

<details>
<summary>Width 13 · 194 mm</summary>

| Grid | Outside (mm) | Depth (mm) |
| --- | --- | --- |
| 13 × 5 | 194 × 74 | [3](parts/oobb_part_plate_basic_13_width_5_height_3_depth/) · [6](parts/oobb_part_plate_basic_13_width_5_height_6_depth/) |
| 13 × 13 | 194 × 194 | [3](parts/oobb_part_plate_basic_13_width_13_height_3_depth/) · [6](parts/oobb_part_plate_basic_13_width_13_height_6_depth/) |

</details>

<details>
<summary>Width 15 · 224 mm</summary>

| Grid | Outside (mm) | Depth (mm) |
| --- | --- | --- |
| 15 × 3 | 224 × 44 | [3](parts/oobb_part_plate_basic_15_width_3_height_3_depth/) · [6](parts/oobb_part_plate_basic_15_width_3_height_6_depth/) |
| 15 × 5 | 224 × 74 | [3](parts/oobb_part_plate_basic_15_width_5_height_3_depth/) · [6](parts/oobb_part_plate_basic_15_width_5_height_6_depth/) |
| 15 × 15 | 224 × 224 | [3](parts/oobb_part_plate_basic_15_width_15_height_3_depth/) · [6](parts/oobb_part_plate_basic_15_width_15_height_6_depth/) |

</details>

Choose one plate for the required size. Native nominal and print-adjusted models are alternatives. Application-specific mounting hardware is not included in this catalogue.

## 3D Print

For a Bambu Lab P1S with a 0.4 mm nozzle and PLA, use the [plate index](output/main/README.md) to find a design in the [combined 3MF files](output/main/). Each part folder also has a single-design `working.3mf`.

Run `python working_3mf.py --slice` to rebuild and slice the printer projects from the production STLs.

## Assembly

Each plate is a single piece. Download its print-adjusted STL and prepare it in your slicer, or use the flat DXF for laser cutting.
<!-- oobb-presentation:end -->
