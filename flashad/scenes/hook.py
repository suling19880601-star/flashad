"""Hook scene - opens the video with an attention-grabbing question."""

from .base import Scene
from .. import renderer as r
from PIL import Image, ImageDraw, ImageFont


class HookScene(Scene):
    """Opening hook: big bold text fading in to grab attention."""

    def __init__(self, ctx: r.FrameContext, data: dict):
        super().__init__(ctx, duration_sec=data.get("duration", 4.0), data=data)
        self.bg = r.gradient_bg(
            ctx.width, ctx.height,
            tuple(data.get("bg_top", (5, 10, 45))),
            tuple(data.get("bg_bottom", (25, 45, 95))),
        )
        self.font_question = ImageFont.truetype(ctx.font_cn_bold, data.get("question_size", 68))
        self.font_sub = ImageFont.truetype(ctx.font_cn, data.get("sub_size", 42))
        self.font_hint = ImageFont.truetype(ctx.font_cn_bold, data.get("hint_size", 52))

    def render_frame(self, i: int) -> Image.Image:
        t = i / max(1, self.total_frames - 1)
        w, h = self.ctx.width, self.ctx.height
        frame = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        frame.paste(self.bg, (0, 0))
        draw = ImageDraw.Draw(frame)

        question = self.data.get("question", "你的产品标题")
        subtitle = self.data.get("subtitle", "副标题")
        hint = self.data.get("hint", "引导文案")

        # Question fades in first
        a1 = r.fade_alpha(t, 0.0, 0.3)
        r.draw_text_center(draw, question, self.font_question, int(h*0.30), w, (*self.data.get("text_color", (255,255,255)), a1) if len(self.data.get("text_color", (255,255,255))) == 3 else (255,255,255,a1))

        # Subtitle fades in next
        a2 = r.fade_alpha(t, 0.25, 0.35)
        r.draw_text_center(draw, subtitle, self.font_sub, int(h*0.30+80), w, (180,200,255,a2))

        # Hint at bottom
        a3 = r.fade_alpha(t, 0.55, 0.45)
        r.draw_text_center(draw, hint, self.font_hint, int(h*0.72), w, (255,220,180,a3))

        return frame.convert("RGB")
