"""Offline smoke: Blender planes -> FFmpeg assets -> MLT transition -> decode."""
from pathlib import Path
import json
import os
import struct
import subprocess
import tempfile
import zlib

W, H = 320, 180
HERE = Path(__file__).resolve().parent


def png(path, base, box=None, color=None):
    rows = bytearray()
    for y in range(H):
        rows.append(0)
        for x in range(W):
            rows.extend(color if box and box[0] <= x < box[2] and box[1] <= y < box[3] else base)
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 6, 0, 0, 0))
                     + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))


def main():
    with tempfile.TemporaryDirectory(prefix="bot-cinema-") as directory:
        tmp = Path(directory)
        env = dict(os.environ, QT_QPA_PLATFORM="offscreen", BLENDER_USER_CONFIG=str(tmp / "blender-config"))

        def run(*cmd):
            cmd = [str(x) for x in cmd]
            r = subprocess.run(cmd, cwd=tmp, env=env, capture_output=True, timeout=150)
            if r.returncode:
                raise RuntimeError(f"{cmd[0]} failed: {r.stderr.decode(errors='replace')[-3000:]}")
            return r.stdout

        png(tmp / "background.png", (38,45,54,255), (220,25,245,49), (45,70,245,255))
        png(tmp / "subject.png", (0,0,0,0), (130,60,166,111), (54,230,70,255))
        png(tmp / "foreground.png", (0,0,0,0), (45,108,91,177), (240,52,50,255))
        png(tmp / "card.png", (22,22,24,255), (100,82,220,98), (225,225,225,255))
        run("blender", "-b", "--factory-startup", "--python-exit-code", "1",
            "--python", HERE / "parallax_blender.py", "--", "--background", "background.png",
            "--subject", "subject.png", "--foreground", "foreground.png", "--output", "shot",
            "--frames", 24, "--width", W, "--height", H, "--travel", .3, "--samples", 1, "--render")
        if (len(list((tmp / "shot").glob("frame_*.png"))) != 24
                or not (tmp / "shot" / "shot.blend").is_file()):
            raise ValueError("incomplete Blender export")

        def centers(n):
            data = run("ffmpeg", "-v", "error", "-i", f"shot/frame_{n:04}.png",
                       "-f", "rawvideo", "-pix_fmt", "rgb24", "-")
            result = []
            for k in range(3):
                xs = []
                for i in range(0, len(data), 3):
                    px = data[i:i+3]
                    if px[k] > 130 and all(px[k] > 1.5 * px[j] for j in range(3) if j != k):
                        xs.append(i // 3 % W)
                if not xs:
                    raise ValueError(f"missing layer {k} on frame {n}")
                result.append(sum(xs) / len(xs))
            return result

        movement = [round(x-y, 1) for x,y in zip(centers(1), centers(24))]
        if not movement[0] > movement[1] > movement[2] > 2:
            raise ValueError(f"expected depth-dependent motion, got {movement}")
        for source, options, hz, output in (
            ("shot/frame_%04d.png", [], 400, "a.mp4"), ("card.png", ["-loop", "1"], 650, "b.mp4")
        ):
            run("ffmpeg", "-v", "error", *options, "-framerate", 24, "-i", source, "-f",
                "lavfi", "-i", f"sine=frequency={hz}:duration=1", "-t", 1, "-c:v", "libx264",
                "-pix_fmt", "yuv420p", "-c:a", "aac", output)
        run("melt", "-profile", "atsc_720p_24", "a.mp4", "in=0", "out=23", "b.mp4", "in=0",
            "out=23", "-mix", 8, "-mixer", "luma", "-mixer", "mix", "-consumer",
            "xml:review.mlt", "real_time=-1")
        run("melt", "review.mlt", "-consumer", "avformat:review.mp4", "vcodec=libx264",
            "acodec=aac", "real_time=-1", "terminate_on_pause=1")
        info = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-of", "json", "review.mp4"))
        streams = {v["codec_type"]: v for v in info["streams"]}
        if ("audio" not in streams or streams.get("video", {}).get("nb_frames") != "40"
                or streams["video"].get("r_frame_rate") != "24/1"):
            raise ValueError("unexpected MLT stream or frame count")
        run("ffmpeg", "-v", "error", "-xerror", "-i", "review.mp4", "-f", "null", "-")
        print("PASS: 24 Blender frames; foreground/subject/background px =", movement,
              "; MLT export 40 frames at 24 fps with audio")


if __name__ == "__main__":
    main()
