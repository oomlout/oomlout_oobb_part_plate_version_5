"""Exercise modular input validation and rebuild routing without CAD applications."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import yaml
import action_make_all
from working_populate import ROOT, definition, definitions


class PlateRecords(unittest.TestCase):
    def test_catalogue_has_unique_sizes_and_one_role_per_plate(self):
        records = definitions()
        keys = [(r["width"], r["height"], r["depth"]) for r in records]
        self.assertEqual(keys, sorted(set(keys)))
        for sample in ((1,1,75), (15,15,6), (5,5,3), (1,15,15)):
            self.assertIn(sample, keys)
        for part in records:
            piece, = part["oobb_details"]["printed_pieces"]
            self.assertEqual((piece["index"],piece["quantity"],piece["role"]), (1,1,"plate"))

    def test_bad_input_fails_before_writing(self):
        source = next((ROOT/"config/part_details").glob("*/working.yaml"))
        original = yaml.safe_load(source.read_bytes())
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / source.parent.name
            folder.mkdir()
            path = folder / "working.yaml"
            for key, bad in (("depth", 0), ("width", 999), ("taxonomy_6", "bad_height"),
                             ("height", True), ("printed_pieces", []), ("run_solidcraft", "yes")):
                with self.subTest(key=key):
                    path.write_text(yaml.safe_dump(dict(original, **{key:bad})))
                    with self.assertRaises(ValueError):
                        definition(path)
            with self.assertRaises(ValueError):
                definitions(root=tmp, filter="no_match")

    def test_reuse_runs_both_metadata_stages_without_exporting_or_rendering(self):
        with patch("working.run") as run:
            action_make_all.main(reuse_cad=True, filter="5_width", slice_profiles=True)
        options = run.call_args.kwargs
        self.assertEqual(options["filter"], "5_width")
        for flag in ("run_oomp_populate", "run_oomp", "run_3mf", "run_publication", "slice_profiles"):
            self.assertTrue(options[flag])
        for flag in ("run_scad", "run_solidcraft", "run_presentation", "run_action"):
            self.assertFalse(options[flag])
