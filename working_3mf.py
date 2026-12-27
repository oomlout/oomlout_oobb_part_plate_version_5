"""Project adapter for catalogues with one print-ready solid per design."""
import argparse
from pathlib import Path
import sys

import trimesh
import yaml

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "components/print_profiles"))
from print_projects import publish_print_projects, slice_print_projects
from project_summary import SummaryPlate


def main(**kwargs):
    kwargs.setdefault("filter", "")
    kwargs.setdefault("slice_profiles", False)
    plates = []
    from working_populate import records
    for folder, record in records(filter=kwargs["filter"]):
        part_id = folder.name
        piece, = record["oobb_details"]["printed_pieces"]
        source = Path("parts") / part_id / "3dpr_solidcraft.stl"
        mesh = trimesh.load_mesh(ROOT / source)
        if mesh.body_count != 1 or not mesh.is_volume:
            raise ValueError(f"Expected one closed printable plate in {source}")
        mesh._cache.clear()
        name = f"OOBB plate {record['width']} x {record['height']} - {record['depth']} mm"
        plates.append(SummaryPlate(
            part_id=part_id,
            name=name,
            pieces=[(name, mesh)],
            source_stls=[source.as_posix()],
            filaments=[piece["slot"]],
            notes="Print one copy in its supplied orientation.",
        ))
    indexes = publish_print_projects(
        repo_root=ROOT, title="OOBB plates", plates=plates,
        template=ROOT / "source_file/print_profiles/default.3mf", full_catalogue=not kwargs["filter"],
    )
    if kwargs["slice_profiles"]:
        slice_print_projects(indexes)
    return indexes


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    parser.add_argument("--slice", action="store_true", dest="slice_profiles")
    args = parser.parse_args()
    main(**vars(args))
    from working_navigation import generate_navigation
    generate_navigation(ROOT / "parts", selected=args.filter)
