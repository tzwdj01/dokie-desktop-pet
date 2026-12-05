#!/usr/bin/env python3
"""Dokie WebM production & Google Flow royal-blue (#1A6BFF) chroma-key pipeline.

Features:
1. Reads raw Google Flow Veo outputs from dokie-flow-kit/flow-raw/ (mp4/mov/webm/mkv).
2. Keys out pure royal-blue (#1A6BFF) background with edge despill & alpha <= 8 hard-zeroing.
3. Aligns character horizontal center & feet baseline (FEET_Y = 330 on 640x360 canvas).
4. Encodes to 640x360 24fps VP9 + alpha (yuva420p, -auto-alt-ref 0, alpha_mode=1, -an).
5. Verifies output stream metadata, four-corner zero alpha, and <= 1.2 MB file size.
"""

from __future__ import annotations

import argparse
from collections import deque
import re
import subprocess
import sys
from pathlib import Path
from typing import Iterable

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_RAW_DIR = ROOT / "dokie-flow-kit" / "flow-raw"
DEFAULT_OUT_DIR = ROOT / "assets" / "webm"

CANVAS_W = 640
CANVAS_H = 360
FPS = 24
FEET_Y = 330
MAX_WEBM_BYTES = int(1.2 * 1024 * 1024)  # 1.2 MB
KEY_BG_RGB = np.array([26.0, 107.0, 255.0], dtype=np.float32)  # #1A6BFF


def get_ffmpeg_exe() -> str:
    exe = imageio_ffmpeg.get_ffmpeg_exe()
    if not exe or not Path(exe).exists():
        raise RuntimeError("Cannot locate ffmpeg binary via imageio_ffmpeg.get_ffmpeg_exe().")
    return exe


