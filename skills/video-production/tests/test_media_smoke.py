import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1]/"scripts"/"verify_media.py"

@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg/ffprobe not installed")
class MediaSmoke(unittest.TestCase):
    def test_real_media_and_negative_control(self):
        with tempfile.TemporaryDirectory() as d:
            file = Path(d)/"fixture.mkv"
            result = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-n",
                     "-f", "lavfi", "-i", "testsrc2=size=160x120:rate=24",
                     "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000",
                     "-t", "1", "-c:v", "mpeg4", "-c:a", "pcm_s16le", str(file)],
                     capture_output=True, text=True, timeout=60)
            self.assertEqual(result.returncode, 0, result.stderr)
            def check(*args):
                r = subprocess.run([sys.executable, str(SCRIPT), str(file), *args],
                        capture_output=True, text=True, timeout=60)
                return r.returncode, json.loads(r.stdout)
            code, data = check("--width", "160", "--height", "120", "--fps", "24/1",
                               "--duration", "1", "--require-audio")
            self.assertEqual(code, 0, data)
            self.assertTrue(data["decoded"])
            code, data = check("--width", "320")
            self.assertEqual(code, 1)
            self.assertFalse(data["passed"])
            self.assertIn("encoded width mismatch", data["errors"])
    def test_corrupt_input(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/"broken.mp4"
            p.write_bytes(b"not a media file")
            r = subprocess.run([sys.executable, str(SCRIPT), str(p)], capture_output=True, text=True, timeout=60)
            self.assertEqual(r.returncode, 1)
            self.assertFalse(json.loads(r.stdout)["passed"])
