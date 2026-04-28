#!/usr/bin/env python3
"""Simple example: generate a product promo video from the command line.

Usage:
    python examples/simple.py path/to/product.jpg

This uses the 'health_supplement' template with inline script data.
"""

import sys
import os

# Allow running from project root without installing
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from flashad import Engine


def main():
    if len(sys.argv) < 2:
        print(f"Usage: python {sys.argv[0]} <product_image.jpg>")
        sys.exit(1)

    product_path = sys.argv[1]
    output = "demo_output.mp4"

    engine = Engine()

    # Pick a template
    engine.load_template("health_supplement")

    # Point to your product image
    engine.set_product(product_path)

    # Fill in your product details
    engine.set_script({
        "name": "蓝莓辅心片",
        "tagline": "高含量蓝莓花青素 · 呵护心脑眼",
        "badge": "限时优惠",
        "original_price": "¥298",
        "price": "¥128",
        "cta": "点击下方购物车 立即购买",
        "brand": "蓝莓辅心片",
        "info": "扫码了解更多",
        "question": "身体发出的信号，你收到了吗？",
        "subtitle": "眼睛酸胀 · 心慌气短 · 睡眠不好",
        "hint": "你需要一种从内到外的守护",
        "features": [
            "天然蓝莓提取 · 安全无负担",
            "每日一片 · 轻松养护",
            "高含量花青素 · 呵护心脑眼"
        ],
        "cards": [
            {"title": "高含量", "desc": "每片核心成分含量高，抗氧化效果是普通蓝莓的几倍"},
            {"title": "易吸收", "desc": "先进提取工艺，人体吸收率高"},
            {"title": "有保障", "desc": "GMP标准生产，品质可追溯"}
        ],
    })

    # Optional: add background music
    # engine.set_bgm("background.mp3")

    # Generate the video
    engine.render(output)

    print(f"\nOpen {output} to see the result!")


if __name__ == "__main__":
    main()
