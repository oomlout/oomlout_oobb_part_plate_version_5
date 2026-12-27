"""Load size records, preserving the printer catalogue's numeric order."""
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent


def definition(path):
    data = yaml.safe_load(path.read_bytes())
    w, h, d = (data[key] for key in ("width", "height", "depth"))
    if not all(type(n) is int and n > 0 for n in (w, h, d)) or d < 3:
        raise ValueError(f"Check grid units and depth in {path}")
    expected = ("oobb", "part", "plate", "basic", f"{w}_width", f"{h}_height", f"{d}_depth")
    if (path.parent.name != "_".join(expected) or
            tuple(data.get(f"taxonomy_{i}") for i in range(1, 8)) != expected or
            any(data.get(f"taxonomy_{i}") for i in range(8, 16))):
        raise ValueError(f"Taxonomy mismatch in {path}")
    if (data["item_specific"] != "basic" or data["oobb_type"] != "plate" or "oobb_details" in data or
            data["units"] != dict(width="OOBB", height="OOBB", depth="mm")):
        raise ValueError(f"Unexpected geometry override or units in {path}")
    specs = data.pop("printed_pieces")
    if len(specs) != 1 or specs[0] != dict(index=1, role="plate", quantity=1, plate=1, slot=1, source="3dpr"):
        raise ValueError(f"Expected one plate in slot 1 in {path}")
    form = "disc" if (w, h) == (1, 1) else "strip" if min(w, h) == 1 else "plate"
    fabrication = data["fabrication"]
    if (fabrication["form"] != form or fabrication["cut_stock"] or fabrication["assembly"]
            or fabrication["grid_mm"] != 15 or fabrication["edge_allowance_mm"] != 1):
        raise ValueError(f"Unexpected plate recipe in {path}")
    specs[0]["name"] = f"OOBB {form} {w} x {h} - {d} mm"
    from working_oomp_populate import apply_taxonomy
    import working_cad
    apply_taxonomy(data)
    data["oobb_details"]["printed_pieces"] = specs
    working_cad.validate(data["oobb_details"])
    return data


def definitions(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    selected = kwargs.get("filter", "")
    parts = []
    for path in sorted((root/"config/part_details").glob("*/working.yaml")):
        if selected in path.parent.name:
            parts.append(definition(path))
    if not parts:
        raise ValueError(f"No plate definition matches {selected!r}")
    return sorted(parts, key=lambda r: (r["width"], r["height"], r["depth"]))


def records(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    selected = kwargs.get("filter", "")
    for spec in definitions(root=root, filter=selected):
        identity = "_".join(spec[f"taxonomy_{i}"] for i in range(1, 8))
        folder = root / "parts" / identity
        part = yaml.safe_load((folder / "working.yaml").read_bytes())
        if part["id"] != identity or any(part.get(k) != v for k, v in spec.items()):
            raise ValueError(f"Stale metadata for {identity}. Rebuild from populate.")
        yield folder, part


if __name__ == "__main__":
    from working_oomp_populate import main
    main()
