"""Base scene class."""

from abc import ABC, abstractmethod
from PIL import Image
import os, math
from ..renderer import FrameContext


class Scene(ABC):
    """A scene is a sequence of frames with a defined duration."""

    def __init__(self, ctx: FrameContext, duration_sec: float, data: dict):
        self.ctx = ctx
        self.duration_sec = duration_sec
        self.total_frames = max(1, int(duration_sec * ctx.fps))
        self.data = data  # template-provided scene data

    @abstractmethod
    def render_frame(self, frame_idx: int) -> Image.Image:
        """Render a single frame. Returns a PIL Image (RGB)."""
        ...

    @property
    def fps(self) -> int:
        return self.ctx.fps

    def out_dir(self, prefix: str) -> str:
        """Standard output dir for frame sequences."""
        d = os.path.join("temp", "frames", prefix)
        os.makedirs(d, exist_ok=True)
        return d

    def render_all(self, prefix: str = "scene") -> list:
        """Render all frames, save to disk, return path list."""
        out = self.out_dir(prefix)
        paths = []
        for i in range(self.total_frames):
            frame = self.render_frame(i)
            path = os.path.join(out, f"{prefix}_{i:04d}.png")
            frame.convert("RGB").save(path, quality=85)
            paths.append(path)
        return paths
