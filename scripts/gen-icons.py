#!/usr/bin/env python3
"""Generate Windows multi-res assets/icon.ico, macOS assets/icon.icns,
monochrome macOS trayTemplate icons, and 6 Dokie 192x192 notification
status icons under assets/pic/notify-*.png."""

from __future__ import annotations

import io
import math
import shutil
import struct
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
LOGO_PATH = ASSETS / "logo.png"
ICO_PATH = ASSETS / "icon.ico"
ICNS_PATH = ASSETS / "icon.icns"
TRAY_1X_PATH = ASSETS / "trayTemplate.png"
TRAY_2X_PATH = ASSETS / "trayTemplate@2x.png"
PIC_DIR = ASSETS / "pic"

NOTIFY_BADGES = [
    ("notify-done.png", (94, 122, 38, 255), "check"),
    ("notify-error.png", (196, 55, 40, 255), "bang"),
    ("notify-approval.png", (232, 163, 23, 255), "clock"),
    ("notify-question.png", (37, 99, 235, 255), "question"),
    ("notify-truncated.png", (201, 118, 56, 255), "dots"),
    ("notify-test.png", (107, 114, 128, 255), "star"),
]


def _render_app_icon_master() -> Image.Image:
    """Create 1024x1024 rounded-app-icon master with soft drop shadow from logo.png."""
    hi = 1024
    logo = Image.open(LOGO_PATH).convert("RGBA").resize((840, 840), Image.Resampling.LANCZOS)
    shadow_alpha = logo.getchannel("A").point(lambda v: int(v * 0.28))
    shadow = Image.new("RGBA", logo.size, (32, 34, 18, 0))
    shadow.putalpha(shadow_alpha)
    bg = Image.new("RGBA", (hi, hi), (0, 0, 0, 0))
    offset = (hi - 840) // 2
    bg.paste(shadow, (offset, offset + 14), shadow)
    bg = bg.filter(ImageFilter.GaussianBlur(radius=18))
    master = Image.new("RGBA", (hi, hi), (0, 0, 0, 0))
    master = Image.alpha_composite(master, bg)
    master.paste(logo, (offset, offset - 4), logo)
    return master


def build_ico() -> None:
    logo = Image.open(LOGO_PATH).convert("RGBA")
    sizes = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    logo.save(ICO_PATH, format="ICO", sizes=sizes)
    print(f"OK icon.ico -> {ICO_PATH} ({ICO_PATH.stat().st_size} bytes)")


