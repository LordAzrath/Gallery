import json
import tempfile
import unittest
from pathlib import Path
from PIL import Image
from scripts import asset_library

class AssetLibraryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        project = self.root / "Projects" / "astral-phoenix-drake"
        revision = project / "revisions" / "2"
        revision.mkdir(parents=True)
        (project / "source-2.json").write_text(json.dumps({
            "project": "Astral Phoenix Drake", "tags": ["creature", "fantasy"],
            "palette": {"fire": "#FF4400", "gold": "#FFCC00"},
            "metadata": {"status": "approved", "asset_type": "character", "iteration": 2, "mode": "autonomous"},
            "frames": [{"name": "idle", "layers": []}]
        }), "utf-8")
        Image.new("RGBA", (32, 32), (255, 0, 0, 255)).save(revision / "preview.png")
        Image.new("RGBA", (32, 32), (255, 0, 0, 255)).save(revision / "frame-001-idle.png")

    def tearDown(self):
        self.temp.cleanup()

    def test_catalogue_indexes_images_and_detects_duplicates(self):
        catalog = asset_library.build_catalog(self.root)
        self.assertEqual(catalog["asset_count"], 2)
        self.assertEqual(catalog["project_count"], 1)
        self.assertEqual(catalog["duplicate_groups"], 1)
        self.assertEqual(catalog["assets"][0]["width"], 32)
        self.assertEqual(catalog["assets"][0]["iteration"], 2)
        self.assertEqual(catalog["assets"][0]["mode"], "autonomous")

    def test_search_matches_multiple_terms_and_filters(self):
        catalog = asset_library.build_catalog(self.root)
        found = asset_library.search_assets(catalog, "astral idle", role="frame")
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0]["role"], "frame")
        dimension_match = asset_library.search_assets(catalog, "32x32", status="approved")
        self.assertEqual(len(dimension_match), 2)

    def test_recommended_filename_is_safe_and_revision_aware(self):
        catalog = asset_library.build_catalog(self.root)
        name = next(a["recommended_export_name"] for a in catalog["assets"] if a["role"] == "frame")
        self.assertEqual(name, "astral-phoenix-drake_idle_frame_r02.png")

if __name__ == "__main__":
    unittest.main()
