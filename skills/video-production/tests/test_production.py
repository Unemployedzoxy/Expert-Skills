import argparse
import copy
import importlib.util
import json
from pathlib import Path
import unittest
from fractions import Fraction

BASE = Path(__file__).resolve().parents[1]
def load(name):
    spec = importlib.util.spec_from_file_location(name, BASE/"scripts"/(name+".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
plan = load("validate_production")
media = load("verify_media")

class Manifest(unittest.TestCase):
    def setUp(self):
        self.p = json.loads((BASE/"references/production.example.json").read_text())
    def test_valid(self):
        self.assertEqual(plan.validate(self.p), [])
    def test_gap(self):
        self.p["shots"][1]["start_frame"] += 1
        self.assertTrue(plan.validate(self.p))
    def test_overlap(self):
        self.p["shots"][1]["start_frame"] -= 1
        self.assertTrue(plan.validate(self.p))
    def test_draft(self):
        self.p["assets"][0]["status"] = "draft"
        self.assertTrue(plan.validate(self.p))
    def test_unknown_revision(self):
        self.p["shots"][0]["asset_refs"][0]["revision"] = "v2"
        self.assertTrue(plan.validate(self.p))
    def test_duplicate(self):
        self.p["assets"].append(copy.deepcopy(self.p["assets"][0]))
        self.assertTrue(plan.validate(self.p))
    def test_duration(self):
        self.p["duration_frames"] += 1
        self.assertTrue(plan.validate(self.p))
    def test_invalid_frame(self):
        self.p["shots"][0]["start_frame"] = False
        self.assertTrue(plan.validate(self.p))
    def test_malformed(self):
        self.assertTrue(plan.validate({"assets":[None],"shots":[None]}))

class Media(unittest.TestCase):
    def setUp(self):
        self.data = {"streams":[{"codec_type":"video","index":0,"width":320,"height":240,"avg_frame_rate":"24/1"},
                                {"codec_type":"audio","index":1}],"format":{"duration":"2.0"}}
        self.args = argparse.Namespace(width=320,height=240,fps=Fraction(24),duration=2,tolerance=0.05,require_audio=True)
    def test_match(self):
        self.assertEqual(media.inspect(self.data,self.args)[1], [])
    def test_mismatch(self):
        self.args.width = 1280
        self.args.fps = Fraction(30)
        self.args.duration = 3
        self.assertEqual(len(media.inspect(self.data,self.args)[1]),3)
    def test_missing_audio(self):
        self.data["streams"].pop()
        self.assertTrue(media.inspect(self.data,self.args)[1])
    def test_attached_picture(self):
        self.data["streams"][0]["disposition"] = {"attached_pic":1}
        self.assertIsNone(media.inspect(self.data,self.args)[2])
    def test_unknown_fps(self):
        self.data["streams"][0]["avg_frame_rate"] = "0/0"
        self.assertTrue(media.inspect(self.data,self.args)[1])

if __name__ == "__main__":
    unittest.main()
