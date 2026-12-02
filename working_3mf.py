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
    records = [yaml.safe_load(path.read_bytes()) for path in (ROOT / "parts").glob("*/working.yaml")]
    for record in sorted(records, key=lambda r: (r["width"], r["height"], r["depth"])):
        part_id = record["id"]
        if kwargs["filter"] not in part_id:
            continue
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
    main(**vars(parser.parse_args()))
    from working_navigation import generate_navigation
    generate_navigation(ROOT / "parts")
