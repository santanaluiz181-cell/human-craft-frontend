"""Deterministic frame-by-frame HTML/SVG/p5.brush renderer to PNG, ProRes 4444 (alpha), and MP4."""

import argparse
import functools
import http.server
import json
import os
import socketserver
import subprocess
import threading
from playwright.sync_api import sync_playwright

TEMPLATES_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "templates"))


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def launch_browser(playwright_instance):
    """Launch headless Chromium, preferring Edge on Windows."""
    try:
        return playwright_instance.chromium.launch(headless=True, channel="msedge")
    except Exception:
        return playwright_instance.chromium.launch(headless=True)


def encode_prores_alpha(frames_dir: str, out_mov: str, fps: int) -> None:
    """Encode transparent PNG sequence to ProRes 4444 (.mov) with 10-bit alpha channel."""
    pattern = os.path.join(frames_dir, "frame_%04d.png")
    cmd = [
        "ffmpeg", "-y",
        "-framerate", str(fps),
        "-i", pattern,
        "-c:v", "prores_ks",
        "-profile:v", "4444",
        "-pix_fmt", "yuva444p10le",
        out_mov,
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def encode_mp4(frames_dir: str, out_mp4: str, fps: int) -> str:
    """Encode PNG sequence to MP4, trying GPU encoders (AMF/NVENC) before libx264."""
    pattern = os.path.join(frames_dir, "frame_%04d.png")
    for codec in ("h264_amf", "h264_nvenc", "libx264"):
        cmd = [
            "ffmpeg", "-y",
            "-framerate", str(fps),
            "-i", pattern,
            "-c:v", codec,
            "-pix_fmt", "yuv420p",
            out_mp4,
        ]
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if res.returncode == 0:
            return codec
    raise RuntimeError("FFmpeg failed to encode MP4 with all available H.264 codecs.")


def render_sequence(
    out_dir: str,
    mode: str = "opening",
    alpha: bool = True,
    fps: int = 30,
    duration: float = 3.0,
    width: int = 1920,
    height: int = 1080,
    fmt: str = "prores",
    config: dict | None = None,
) -> dict:
    """Render deterministic PNG frames and encode video outputs."""
    if fps <= 0 or duration <= 0:
        raise ValueError("fps and duration must be positive numbers.")
    if fmt not in ("prores", "mp4", "both", "png"):
        raise ValueError(f"Unsupported format: {fmt}")

    os.makedirs(out_dir, exist_ok=True)
    frames_dir = os.path.join(out_dir, "frames")
    os.makedirs(frames_dir, exist_ok=True)

    total_frames = max(1, int(round(fps * duration)))
    handler = functools.partial(QuietHandler, directory=TEMPLATES_DIR)
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()

    url = f"http://127.0.0.1:{port}/title-card.html?alpha={1 if alpha else 0}&mode={mode}"

    try:
        with sync_playwright() as p:
            browser = launch_browser(p)
            page = browser.new_page(viewport={"width": width, "height": height})
            page.goto(url, wait_until="networkidle", timeout=30000)

            if config:
                page.evaluate("(cfg) => window.__SET_CONFIG(cfg)", config)

            for frame in range(total_frames):
                page.evaluate(
                    "(args) => window.__SEEK(args.frame, args.fps, args.total)",
                    {"frame": frame, "fps": fps, "total": total_frames},
                )
                frame_path = os.path.join(frames_dir, f"frame_{frame:04d}.png")
                page.screenshot(path=frame_path, omit_background=alpha)

            browser.close()
    finally:
        httpd.shutdown()
        httpd.server_close()

    outputs = {"frames_dir": frames_dir, "total_frames": total_frames}

    if fmt in ("prores", "both"):
        mov_path = os.path.join(out_dir, f"{mode}_alpha.mov")
        encode_prores_alpha(frames_dir, mov_path, fps)
        outputs["prores"] = mov_path

    if fmt in ("mp4", "both"):
        mp4_path = os.path.join(out_dir, f"{mode}.mp4")
        codec_used = encode_mp4(frames_dir, mp4_path, fps)
        outputs["mp4"] = mp4_path
        outputs["mp4_codec"] = codec_used

    return outputs


def main() -> None:
    parser = argparse.ArgumentParser(description="Render documentary title cards to PNG, ProRes 4444, and MP4.")
    parser.add_argument("--out", default="./render_out", help="Output directory.")
    parser.add_argument("--mode", choices=["opening", "lower-third"], default="opening")
    parser.add_argument("--alpha", action="store_true", help="Export transparent background PNGs / ProRes 4444.")
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--duration", type=float, default=3.0)
    parser.add_argument("--width", type=int, default=1920)
    parser.add_argument("--height", type=int, default=1080)
    parser.add_argument("--format", choices=["prores", "mp4", "both", "png"], default="both")
    parser.add_argument("--config", help="Optional JSON file with chapter, titlePrefix, struckWord, correction, subtitle.")
    args = parser.parse_args()

    cfg = None
    if args.config:
        with open(args.config, "r", encoding="utf-8") as f:
            cfg = json.load(f)

    result = render_sequence(
        out_dir=args.out,
        mode=args.mode,
        alpha=args.alpha,
        fps=args.fps,
        duration=args.duration,
        width=args.width,
        height=args.height,
        fmt=args.format,
        config=cfg,
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
