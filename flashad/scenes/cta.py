"""CTA scene - call to action with price reveal and buy button."""

from .base import Scene
from .. import renderer as r
from PIL import Image, ImageDraw, ImageFont
import math


class CTAScene(Scene):
    """Closing call-to-action: price reveal, discount badge, buy button."""

    def __init__(self, ctx: r.FrameContext, data: dict):
        super().__init__(ctx, duration_sec=data.get("duration", 6.0), data=data)
        self.bg = r.gradient_bg(
            ctx.width, ctx.height,
            tuple(data.get("bg_top", (10, 15, 40))),
            tuple(data.get("bg_bottom", (5, 8, 25))),
        )
        self.font_cta = ImageFont.truetype(ctx.font_cn_bold, data.get("cta_size", 58))
        self.font_price = ImageFont.truetype(ctx.font_cn_bold, data.get("price_size", 72))
        self.font_small = ImageFont.truetype(ctx.font_cn, data.get("small_size", 32))
        self.font_badge = ImageFont.truetype(ctx.font_cn_bold, 34)

    def render_frame(self, i: int) -> Image.Image:
        t = i / max(1, self.total_frames - 1)
        w, h = self.ctx.width, self.ctx.height
        frame = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        frame.paste(self.bg, (0, 0))
        draw = ImageDraw.Draw(frame)

        name = self.data.get("name", "产品名")
        badge_text = self.data.get("badge", "限时优惠")
        orig_price = self.data.get("original_price", "")
        now_price = self.data.get("price", "")
        cta_text = self.data.get("cta", "点击下方购物车 立即购买")

        # Badge
        a_badge = r.fade_alpha(t, 0.1, 0.3)
        if a_badge > 0:
            bbox = draw.textbbox((0,0), badge_text, font=self.font_badge)
            bw = bbox[2]-bbox[0] + 60
            bh = 70
            bx = (w - bw)//2
            by = int(h*0.20)
            draw.rounded_rectangle([bx, by, bx+bw, by+bh], radius=35, fill=(255,80,60,a_badge))
            r.draw_text_center(draw, badge_text, self.font_badge, by+14, w, (255,255,255,a_badge))

        # Product name
        a_name = r.fade_alpha(t, 0.15, 0.3)
        r.draw_text_center(draw, name, self.font_cta, int(h*0.35), w, (255,255,255,a_name))

        # Price
        a_p = r.fade_alpha(t, 0.2, 0.3)
        if a_p > 0 and orig_price:
            r.draw_text_center(draw, f"原价: {orig_price}", self.font_small, int(h*0.48), w, (150,150,150,a_p))
            # Strike-through line
            obox = draw.textbbox((0,0), f"原价: {orig_price}", font=self.font_small)
            ow = obox[2]-obox[0]
            ox = (w-ow)//2
            oy = int(h*0.48 + 22)
            draw.line([ox, oy, ox+ow, oy], fill=(255,80,60,a_p), width=2)

        if a_p > 0 and now_price:
            r.draw_text_center(draw, f"现价: {now_price}", self.font_price, int(h*0.54), w, (255,200,60,a_p))

        # CTA button
        a_btn = r.fade_alpha(t, 0.4, 0.3)
        if a_btn > 0:
            pulse = r.pulse(t)
            btn_w = int(480 * pulse)
            btn_h = int(90 * pulse)
            bx2 = (w - btn_w)//2
            by2 = int(h*0.72)
            draw.rounded_rectangle([bx2, by2, bx2+btn_w, by2+btn_h], radius=45, fill=(255,80,60,a_btn))
            r.draw_text_center(draw, cta_text, self.font_small, by2+26, w, (255,255,255,a_btn))

        # Arrow pulse
        a_arrow = r.fade_alpha(t, 0.6, 0.3)
        if a_arrow > 0:
            arrow_y = int(h*0.88 + math.sin((t-0.6)*8)*8)
            alpha_ar = min(255, int(200 + 55*math.sin((t-0.6)*6)))
            r.draw_text_center(draw, "V", ImageFont.truetype(self.ctx.font_cn, 48), arrow_y, w, (255,255,255,min(255,alpha_ar)))

        return frame.convert("RGB")