def chroma_key_royal_blue(frame_rgb: np.ndarray, key_rgb: np.ndarray = KEY_BG_RGB) -> np.ndarray:
    """Border-connected soft royal-blue chroma key with fur edge despill and alpha <= 8 hard-zeroing.

    Protects interior highlights/props (e.g. mirror reflections, white eyes, cream keys).
    """
    h, w, _ = frame_rgb.shape
    arr = frame_rgb.astype(np.float32)
    R = arr[:, :, 0]
    G = arr[:, :, 1]
    B = arr[:, :, 2]

    border_pixels = np.concatenate([arr[0, :, :], arr[-1, :, :], arr[:, 0, :], arr[:, -1, :]], axis=0)
    local_key = np.median(border_pixels, axis=0) if len(border_pixels) > 0 else key_rgb

    blue_excess = B - np.maximum(R * 1.12, G * 1.04)
    dist_key = np.linalg.norm(arr - local_key[None, None, :], axis=2)
    bg_cand = (blue_excess > 14.0) & (dist_key < 165.0) & (R < 115.0) & (B > G * 1.12)

    # 4x downsampled border-connected BFS (~8ms/frame) intersected with full-res bg_cand
    h4, w4 = max(1, h // 4), max(1, w // 4)
    small = bg_cand[: h4 * 4, : w4 * 4].reshape(h4, 4, w4, 4).any(axis=(1, 3))
    ext_small = np.zeros((h4, w4), dtype=bool)
    q: deque[tuple[int, int]] = deque()
    for x in range(w4):
        if small[0, x]:
            ext_small[0, x] = True
            q.append((0, x))
        if small[h4 - 1, x] and not ext_small[h4 - 1, x]:
            ext_small[h4 - 1, x] = True
            q.append((h4 - 1, x))
    for y in range(h4):
        if small[y, 0] and not ext_small[y, 0]:
            ext_small[y, 0] = True
            q.append((y, 0))
        if small[y, w4 - 1] and not ext_small[y, w4 - 1]:
            ext_small[y, w4 - 1] = True
            q.append((y, w4 - 1))

    while q:
        cy, cx = q.popleft()
        for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
            if 0 <= ny < h4 and 0 <= nx < w4 and not ext_small[ny, nx] and small[ny, nx]:
                ext_small[ny, nx] = True
                q.append((ny, nx))

    ext_full = np.repeat(np.repeat(ext_small, 4, axis=0), 4, axis=1)
    if ext_full.shape != (h, w):
        pad_ext = np.ones((h, w), dtype=bool)
        pad_ext[: ext_full.shape[0], : ext_full.shape[1]] = ext_full
        ext_full = pad_ext
    # Also key trapped enclosed royal-blue pockets (e.g. between arm & mirror handle)
    # without touching pale interior reflections (mirror glass has high R & low blue_excess).
    enclosed_blue = (blue_excess > 48.0) & (dist_key < 85.0) & (R < 80.0) & (B > G * 1.40)
    exterior = (bg_cand & ext_full) | enclosed_blue

    ext_img = Image.fromarray((exterior.astype(np.uint8) * 255), mode="L")
    dilated = np.array(ext_img.filter(ImageFilter.MaxFilter(9)), dtype=np.uint8) > 127
    pure_bg = np.array(ext_img.filter(ImageFilter.MinFilter(3)), dtype=np.uint8) > 127
    fringe = dilated & (~pure_bg)

    bg_score = np.clip((blue_excess - 8.0) / 54.0, 0.0, 1.0) * np.clip((130.0 - dist_key) / 65.0, 0.0, 1.0)
    alpha = np.where(exterior, 1.0 - bg_score, 1.0)
    alpha = np.where(pure_bg, 0.0, alpha)

    alpha_u8_raw = np.clip(np.round(alpha * 255.0), 0, 255).astype(np.uint8)
    soft = np.array(
        Image.fromarray(alpha_u8_raw, mode="L").filter(ImageFilter.GaussianBlur(radius=0.55)),
        dtype=np.float32,
    ) / 255.0
    alpha = np.where(fringe, soft, alpha)
    alpha = np.where(pure_bg, 0.0, alpha)

    rg_cap = np.maximum(R, G)
    spill_mask = (alpha < 0.98) & (B > rg_cap)
    B_clean = np.where(spill_mask, np.minimum(B, rg_cap * 0.90), B)

    safe_a = np.maximum(alpha, 0.20)
    r_de = np.where(alpha < 0.95, np.clip((R - (1.0 - alpha) * local_key[0]) / safe_a, 0.0, 255.0), R)
    g_de = np.where(alpha < 0.95, np.clip((G - (1.0 - alpha) * local_key[1]) / safe_a, 0.0, 255.0), G)
    b_de = np.where(alpha < 0.95, np.clip((B_clean - (1.0 - alpha) * local_key[2]) / safe_a, 0.0, 255.0), B_clean)
    b_de = np.where(alpha < 0.95, np.minimum(b_de, np.maximum(r_de, g_de) * 0.95), b_de)

    alpha_u8 = np.clip(np.round(alpha * 255.0), 0, 255).astype(np.uint8)
    alpha_u8[alpha_u8 <= 8] = 0

    rgb_u8 = np.clip(np.round(np.dstack([r_de, g_de, b_de])), 0, 255).astype(np.uint8)
    rgb_u8[alpha_u8 == 0] = 0

    return np.dstack([rgb_u8, alpha_u8])


def align_frames_to_canvas(
    rgba_frames: list[np.ndarray],
    target_feet_y: int = FEET_Y,
    realign: bool = True,
) -> list[np.ndarray]:
    """Scale & align keyed RGBA frames to 640x360 with bottom anchored at FEET_Y=330."""
    if not rgba_frames:
        return []
    if not realign:
        out: list[np.ndarray] = []
        for f in rgba_frames:
            im = Image.fromarray(f, mode="RGBA")
            if im.size != (CANVAS_W, CANVAS_H):
                im = im.resize((CANVAS_W, CANVAS_H), Image.Resampling.LANCZOS)
            arr = np.array(im)
            arr[arr[:, :, 3] <= 8] = 0
            out.append(arr)
        return out

    # Compute global union bbox across the clip so relative jumping/bobbing is preserved
    h, w, _ = rgba_frames[0].shape
    min_x, min_y, max_x, max_y = w, h, 0, 0
    for f in rgba_frames:
        ys, xs = np.where(f[:, :, 3] > 24)
        if len(xs) == 0:
            continue
        min_x = min(min_x, int(xs.min()))
        min_y = min(min_y, int(ys.min()))
        max_x = max(max_x, int(xs.max()))
        max_y = max(max_y, int(ys.max()))

    if max_x <= min_x or max_y <= min_y:
        return [np.zeros((CANVAS_H, CANVAS_W, 4), dtype=np.uint8) for _ in rgba_frames]

    bbox_h = max_y - min_y + 1
    bbox_w = max_x - min_x + 1
    # Target visual height ~275px on 360px canvas (keeps ear top >= y=45, feet at y=330)
    scale = min(285.0 / bbox_h, 360.0 / bbox_w)
    new_w = max(1, int(round(w * scale)))
    new_h = max(1, int(round(h * scale)))

    scaled_cx = ((min_x + max_x) * 0.5) * scale
    scaled_bot = max_y * scale
    dx = int(round(CANVAS_W * 0.5 - scaled_cx))
    dy = int(round(target_feet_y - scaled_bot))

    out = []
    for f in rgba_frames:
        im = Image.fromarray(f, mode="RGBA").resize((new_w, new_h), Image.Resampling.LANCZOS)
        canvas = Image.new("RGBA", (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
        canvas.alpha_composite(im, (dx, dy))
        arr = np.array(canvas)
        arr[arr[:, :, 3] <= 8] = 0
        out.append(arr)
    return out


def encode_rgba_frames_to_webm(
    frames: Iterable[np.ndarray],
    out_path: Path,
    fps: int = FPS,
    crf: int = 30,
    bitrate: str = "0",
) -> None:
    """Pipe 640x360 RGBA frames directly to ffmpeg VP9 + yuva420p WebM."""
    ffmpeg = get_ffmpeg_exe()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        ffmpeg,
        "-y",
        "-f",
        "rawvideo",
        "-vcodec",
        "rawvideo",
        "-pix_fmt",
        "rgba",
        "-s",
        f"{CANVAS_W}x{CANVAS_H}",
        "-r",
        str(fps),
        "-i",
        "-",
        "-an",
        "-c:v",
        "libvpx-vp9",
        "-pix_fmt",
        "yuva420p",
        "-auto-alt-ref",
        "0",
        "-b:v",
        bitrate,
        "-crf",
        str(crf),
        "-deadline",
        "good",
        "-cpu-used",
        "2",
        "-metadata:s:v:0",
        "alpha_mode=1",
        str(out_path),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.stdin is not None
    try:
        for frame in frames:
            if frame.shape != (CANVAS_H, CANVAS_W, 4) or frame.dtype != np.uint8:
                raise ValueError(f"Expected ({CANVAS_H}, {CANVAS_W}, 4) uint8 frame, got {frame.shape} {frame.dtype}")
            proc.stdin.write(frame.tobytes())
        proc.stdin.close()
        stderr = proc.stderr.read().decode("utf-8", errors="replace") if proc.stderr else ""
        ret = proc.wait()
        if ret != 0:
            raise RuntimeError(f"ffmpeg failed ({ret}) for {out_path}:\n{stderr[-800:]}")
    except Exception:
        proc.kill()
        raise


def decode_video_rgb_frames(src_path: Path) -> list[np.ndarray]:
    """Read input video frames via ffmpeg at 24fps RGB24."""
    ffmpeg = get_ffmpeg_exe()
    # Probe source width/height from ffmpeg stderr
    probe = subprocess.run([ffmpeg, "-i", str(src_path)], capture_output=True, text=True)
    m = re.search(r"(\d{2,5})x(\d{2,5})", probe.stderr)
    if not m:
        raise RuntimeError(f"Could not determine video resolution for {src_path}")
    w, h = int(m.group(1)), int(m.group(2))

    cmd = [
        ffmpeg,
        "-i",
        str(src_path),
        "-r",
        str(FPS),
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-",
    ]
    res = subprocess.run(cmd, capture_output=True, check=True)
    raw = res.stdout
    frame_bytes = w * h * 3
    n_frames = len(raw) // frame_bytes
    frames: list[np.ndarray] = []
    for i in range(n_frames):
        chunk = raw[i * frame_bytes : (i + 1) * frame_bytes]
        frames.append(np.frombuffer(chunk, dtype=np.uint8).reshape((h, w, 3)).copy())
    return frames


def verify_webm(webm_path: Path) -> dict[str, object]:
    """Verify 640x360, vp9, yuva420p, alpha_mode=1, no audio, 4-corner alpha==0, <1.2MB."""
    ffmpeg = get_ffmpeg_exe()
    if not webm_path.exists():
        raise FileNotFoundError(webm_path)
    size_bytes = webm_path.stat().st_size
    if size_bytes <= 0 or size_bytes >= MAX_WEBM_BYTES:
        raise AssertionError(f"{webm_path.name}: size {size_bytes} out of range (0, {MAX_WEBM_BYTES})")

    # Inspect stream metadata via ffmpeg -c:v libvpx-vp9 -i (decodes BlockAdditional alpha as yuva420p)
    info = subprocess.run([ffmpeg, "-c:v", "libvpx-vp9", "-i", str(webm_path)], capture_output=True, text=True).stderr
    if "vp9" not in info.lower():
        raise AssertionError(f"{webm_path.name}: not VP9:\n{info}")
    if "yuva420p" not in info.lower():
        raise AssertionError(f"{webm_path.name}: missing yuva420p:\n{info}")
    if f"{CANVAS_W}x{CANVAS_H}" not in info:
        raise AssertionError(f"{webm_path.name}: not {CANVAS_W}x{CANVAS_H}:\n{info}")
    if "24 fps" not in info:
        raise AssertionError(f"{webm_path.name}: not 24 fps:\n{info}")
    if "alpha_mode" not in info.lower() or not re.search(r"alpha_mode\s*:\s*1", info, re.I):
        raise AssertionError(f"{webm_path.name}: missing alpha_mode=1:\n{info}")
    if re.search(r"Stream #\d+:\d+.*Audio:", info):
        raise AssertionError(f"{webm_path.name}: unexpected audio stream:\n{info}")

    # Decode with libvpx-vp9 explicitly to inspect true alpha plane at all 4 corners!
    dec = subprocess.run(
        [
            ffmpeg,
            "-c:v",
            "libvpx-vp9",
            "-i",
            str(webm_path),
            "-f",
            "rawvideo",
            "-pix_fmt",
            "rgba",
            "-",
        ],
        capture_output=True,
        check=True,
    )
    frame_bytes = CANVAS_W * CANVAS_H * 4
    n_frames = len(dec.stdout) // frame_bytes
    if n_frames == 0:
        raise AssertionError(f"{webm_path.name}: decoded 0 frames")

    max_corner_alpha = 0
    for i in range(n_frames):
        arr = np.frombuffer(
            dec.stdout[i * frame_bytes : (i + 1) * frame_bytes],
            dtype=np.uint8,
        ).reshape((CANVAS_H, CANVAS_W, 4))
        corners = (
            int(arr[0, 0, 3]),
            int(arr[0, CANVAS_W - 1, 3]),
            int(arr[CANVAS_H - 1, 0, 3]),
            int(arr[CANVAS_H - 1, CANVAS_W - 1, 3]),
        )
        max_corner_alpha = max(max_corner_alpha, *corners)
        if any(c != 0 for c in corners):
            raise AssertionError(f"{webm_path.name} frame {i}: non-zero corner alpha {corners}")
        if i in (0, n_frames // 2, n_frames - 1):
            trans_ratio = float(np.mean(arr[:, :, 3] == 0))
            if trans_ratio < 0.35:
                raise AssertionError(f"{webm_path.name} frame {i}: low transparent ratio {trans_ratio:.2%}")
            # Guard against unkeyed royal-blue rectangle surviving inside the canvas
            blue_ex = arr[:, :, 2].astype(np.int16) - np.maximum(arr[:, :, 0], arr[:, :, 1]).astype(np.int16)
            opaque_blue_ratio = float(np.mean((arr[:, :, 3] > 200) & (blue_ex > 35)))
            if opaque_blue_ratio > 0.02:
                raise AssertionError(f"{webm_path.name} frame {i}: opaque blue box residue {opaque_blue_ratio:.2%}")

    return {
        "file": webm_path.name,
        "bytes": size_bytes,
        "frames": n_frames,
        "fps": FPS,
        "max_corner_alpha": max_corner_alpha,
    }


def process_raw_video(src: Path, dst: Path, realign: bool = True, crf: int = 30) -> dict[str, object]:
    rgb_frames = decode_video_rgb_frames(src)
    rgba_frames = [chroma_key_royal_blue(f) for f in rgb_frames]
    aligned = align_frames_to_canvas(rgba_frames, target_feet_y=FEET_Y, realign=realign)
    encode_rgba_frames_to_webm(aligned, dst, fps=FPS, crf=crf)
    return verify_webm(dst)


def main() -> int:
    parser = argparse.ArgumentParser(description="Dokie Google Flow #1A6BFF -> VP9 Alpha WebM pipeline")
    parser.add_argument("--raw-dir", type=Path, default=DEFAULT_RAW_DIR, help="Input dir with Flow videos")
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR, help="Output dir for .webm files")
    parser.add_argument("--crf", type=int, default=30, help="VP9 CRF quality (default 30)")
    parser.add_argument("--no-realign", action="store_true", help="Skip FEET_Y=330 bbox realignment")
    parser.add_argument("--verify-only", action="store_true", help="Only verify existing .webm files in --out-dir")
    args = parser.parse_args()

    if args.verify_only:
        webms = sorted(args.out_dir.glob("*.webm"))
        if not webms:
            print(f"No .webm files found in {args.out_dir}", file=sys.stderr)
            return 1
        for w in webms:
            res = verify_webm(w)
            print(f"OK {res['file']} | {res['bytes']} B | {res['frames']} frames | corner_alpha={res['max_corner_alpha']}")
        return 0

    if not args.raw_dir.exists():
        print(f"Raw directory does not exist: {args.raw_dir}", file=sys.stderr)
        return 1

    exts = {".mp4", ".mov", ".webm", ".mkv"}
    sources = sorted(p for p in args.raw_dir.iterdir() if p.is_file() and p.suffix.lower() in exts)
    if not sources:
        print(f"No raw videos (.mp4/.mov/.webm/.mkv) found in {args.raw_dir}")
        return 0

    for src in sources:
        dst = args.out_dir / f"{src.stem}.webm"
        print(f"Processing {src.name} -> {dst.name} ...")
        res = process_raw_video(src, dst, realign=not args.no_realign, crf=args.crf)
        print(f"  OK {res['file']} | {res['bytes']} B | {res['frames']} frames | corner_alpha={res['max_corner_alpha']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