def _pack_icns_pure_python(master: Image.Image) -> bytes:
    """Pack multi-resolution PNG-encoded Apple Icon Image (.icns) without macOS iconutil."""
    # Modern macOS & electron-builder support PNG chunks for all standard sizes
    specs = [
        (b"icp4", 16),
        (b"icp5", 32),
        (b"icp6", 64),
        (b"ic11", 32),    # 16x16@2x
        (b"ic12", 64),    # 32x32@2x
        (b"ic07", 128),
        (b"ic13", 256),   # 128x128@2x
        (b"ic08", 256),
        (b"ic14", 512),   # 256x256@2x
        (b"ic09", 512),
        (b"ic10", 1024),  # 512x512@2x
    ]
    chunks: list[bytes] = []
    for tag, size in specs:
        resized = master.resize((size, size), Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        resized.save(buf, format="PNG", optimize=True)
        png_data = buf.getvalue()
        chunks.append(struct.pack(">4sI", tag, 8 + len(png_data)) + png_data)
    body = b"".join(chunks)
    return struct.pack(">4sI", b"icns", 8 + len(body)) + body


def build_icns() -> None:
    master = _render_app_icon_master()
    if sys.platform == "darwin" and shutil.which("iconutil"):
        iconset = ROOT / "scratch_DokiePet.iconset"
        if iconset.exists():
            shutil.rmtree(iconset)
        iconset.mkdir(parents=True)
        try:
            entries = [
                ("icon_16x16.png", 16),
                ("icon_16x16@2x.png", 32),
                ("icon_32x32.png", 32),
                ("icon_32x32@2x.png", 64),
                ("icon_128x128.png", 128),
                ("icon_128x128@2x.png", 256),
                ("icon_256x256.png", 256),
                ("icon_256x256@2x.png", 512),
                ("icon_512x512.png", 512),
                ("icon_512x512@2x.png", 1024),
            ]
            for fname, sz in entries:
                master.resize((sz, sz), Image.Resampling.LANCZOS).save(iconset / fname, optimize=True)
            subprocess.run(["iconutil", "-c", "icns", str(iconset), "-o", str(ICNS_PATH)], check=True)
            print(f"OK icon.icns (iconutil) -> {ICNS_PATH} ({ICNS_PATH.stat().st_size} bytes)")
            return
        finally:
            if iconset.exists():
                shutil.rmtree(iconset)

    icns_bytes = _pack_icns_pure_python(master)
    ICNS_PATH.write_bytes(icns_bytes)
    print(f"OK icon.icns (pure-python) -> {ICNS_PATH} ({ICNS_PATH.stat().st_size} bytes)")


def build_notify_badges() -> None:
    PIC_DIR.mkdir(parents=True, exist_ok=True)
    base = Image.open(LOGO_PATH).convert("RGBA")
    for fname, color, kind in NOTIFY_BADGES:
        # Render supersampled 384x384 -> 192x192 for crisp vectors
        hi = 384
        canvas = Image.new("RGBA", (hi, hi), (0, 0, 0, 0))
        dokie = base.resize((340, 340), Image.Resampling.LANCZOS)
        canvas.paste(dokie, (12, 18), dokie)

        d = ImageDraw.Draw(canvas)
        cx, cy, r = 304, 304, 62
        d.ellipse((cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6), fill=(255, 255, 255, 255))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=color)
        w = (255, 255, 255, 255)
        if kind == "check":
            d.line([(cx - 28, cy + 2), (cx - 8, cy + 24), (cx + 30, cy - 22)], fill=w, width=12, joint="curve")
        elif kind == "bang":
            d.line([(cx, cy - 28), (cx, cy + 10)], fill=w, width=12)
            d.ellipse((cx - 7, cy + 20, cx + 7, cy + 34), fill=w)
        elif kind == "clock":
            d.ellipse((cx - 28, cy - 28, cx + 28, cy + 28), outline=w, width=8)
            d.line([(cx, cy - 16), (cx, cy + 2), (cx + 16, cy + 10)], fill=w, width=8, joint="curve")
        elif kind == "question":
            d.arc((cx - 18, cy - 28, cx + 18, cy + 4), start=190, end=20, fill=w, width=10)
            d.line([(cx, cy + 2), (cx, cy + 12)], fill=w, width=10)
            d.ellipse((cx - 6, cy + 20, cx + 6, cy + 32), fill=w)
        elif kind == "dots":
            for dx in (-22, 0, 22):
                d.ellipse((cx + dx - 6, cy - 6, cx + dx + 6, cy + 6), fill=w)
        elif kind == "star":
            d.line([(cx - 24, cy), (cx + 24, cy)], fill=w, width=10)
            d.line([(cx, cy - 24), (cx, cy + 24)], fill=w, width=10)

        out = canvas.resize((192, 192), Image.Resampling.LANCZOS)
        dst = PIC_DIR / fname
        out.save(dst, optimize=True)
    print(f"OK generated {len(NOTIFY_BADGES)} Dokie notify badges in {PIC_DIR}")


def build_tray_template() -> None:
    """Generate 18x18 & 36x36 monochrome black+alpha Dokie silhouette for macOS menu bar."""
    hi = 288
    mask = Image.new("L", (hi, hi), 0)
    d = ImageDraw.Draw(mask)

    # Dokie asymmetrical round ears: large left ear, smaller right ear
    d.ellipse((14, 24, 146, 156), fill=255)    # Big left ear
    d.ellipse((202, 92, 276, 166), fill=255)   # Smaller right ear
    # Plump round-oval head
    d.ellipse((58, 96, 258, 266), fill=255)

    # Negative-space 5-petal daisy cutout at left ear / head junction
    fx, fy = 112, 114
    petal_dist = 18
    petal_r = 11
    for i in range(5):
        ang = -math.pi / 2 + i * (2 * math.pi / 5)
        px = fx + math.cos(ang) * petal_dist
        py = fy + math.sin(ang) * petal_dist
        d.ellipse((px - petal_r, py - petal_r, px + petal_r, py + petal_r), fill=0)
    d.ellipse((fx - 10, fy - 10, fx + 10, fy + 10), fill=255)

    # Negative-space glossy bean eyes & round nose (strictly no mouth, no whiskers)
    d.ellipse((112, 162, 142, 198), fill=0)
    d.ellipse((182, 162, 212, 198), fill=0)
    d.ellipse((146, 198, 178, 224), fill=0)

    black_rgb = Image.new("RGB", (hi, hi), (0, 0, 0))
    rgba_hi = Image.merge("RGBA", (*black_rgb.split(), mask))
    rgba_2x = rgba_hi.resize((36, 36), Image.Resampling.LANCZOS)
    rgba_1x = rgba_hi.resize((18, 18), Image.Resampling.LANCZOS)
    rgba_2x.save(TRAY_2X_PATH, optimize=True)
    rgba_1x.save(TRAY_1X_PATH, optimize=True)
    print(f"OK tray templates -> {TRAY_1X_PATH} (18x18), {TRAY_2X_PATH} (36x36)")


def main() -> int:
    if not LOGO_PATH.exists():
        raise FileNotFoundError(f"Missing {LOGO_PATH}")
    build_ico()
    build_icns()
    build_tray_template()
    build_notify_badges()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
