"""Frame rendering engine. Every frame is a Pillow Image."""

from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, random, os
from dataclasses import dataclass
from typing import Tuple, Optional, Callable


@dataclass
class FrameContext:
    width: int = 1080
    height: int = 1920
    fps: int = 30
    font_cn: str = ""
    font_cn_bold: str = ""
    font_en: str = ""

    def __post_init__(self):
        if not self.font_cn:
            self.font_cn = self._find_font(["msyh.ttc", "simhei.ttf"])
        if not self.font_cn_bold:
            self.font_cn_bold = self._find_font(["msyhbd.ttc", "msyh.ttc", "simhei.ttf"])

    @staticmethod
    def _find_font(names: list) -> str:
        font_dirs = [
            r"C:\Windows\Fonts",
            "/usr/share/fonts",
            "/System/Library/Fonts",
        ]
        for d in font_dirs:
            if os.path.isdir(d):
                for name in names:
                    path = os.path.join(d, name)
                    if os.path.isfile(path):
                        return path
        return names[0]  # fallback


# ---------------------------------------------------------------------------
# Drawing primitives
# ---------------------------------------------------------------------------

def gradient_bg(w: int, h: int, c1: tuple, c2: tuple) -> Image.Image:
    """Vertical gradient from c1 (top) to c2 (bottom)."""
    base = Image.new("RGB", (w, h))
    for y in range(0, h, 2):  # step by 2 for speed
        ratio = y / h
        r = int(c1[0] + (c2[0] - c1[0]) * ratio)
        g = int(c1[1] + (c2[1] - c1[1]) * ratio)
        b = int(c1[2] + (c2[2] - c1[2]) * ratio)
        for x in range(w):
            base.putpixel((x, y), (r, g, b))
            if y + 1 < h:
                base.putpixel((x, y + 1), (r, g, b))
    return base


def draw_text_center(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.FreeTypeFont,
    y: int,
    w: int,
    color: tuple = (255, 255, 255),
):
    """Draw horizontally centered text."""
    bbox = draw.textbbox((0, 0), text, font=font)
    x = (w - (bbox[2] - bbox[0])) // 2
    draw.text((x, y), text, font=font, fill=color)


def draw_text_multiline_center(
    draw: ImageDraw.ImageDraw,
    lines: list,
    y_start: int,
    w: int,
    font: ImageFont.FreeTypeFont,
    line_spacing: int = 0,
    color: tuple = (255, 255, 255),
):
    """Draw multiple lines centered horizontally."""
    y = y_start
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        x = (w - (bbox[2] - bbox[0])) // 2
        draw.text((x, y), line, font=font, fill=color)
        y += (bbox[3] - bbox[1]) + line_spacing


def rounded_box(
    draw: ImageDraw.ImageDraw,
    xy: tuple,
    radius: int,
    fill: tuple,
    outline: tuple = None,
    width: int = 0,
):
    """Draw rounded rectangle with alpha-aware fill."""
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


# ---------------------------------------------------------------------------
# Animation helpers
# ---------------------------------------------------------------------------

def ease_out_cubic(t: float) -> float:
    return 1 - (1 - t) ** 3


def ease_in_out(t: float) -> float:
    return 3 * t**2 - 2 * t**3


def fade_alpha(t: float, start: float = 0.0, duration: float = 0.3) -> int:
    """Return alpha value (0-255) for a fade-in at time t."""
    if t < start:
        return 0
    progress = min(1.0, (t - start) / duration)
    return int(255 * ease_out_cubic(progress))


def slide_y(t: float, start: float, duration: float, distance: float = 30) -> float:
    """Slide up from below. Returns y-offset that decreases to 0."""
    if t < start:
        return distance
    progress = min(1.0, (t - start) / duration)
    return distance * (1 - ease_out_cubic(progress))


def zoom_scale(t: float, start: float, duration: float, from_scale: float = 0.7) -> float:
    """Zoom in from from_scale to 1.0."""
    if t < start:
        return from_scale
    progress = min(1.0, (t - start) / duration)
    return from_scale + (1.0 - from_scale) * ease_out_cubic(progress)


def pulse(t: float, speed: float = 6.0, amount: float = 0.03) -> float:
    """Ongoing pulse: 1.0 +/- amount * sin(t * speed)."""
    return 1.0 + amount * math.sin(t * speed)


# ---------------------------------------------------------------------------
# Product image helpers
# ---------------------------------------------------------------------------

def load_product(path: str, target_width: int) -> Image.Image:
    """Load product image, resize to target_width maintaining aspect ratio."""
    img = Image.open(path).convert("RGBA")
    w, h = img.size
    new_h = int(h * target_width / w)
    return img.resize((target_width, new_h), Image.LANCZOS)


def glow_halo(
    cx: int, cy: int, radius: int, color: tuple = (100, 150, 255), max_alpha: int = 20
) -> Image.Image:
    """Create a radial glow/halo effect."""
    img = Image.new("RGBA", (radius * 2, radius * 2), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    for r in range(radius, 0, -3):
        a = int(max_alpha * (r / radius))
        draw.ellipse([radius - r, radius - r, radius + r, radius + r], fill=color + (a,))
    return img
