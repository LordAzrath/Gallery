import base64
import unittest

import pixel_art_v2 as core

core_put_bytes = core.GitHub.put_bytes
import pixel_art_v3 as runner


class FakeGitHub:
    repo = "LordAzrath/Gallery"

    def __init__(self):
        self.files = {}
        self.put_count = 0

    def request(self, method, path, payload=None):
        if method == "GET":
            return self.files.get(path)
        if method == "PUT":
            self.put_count += 1
            self.files[path] = {
                "type": "file",
                "encoding": "base64",
                "content": payload["content"],
                "sha": "blob-" + str(self.put_count),
            }
            return self.files[path]
        raise AssertionError("Unexpected method: " + method)


class ImmutableRevisionGuardTests(unittest.TestCase):
    def test_only_revision_outputs_and_source_jobs_are_immutable(self):
        self.assertTrue(core.is_immutable_project_path(
            "Projects/eternal-pixel-dungeon/revisions/1/preview.png"))
        self.assertTrue(core.is_immutable_project_path(
            "Projects/eternal-pixel-dungeon/source-2.json"))
        self.assertTrue(core.is_immutable_project_path(
            "Projects/epd_test/revisions/3/preview.png"))
        self.assertFalse(core.is_immutable_project_path(
            "Projects/eternal-pixel-dungeon/project.json"))
        self.assertFalse(core.is_immutable_project_path(
            "Inbox/status/epd-test.json"))
        self.assertFalse(core.is_immutable_project_path(
            "Manifest/project-index.json"))

    def test_new_immutable_file_can_be_created(self):
        gh = FakeGitHub()
        path = "/repos/LordAzrath/Gallery/contents/Projects/epd/revisions/1/preview.png"
        core_put_bytes(gh, "Projects/epd/revisions/1/preview.png", b"png-data", "test")
        self.assertEqual(gh.put_count, 1)
        self.assertEqual(base64.b64decode(gh.files[path]["content"]), b"png-data")

    def test_identical_retry_is_a_noop(self):
        gh = FakeGitHub()
        core.GitHub.put_bytes(gh, "Projects/epd/revisions/1/preview.png", b"png-data", "first")
        core.GitHub.put_bytes(gh, "Projects/epd/revisions/1/preview.png", b"png-data", "retry")
        self.assertEqual(gh.put_count, 1)

    def test_different_content_cannot_replace_an_existing_revision(self):
        gh = FakeGitHub()
        core.GitHub.put_bytes(gh, "Projects/epd/revisions/1/preview.png", b"first", "first")
        with self.assertRaisesRegex(core.JobError, "Refusing to overwrite"):
            core.GitHub.put_bytes(gh, "Projects/epd/revisions/1/preview.png", b"second", "second")
        self.assertEqual(gh.put_count, 1)

    def test_mutable_status_files_remain_updatable(self):
        gh = FakeGitHub()
        core.GitHub.put_bytes(gh, "Inbox/status/epd-test.json", b"pending", "first")
        core.GitHub.put_bytes(gh, "Inbox/status/epd-test.json", b"completed", "second")
        self.assertEqual(gh.put_count, 2)


    def test_v3_verified_uploader_also_refuses_replacement(self):
        gh = FakeGitHub()
        runner.verified_put_bytes(gh, "Projects/epd/revisions/1/preview.png", b"first", "first")
        with self.assertRaisesRegex(core.JobError, "Refusing to overwrite"):
            runner.verified_put_bytes(gh, "Projects/epd/revisions/1/preview.png", b"second", "second")
        self.assertEqual(gh.put_count, 1)

    def test_preflight_detects_conflict_before_any_upload(self):
        gh = FakeGitHub()
        core.GitHub.put_bytes(gh, "Projects/epd/revisions/1/preview.png", b"old", "seed")
        before = gh.put_count
        with self.assertRaisesRegex(core.JobError, "Refusing to overwrite"):
            core.preflight_immutable_targets(gh, [
                ("Projects/epd/revisions/1/preview.png", b"new"),
                ("Projects/epd/revisions/1/spritesheet.png", b"new-sheet"),
            ])
        self.assertEqual(gh.put_count, before)


if __name__ == "__main__":
    unittest.main()
