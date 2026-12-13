import tempfile, unittest
from pathlib import Path
from PIL import Image
import pixel_art_v3
from pixel_art_v2 import validate_job, JobError

def sample():
    return {
        "schema":"pixel-art-job/v2","job_id":"v3-test-001","project":"V3 Test",
        "canvas":{"width":16,"height":16,"background":"#101018"},
        "palette":{"bone":"#E8D9B5"},
        "frames":[{"name":"idle","layers":[{"name":"base","operations":[
            {"op":"rect","x1":4,"y1":3,"x2":11,"y2":12,"color":"$bone","fill":True},
            {"op":"pixel","x":7,"y":6,"color":"#101018"}
        ]}]}]
    }

class V3Tests(unittest.TestCase):
    def test_v2_schema_remains_compatible(self):
        self.assertEqual(validate_job(sample())["job_id"],"v3-test-001")
    def test_verified_render_creates_decodable_preview(self):
        with tempfile.TemporaryDirectory() as d:
            result=pixel_art_v3.verified_render_job(sample(),d)
            self.assertIn("preview.png",result["files"])
            with Image.open(Path(d)/"preview.png") as im:
                self.assertEqual(im.size,(16,16))
    def test_invalid_coordinate_type_is_rejected(self):
        j=sample(); j["frames"][0]["layers"][0]["operations"][0]["x1"]=4.5
        with self.assertRaises(JobError): validate_job(j)

if __name__ == "__main__": unittest.main()
