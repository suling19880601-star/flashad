"""Product showcase scene - zoom in on product image with highlights."""

from .base import Scene
from .. import renderer as r
from PIL import Image, ImageDraw, ImageFont
import math


class ProductScene(Scene):
    """Product image zooms in with name, tagline, and feature bullets."""

    def __init__(self, ctx: r.FrameContext, data: dict):
        super().__init__(ctx, duration_sec=data.get("duration", 7.0), data=data)
        self.bg = r.gradient_bg(
            ctx.width, ctx.height,
            tuple(data.get("bg_top", (15, 20, 55))),
            tuple(data.get("bg_bottom", (10, 15, 40))),
        )
        self.font_name = ImageFont.truetype(ctx.font_cn_bold, data.get("name_size", 64))
        self.font_tag = ImageFont.truetype(ctx.font_cn, data.get("tag_size", 36))
        self.font_feat = ImageFont.truetype(ctx.font_cn, data.get("feat_size", 30))

        self.product_path = data.get("product_image", "")
        if self.product_path and self.product_path != "__EMBED__":
            self.product_img = r.load_product(self.product_path, int(ctx.width * 0.75))
        else:
            self.product_img = None

    def render_frame(self, i: int) -> Image.Image:
        t = i / max(1, self.total_frames - 1)
        w, h = self.ctx.width, self.ctx.height
        frame = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        frame.paste(self.bg, (0, 0))
        draw = ImageDraw.Draw(frame)

        name = self.data.get("name", "产品名称")
        tagline = self.data.get("tagline", "产品标语")
        features = self.data.get("features", [])

        # Product image
        if self.product_img:
            zoom = r.zoom_scale(t, 0.0, 0.55, 0.6)
            pw = int(self.product_img.width * zoom)
            ph = int(self.product_img.height * zoom)
            scaled = self.product_img.resize((pw, ph), Image.LANCZOS)
            px = (w - pw) // 2
            py = int(h * 0.35 - ph // 2 + math.sin(t * 2) * 5)
            frame.paste(scaled, (px, py), scaled)

            # Glow behind product
            glow_center_y = int(h * 0.35)
            glow = r.glow_halo(w//2, glow_center_y, 250)
            frame.paste(glow, (w//2 - 250, glow_center_y - 250), glow)

        # Name
        a_n = r.fade_alpha(t, 0.25, 0.4)
        r.draw_text_center(draw, name, self.font_name, int(h*0.35 + 180), w, (255,255,255,a_n))

        # Tagline
        a_t = r.fade_alpha(t, 0.45, 0.4)
        r.draw_text_center(draw, tagline, self.font_tag, int(h*0.35 + 260), w, (180,210,255,a_t))

        # Features
        for j, feat in enumerate(features):
            a_f = r.fade_alpha(t, 0.55 + j * 0.12, 0.2)
            y_f = int(h * 0.78 + j * 55)
            r.draw_text_center(draw, feat, self.font_feat, y_f, w, (220,220,255,a_f))

        return frame.convert("RGB")
