"""Build the size picker and companion regeneration notes for the plate family."""
from collections import defaultdict
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent


def part_links(source, part, page, link):
    piece, = json.loads((source/"pieces.json").read_bytes())
    leaf = source / piece["folder"]
    config = source.parents[1] / "config/part_details" / source.name / "working.yaml"
    w, h, d = (part[key] for key in ("width", "height", "depth"))
    label = piece["links"]["a"]
    return [f'[<img src="{link(leaf/"3dpr.png", page)}" alt="{piece["name"]}" width="180">]({link(leaf, page)}/)', "",
            f'[{piece["name"]}]({link(leaf, page)}/) · Plate 1 · Slot 1 · [Code {label.split("/")[-1]}]({label})', "",
            f'The outside dimensions are {15*w-1} × {15*h-1} × {d} mm. '
            f'The 15 mm grid has {w*h} M6 positions and {(2*w-1)*(2*h-1)-w*h} additional M3 positions.', "",
            f'[Editable definition]({link(config, page)}) · [Build notes]({link(source/"README_AI.md", page)}) · '
            f'[Nominal view]({link(source/"true_presentation.png", page)}) · [Label]({link(source/"label_oomp.svg", page)})', ""]


def picker(entries, project, link):
    groups = defaultdict(list)
    for folder, part in entries:
        groups[part["width"], part["height"]].append((part["depth"], folder))
    lines = ["### Choose a size", "",
             "Width and height count holes on the 15 mm grid. Choose a depth in millimetres to open the matching design. "
             "Turn a rectangular plate through 90° if you need the opposite orientation.", ""]
    for width in sorted({key[0] for key in groups}):
        lines += ["<details>", f"<summary>Width {width} · {15*width-1} mm</summary>", "",
                  "| Grid | Outside (mm) | Depth (mm) |", "| --- | --- | --- |"]
        for w, h in sorted(groups):
            if w != width:
                continue
            links = " · ".join(f"[{d}]({link(f, project/'README.md')}/)" for d, f in sorted(groups[w,h]))
            lines.append(f"| {w} × {h} | {15*w-1} × {15*h-1} | {links} |")
        lines += ["", "</details>", ""]
    return lines


def notes(entries, project):
    example = next((f for f, p in entries if (p["width"], p["height"], p["depth"]) == (5, 5, 3)), entries[0][0])
    lines = ["# Plate catalogue regeneration", "", "Edit one [size record](config/part_details/) per grid and depth. "
             "For a new size, copy a record and change the folder name, taxonomy, dimensions and fabrication form together. "
             "Use the matching numeric width, height and depth. The two CAD backends use the same 15 mm pitch.", "",
             "Populate validates all selected records. The OOMP stage writes metadata and labels. "
             "The SCAD stage provides editable sources and alternate laser outlines. SolidCraft exports the production meshes. "
             "The print stage uses one physical object per plate. The studio sheet supplies the thumbnail for each indexed piece.", "",
             "Run from the repository root with the [build tools](presentation/) installed.", "", "~~~powershell",
             f"python action_make_all.py --filter {example.name} --slice", "python action_make_all.py --slice",
             "python working_verify.py --scad --require-slice", "~~~", "",
             "For a metadata change on a complete checkout, run `python action_make_all.py --reuse-cad`. "
             "This skips CAD export and studio rendering. For an existing size, follow the [native regeneration notes](SOLIDCRAFT_MIGRATION.md) before the full build. Native files already present are skipped. "
             "Use `python action_generate_readmes.py` for a documentation refresh.", "",
             "The P1S writer retains the plate-specific placement rule for the front-left exclusion. "
             "The print indexes retain slicer evidence only for unchanged archives. "
             "A single print needs no joining or stock cutting. Laser outlines are an alternative manufacturing route.", ""]
    (project/"README_AI.md").write_text("\n".join(lines), encoding="utf-8")
    for folder, part in entries:
        config = f"../../config/part_details/{folder.name}/working.yaml"
        lines = [f"# {part['width']} × {part['height']} OOBB {part['fabrication']['form']}, {part['depth']} mm", "",
                 f"[Source dimensions]({config}) · [Project workflow](../../README_AI.md) · [Print record](plates.yaml)", "",
                 "Use the full ID below to select just this design. Width and height are grid units. Depth is in millimetres.", "",
                 "~~~powershell", f"python action_make_all.py --filter {folder.name} --slice", "~~~", "",
                 "One printed object uses [piece 1](part_1/). The [production STL](3dpr_solidcraft.stl) is the print reference. "
                 "The [nominal STL](true_solidcraft.stl) and [laser outline](laser_flat.dxf) are alternatives. "
                 "Keep the hole grid and print orientation when comparing exports.", "",
                 part["fabrication"]["open_checks"], ""]
        (folder/"README_AI.md").write_text("\n".join(lines), encoding="utf-8")


def main(**kwargs):
    from working_navigation import generate_navigation
    generate_navigation(folder=Path(kwargs.get("root", ROOT))/"parts")


if __name__ == "__main__":
    main()
