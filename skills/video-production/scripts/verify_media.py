#!/usr/bin/env python3
"""Inspect and decode a trusted local video; no network or file writes."""
import argparse
from fractions import Fraction
import json
import math
from pathlib import Path
import subprocess
import sys

def run(command, timeout):
    result = subprocess.run(command, capture_output=True, text=True, timeout=timeout, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"{command[0]} exited {result.returncode}: {result.stderr[-2000:]}")
    return result.stdout

def finite_positive(s):
    value = float(s)
    if not math.isfinite(value) or value <= 0:
        raise argparse.ArgumentTypeError("positive finite number required")
    return value

def positive_int(s):
    value = int(s)
    if value <= 0:
        raise argparse.ArgumentTypeError("positive integer required")
    return value

def positive_fraction(s):
    try:
        value = Fraction(s)
        if value <= 0:
            raise ValueError()
    except (ValueError, ZeroDivisionError):
        raise argparse.ArgumentTypeError("positive rational fps required")
    return value

def inspect(data, args):
    videos = [s for s in data.get("streams", []) if s.get("codec_type") == "video"
              and not s.get("disposition", {}).get("attached_pic")]
    audios = [s for s in data.get("streams", []) if s.get("codec_type") == "audio"]
    errors = []
    if not videos:
        return {"audio_streams": len(audios)}, ["no actual video stream"], None
    video = videos[0]
    info = {"video_streams": len(videos), "primary_stream_index": video["index"],
            "audio_streams": len(audios), "encoded_width": video.get("width"),
            "encoded_height": video.get("height"), "average_fps": video.get("avg_frame_rate"),
            "container_duration_seconds": data.get("format", {}).get("duration"),
            "video_duration_seconds": video.get("duration"), "codec": video.get("codec_name"),
            "color_space": video.get("color_space"), "color_transfer": video.get("color_transfer"),
            "display_side_data": video.get("side_data_list", [])}
    if args.width is not None and video.get("width") != args.width:
        errors.append("encoded width mismatch")
    if args.height is not None and video.get("height") != args.height:
        errors.append("encoded height mismatch")
    if args.fps is not None:
        try:
            observed = positive_fraction(video.get("avg_frame_rate", "0"))
            if observed != args.fps:
                errors.append(f"average fps mismatch: {observed} vs {args.fps}")
        except (argparse.ArgumentTypeError, TypeError):
            errors.append("average fps unavailable")
    if args.duration is not None:
        try:
            observed = finite_positive(info["container_duration_seconds"])
            if abs(observed - args.duration) > args.tolerance:
                errors.append(f"container duration mismatch: {observed} vs {args.duration}")
        except (argparse.ArgumentTypeError, ValueError, TypeError):
            errors.append("container duration unavailable")
    if args.require_audio and not audios:
        errors.append("required audio stream missing")
    return info, errors, video["index"]

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--width", type=positive_int)
    parser.add_argument("--height", type=positive_int)
    parser.add_argument("--fps", type=positive_fraction)
    parser.add_argument("--duration", type=finite_positive)
    parser.add_argument("--tolerance", type=finite_positive, default=0.05)
    parser.add_argument("--require-audio", action="store_true")
    parser.add_argument("--timeout", type=positive_int, default=300)
    args = parser.parse_args(argv)
    report = {"passed": False, "decoded": False, "errors": []}
    try:
        path = args.file.resolve(strict=True)
        if not path.is_file():
            raise ValueError("trusted local file required")
        raw = run(["ffprobe", "-v", "error", "-protocol_whitelist", "file,pipe",
                   "-show_streams", "-show_format", "-of", "json", str(path)], args.timeout)
        info, errors, stream_index = inspect(json.loads(raw), args)
        report["observed"] = info
        report["errors"].extend(errors)
        if stream_index is not None:
            # Decode actual primary picture and every audio stream. No encode/output file.
            run(["ffmpeg", "-nostdin", "-v", "error", "-xerror",
                 "-protocol_whitelist", "file,pipe", "-i", str(path),
                 "-map", f"0:{stream_index}", "-map", "0:a?", "-f", "null", "-"], args.timeout)
            report["decoded"] = True
        report["passed"] = report["decoded"] and not report["errors"]
    except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired, KeyError, TypeError) as exc:
        report["errors"].append(str(exc))
    print(json.dumps(report, indent=2))
    return 0 if report["passed"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
