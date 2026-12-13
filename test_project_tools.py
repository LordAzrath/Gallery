import json, tempfile, unittest, zipfile
from pathlib import Path
from PIL import Image
from scripts.project_tools import init_project, add_reference, review_asset, preflight, export_assets
from scripts.asset_library import build_catalog

class ProjectToolsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "Projects").mkdir()
        (self.root / "Manifest").mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def test_init_creates_scaffold_and_is_idempotent(self):
        folder = init_project("Test World", root=self.root)
        self.assertTrue((folder / "project.json").is_file())
        self.assertTrue((folder / "REFERENCES.md").is_file())
        self.assertTrue((folder / "revisions").is_dir())
        self.assertEqual(init_project("Test World", root=self.root), folder)
        with self.assertRaises(FileExistsError):
            init_project("Different World", slug="test-world", root=self.root)

    def test_reference_requires_http_url_and_appends(self):
        folder = init_project("Test World", root=self.root)
        add_reference("test-world", "Palette", "https://example.com/palette", notes="Warm/cool split", root=self.root)
        text = (folder / "REFERENCES.md").read_text("utf-8")
        self.assertIn("https://example.com/palette", text)
        with self.assertRaises(ValueError):
            add_reference("test-world", "Bad", "javascript:alert(1)", root=self.root)

    def test_review_overlay_and_export(self):
        folder = init_project("Test World", root=self.root)
        image_path = folder / "revisions" / "sprite.png"
        Image.new("RGBA", (16, 16), (255, 0, 0, 255)).save(image_path)
        relative = image_path.relative_to(self.root).as_posix()
        catalog = {"assets":[{"asset_id":"abc123","project_slug":"test-world","path":relative,
                             "name":"Test sprite","recommended_export_name":"test_sprite_frame_r01.png"}]}
        (self.root / "Manifest" / "asset-catalog.json").write_text(json.dumps(catalog), "utf-8")
        review_asset("abc123", "approved", "Looks good", root=self.root)
        review = json.loads((folder / "asset-review.json").read_text("utf-8"))
        self.assertEqual(review["assets"][relative]["status"], "approved")
        indexed = build_catalog(self.root)
        self.assertEqual(indexed["assets"][0]["status"], "approved")
        archive = export_assets(["abc123"], root=self.root)
        self.assertTrue(archive.is_file())
        with zipfile.ZipFile(archive) as zf:
            self.assertIn("test_sprite_frame_r01.png", zf.namelist())
            manifest = json.loads(zf.read("export-manifest.json"))
            self.assertEqual(manifest["assets"][0]["export_name"], "test_sprite_frame_r01.png")
        self.assertTrue(image_path.is_file())

    def test_review_rejects_catalogue_path_outside_project(self):
        folder = init_project("Test World", root=self.root)
        outside = self.root / "Projects" / "other-project"
        outside.mkdir()
        image_path = outside / "sprite.png"
        Image.new("RGBA", (4, 4)).save(image_path)
        relative = image_path.relative_to(self.root).as_posix()
        catalog = {"assets":[{"asset_id":"escape1","project_slug":"test-world","path":relative}]}
        (self.root / "Manifest" / "asset-catalog.json").write_text(json.dumps(catalog), "utf-8")
        with self.assertRaises(ValueError):
            review_asset("escape1", "approved", root=self.root)

    def test_export_rejects_catalogue_path_outside_projects(self):
        outside = self.root / "private.png"
        Image.new("RGBA", (4, 4)).save(outside)
        catalog = {"assets":[{"asset_id":"escape2","project_slug":"test-world","path":"private.png","name":"Private"}]}
        (self.root / "Manifest" / "asset-catalog.json").write_text(json.dumps(catalog), "utf-8")
        with self.assertRaises(FileNotFoundError):
            export_assets(["escape2"], root=self.root)

    def test_preflight_detects_corrupt_image(self):
        folder = init_project("Test World", root=self.root)
        (folder / "revisions" / "broken.png").write_bytes(b"not a png")
        results = preflight("test-world", root=self.root)
        self.assertTrue(any(line.startswith("ERROR:") for line in results))

    def test_preflight_passes_valid_image(self):
        folder = init_project("Test World", root=self.root)
        Image.new("RGBA", (8, 8), (0, 0, 0, 0)).save(folder / "revisions" / "ok.png")
        results = preflight("test-world", root=self.root)
        self.assertFalse(any(line.startswith("ERROR:") for line in results))

if __name__ == "__main__":
    unittest.main()
