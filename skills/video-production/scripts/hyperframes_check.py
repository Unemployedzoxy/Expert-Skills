"""Offline checks for a literal HyperFrames root and an optional local master."""
import argparse
import json
import math
import subprocess
from fractions import Fraction
from html.parser import HTMLParser
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


class Composition(HTMLParser):
    def __init__(self):
        super().__init__()
        self.duration = None
        self.template_depth = 0
        self.clips = []
        self.ids = set()

    def handle_endtag(self, tag):
        if tag == "template":
            self.template_depth = max(0, self.template_depth - 1)

    def handle_starttag(self, tag, attrs):
        if tag == "template":
            self.template_depth += 1
        if self.template_depth:
            return
        a = dict(attrs)
        if "data-composition-id" in a and self.duration is None:
            require((a["data-composition-id"] or "").strip(), "Empty composition id")
            self.duration = float(a["data-duration"])
            require(math.isfinite(self.duration) and self.duration > 0, "Invalid root duration")
            self.size = [int(a["data-width"]), int(a["data-height"])]
            require(min(self.size) > 0, "Invalid dimensions")
            return
        if tag not in ("audio", "video") and "clip" not in (a.get("class") or "").split():
            return
        key = (a.get("id") or "").strip()
        require(key and key not in self.ids, "Missing or duplicate clip id " + key)
        self.ids.add(key)
        start, length = float(a["data-start"]), float(a["data-duration"])
        require(start >= 0 and length > 0 and math.isfinite(start + length), key + " invalid timing")
        require(int(a["data-track-index"]) >= 0, key + " invalid track")
        if tag == "video":
            require(("muted" in a) != (a.get("data-has-audio") == "true"), key + " ambiguous sound")
        self.clips.append((key, start + length))


def verify(path, composition, fps, audio):
    require(path.is_file(), "Missing master")
    data = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-protocol_whitelist", "file", "-count_frames",
        "-show_streams", "-of", "json", str(path.resolve())
    ], timeout=180))
    streams = data["streams"]
    video = [s for s in streams if s["codec_type"] == "video"
             and not s.get("disposition", {}).get("attached_pic")]
    require(len(video) == 1, "Expected one video stream")
    v = video[0]
    require([v["width"], v["height"]] == composition.size, "Wrong dimensions")
    require(Fraction(v["avg_frame_rate"]) == fps, "Wrong frame rate")
    frames = int(v["nb_read_frames"])
    require(frames > 0 and abs(frames - composition.duration * fps) <= 1, "Wrong frame count")
    require(abs(float(v["duration"]) - composition.duration) <= 1 / fps, "Wrong video duration")
    require(any(s["codec_type"] == "audio" for s in streams) == (audio == "yes"), "Wrong audio presence")
    return frames


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--fps", type=Fraction)
    parser.add_argument("--audio", choices=["yes", "no"])
    args = parser.parse_args()
    if args.output and (not args.fps or args.fps <= 0 or not args.audio):
        parser.error("Supply --fps and --audio with --output")
    try:
        root = Composition()
        root.feed(args.html.read_text(encoding="utf-8"))
        root.close()
        require(root.duration is not None, "Missing composition")
        for key, end in root.clips:
            require(end <= root.duration + 1e-8, key + " exceeds duration")
        report = dict(seconds=root.duration, size=root.size, clips=len(root.clips))
        if args.output:
            report["decoded_frames"] = verify(args.output, root, args.fps, args.audio)
        print(json.dumps(report))
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError, subprocess.SubprocessError) as exc:
        parser.exit(1, f"Check failed: {exc}\n")


if __name__ == "__main__":
    main()
