"""Benefits scene - card-by-card reveal of product benefits."""

from .base import Scene
from .. import renderer as r
from PIL import Image, ImageDraw, ImageFont


class BenefitsScene(Scene):
    """Numbered benefit cards appear one by one with descriptions."""

    def __init__(self, ctx: r.FrameContext, data: dict):
        super().__init__(ctx, duration_sec=data.get("duration", 7.0), data=data)
        self.bg = r.gradient_bg(
            ctx.width, ctx.height,
            tuple(data.get("bg_top", (50, 20, 70))),
            tuple(data.get("bg_bottom", (20, 40, 80))),
        )
        self.font_title = ImageFont.truetype(ctx.font_cn_bold, data.get("title_size", 52))
        self.font_card_title = ImageFont.truetype(ctx.font_cn_bold, data.get("card_title_size", 42))
        self.font_card_body = ImageFont.truetype(ctx.font_cn, data.get("card_body_size", 34))

    def render_frame(self, i: int) -> Image.Image:
        t = i / max(1, self.total_frames - 1)
        w, h = self.ctx.width, self.ctx.height
        frame = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        frame.paste(self.bg, (0, 0))
        draw = ImageDraw.Draw(frame)

        title = self.data.get("title", "为什么选择我们？")
        cards = self.data.get("cards", [])

        # Section title
        a_t = r.fade_alpha(t, 0.0, 0.2)
        r.draw_text_center(draw, title, self.font_title, int(h*0.08), w, (255,255,255,a_t))

        for j, card in enumerate(cards):
            appear = 0.1 + j * 0.28
            alpha = r.fade_alpha(t, appear, 0.2)
            card_y = int(h * 0.22 + j * 200)
            card_h = 160

            # Card background
            bx, bw = 60, w - 120
            draw.rounded_rectangle(
                [bx, card_y, bx + bw, card_y + card_h],
                radius=18,
                fill=(255, 255, 255, min(28, alpha // 3)),
                outline=(255, 255, 255, min(60, alpha // 2)),
                width=1,
            )

            # Number circle
            cx, cy = bx + 50, card_y + 38
            draw.ellipse([cx-22, cy-22, cx+22, cy+22], fill=(100, 160, 255, alpha))
            num_font = ImageFont.truetype(self.ctx.font_cn_bold, 24)
            n_bbox = draw.textbbox((0,0), str(j+1), font=num_font)
            nx = cx - (n_bbox[2]-n_bbox[0])//2
            ny = cy - (n_bbox[3]-n_bbox[1])//2 - 2
            draw.text((nx, ny), str(j+1), font=num_font, fill=(255,255,255,alpha))

            # Title
            draw.text((cx + 45, card_y + 18), card.get("title", ""), font=self.font_card_title, fill=(255,255,255,alpha))
            # Body
            draw.text((cx + 45, card_y + 68), card.get("desc", ""), font=self.font_card_body, fill=(200,210,230,alpha))

        return frame.convert("RGB")
