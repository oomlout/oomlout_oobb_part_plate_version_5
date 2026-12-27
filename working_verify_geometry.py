"""Check the production mesh and independently compile the portable SCAD copy."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse
import subprocess
import tempfile

import numpy as np
import trimesh

from working_populate import records


def check(item):
    folder, part = item
    leaf = folder / "part_1"
    w, h, d = (part[key] for key in ("width", "height", "depth"))
    expected = [15*w-1, 15*h-1, d]
    holes = (2*w-1)*(2*h-1)
    production = trimesh.load_mesh(leaf / "3dpr.stl")
    assert production.is_volume and production.body_count == 1, folder
    assert production.euler_number == 2 - 2 * holes, folder
    assert np.allclose(production.extents, expected, atol=.001) and abs(production.bounds[0, 2]) < .001, folder
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "plate.scad"
        path.write_bytes((leaf/"3dpr.scad").read_bytes())
        target = path.with_suffix(".stl")
        run = subprocess.run(["openscad", "--backend", "Manifold", "--export-format", "binstl",
                              "-o", str(target), str(path)], capture_output=True)
        if run.returncode or not target.is_file():
            raise ValueError((folder, run.stderr[-500:]))
        alternate = trimesh.load_mesh(target)
        assert alternate.is_volume and alternate.body_count == 1, folder
        assert alternate.euler_number == production.euler_number, folder
        delta = abs(alternate.volume / production.volume - 1)
        error = np.abs(alternate.bounds - production.bounds).max()
        # The 50-sided OpenSCAD arcs and native tessellation have different chord errors.
        assert error < .02 and delta < .01, (folder, error, delta)
        return error, delta


def main(**kwargs):
    selected = kwargs.get("filter", "")
    workers = kwargs.get("workers", 2)
    results = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for i, values in enumerate(pool.map(check, records(filter=selected)), 1):
            results.append(values)
            if i % 20 == 0:
                print(f"Compiled and checked {i} standalone pieces", flush=True)
    print(len(results), "standalone SCAD checks. Maximum bound error (mm) and volume fraction", np.max(results, axis=0))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    main(**vars(parser.parse_args()))
