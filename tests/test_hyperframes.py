import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/video-production/scripts/hyperframes_check.py"
HTML = """<div data-composition-id="main" data-width="320" data-height="180" data-duration="1">
<div class="clip" id="shot" data-start="0" data-duration="1" data-track-index="0"></div></div>"""


class TestHyperframes(unittest.TestCase):
    def check(self, html, *args, ok=True):
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "index.html"
            src.write_text(html, encoding="utf-8")
            result = subprocess.run([sys.executable, str(SCRIPT), str(src), *args],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode == 0, ok, result.stderr)

    def test_timing(self):
        self.assertEqual(SCRIPT.read_bytes(), (ROOT / "skills/motion-graphics/scripts/hyperframes_check.py").read_bytes())
        self.check(HTML)
        for value in ["0.1", "-1", "NaN", "inf"]:
            self.check(HTML.replace('start="0"', f'start="{value}"'), ok=False)
        self.check(HTML.replace('id="shot"', ''), ok=False)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg required")
    def test_master(self):
        with tempfile.TemporaryDirectory() as d:
            out = str(Path(d) / "test.mp4")
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                            "color=s=320x180:r=24:d=1", "-c:v", "mpeg4", out], check=True)
            for rate, audio, ok in [("24", "no", True), ("30", "no", False), ("24", "yes", False)]:
                self.check(HTML, "--output", out, "--fps", rate, "--audio", audio, ok=ok)
