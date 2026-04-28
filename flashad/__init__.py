"""FlashAd - AI-powered e-commerce short video generator.

Input a product image and a script, output a polished MP4 promo video
optimized for TikTok / Douyin / Instagram Reels.

Usage:
    from flashad import Engine

    engine = Engine()
    engine.load_template("product_showcase")
    engine.set_product("product.jpg")
    engine.set_script({"title": "...", "benefits": [...], "price": "...", "cta": "..."})
    engine.render("output.mp4")
"""

__version__ = "0.1.0"
from .engine import Engine, TEMPLATE_DIR

__all__ = ["Engine", "TEMPLATE_DIR"]
