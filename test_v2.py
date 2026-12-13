import tempfile, unittest
from pathlib import Path
from PIL import Image
from pixel_art_v2 import validate_job, render_job, JobError

def sample():
    return {
        "schema":"pixel-art-job/v2","job_id":"test-001","project":"Test Sprite",
        "canvas":{"width":16,"height":16,"background":"#101018"},
        "palette":{"bone":"#E8D9B5"},
        "frames":[{"name":"idle","layers":[{"name":"base","operations":[
            {"op":"rect","x1":4,"y1":3,"x2":11,"y2":12,"color":"$bone","fill":True},
            {"op":"pixel","x":7,"y":6,"color":"#101018"}
        ]}]}]
    }

class V2Tests(unittest.TestCase):
    def test_valid_job(self):
        self.assertEqual(validate_job(sample())["job_id"],"test-001")
    def test_rejects_bad_schema(self):
        with self.assertRaises(JobError): validate_job({"schema":"wrong"})
    def test_rejects_oversized_canvas(self):
        j=sample(); j["canvas"]["width"]=513
        with self.assertRaises(JobError): validate_job(j)
    def test_rejects_unsupported_operation(self):
        j=sample(); j["frames"][0]["layers"][0]["operations"][0]["op"]="python"
        with self.assertRaises(JobError): validate_job(j)
    def test_render_exports_preview_and_sheet(self):
        with tempfile.TemporaryDirectory() as d:
            result=render_job(sample(),d)
            self.assertEqual(result["frames"],1)
            self.assertTrue((Path(d)/"preview.png").exists())
            self.assertTrue((Path(d)/"spritesheet.png").exists())
            self.assertEqual(Image.open(Path(d)/"preview.png").size,(16,16))
    def test_multiframe_gif(self):
        j=sample(); j["frames"].append(j["frames"][0])
        with tempfile.TemporaryDirectory() as d:
            result=render_job(j,d)
            self.assertEqual(result["frames"],2)
            self.assertTrue((Path(d)/"animation.gif").exists())

if __name__ == "__main__": unittest.main()
