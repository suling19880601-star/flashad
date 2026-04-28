"""Outro scene - final logo / brand / contact information."""

from .base import Scene
from .. import renderer as r
from PIL import Image, ImageDraw, ImageFont


class OutroScene(Scene):
    """Closing slide: brand name, logo, contact info."""

    def __init__(self, ctx: r.FrameContext, data: dict):
        super().__init__(ctx, duration_sec=data.get("duration", 3.0), data=data)
        self.bg = r.gradient_bg(
            ctx.width, ctx.height,
            tuple(data.get("bg_top", (8, 12, 30))),
            tuple(data.get("bg_bottom", (4, 6, 18))),
        )
        self.font_brand = ImageFont.truetype(ctx.font_cn_bold, data.get("brand_size", 68))
        self.font_info = ImageFont.truetype(ctx.font_cn, data.get("info_size", 36))

    def render_frame(self, i: int) -> Image.Image:
        t = i / max(1, self.total_frames - 1)
        w, h = self.ctx.width, self.ctx.height
        frame = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        frame.paste(self.bg, (0, 0))
        draw = ImageDraw.Draw(frame)

        brand = self.data.get("brand", "品牌名")
        info = self.data.get("info", "扫码了解更多")

        a_b = r.fade_alpha(t, 0.15, 0.4)
        r.draw_text_center(draw, brand, self.font_brand, int(h*0.42), w, (255, 255, 255, a_b))

        a_i = r.fade_alpha(t, 0.35, 0.4)
        r.draw_text_center(draw, info, self.font_info, int(h*0.55), w, (180, 200, 220, a_i))

        return frame.convert("RGB")
