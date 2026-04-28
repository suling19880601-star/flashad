# FlashAd

AI-powered e-commerce short video generator. **Input a product image + text → Output a polished 30s promo MP4**, optimized for TikTok / Douyin / Instagram Reels.

<p align="center">
  <img src="https://img.shields.io/badge/python-3.10+-blue" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="License">
  <img src="https://img.shields.io/badge/ffmpeg-required-red" alt="FFmpeg">
</p>

## Why FlashAd?

Making short promo videos for e-commerce is repetitive and time-consuming. You either pay a video editor or spend hours in CapCut. FlashAd automates the entire process:

- Drop in a product photo
- Write a few lines of text
- Get a polished MP4 ready to post

**No timeline, no keyframes, no learning curve.**

## Quick Start

### Prerequisites

- Python 3.10+
- [FFmpeg](https://ffmpeg.org/download.html) (must be in PATH)

### Install

```bash
git clone https://github.com/flashad-dev/flashad.git
cd flashad
pip install -e .
```

### Your First Video

```bash
# Using CLI
flashad create -p product.jpg -t health_supplement --name "My Product" --price "¥99"

# Using Python
python examples/simple.py product.jpg
```

30 seconds later, you have `output.mp4`.

## Built-in Templates

| Template | Vibe | Best for |
|----------|------|----------|
| `product_showcase` | Clean & professional | General products, electronics |
| `health_supplement` | Clinical & trustworthy | Vitamins, supplements, health |
| `beauty_skincare` | Elegant & soft | Cosmetics, skincare, beauty |
| `daily_necessities` | Warm & practical | Home goods, kitchen, daily items |
| `flash_sale` | Urgent & bold | Time-limited offers, clearance |

List all templates: `flashad list`

## Customizing

### Inline script (quick)

```bash
flashad create -p product.jpg -t product_showcase \
  --name "超级面膜" \
  --price "¥59" \
  --tagline "一片回春 · 28天焕肤"
```

### JSON script (full control)

```json
{
  "name": "超级面膜",
  "tagline": "一片回春 · 28天焕肤",
  "features": ["补水锁水", "收缩毛孔", "提亮肤色"],
  "cards": [
    {"title": "贵妇成分", "desc": "高浓度玻尿酸..."},
    {"title": "轻盈质地", "desc": "一抹化水..."},
    {"title": "肉眼可见", "desc": "坚持28天..."}
  ],
  "price": "¥59",
  "original_price": "¥199",
  "badge": "新品首发",
  "cta": "点击购物车 立即变美",
  "question": "你敢素颜出门吗？",
  "subtitle": "28天，让皮肤自己说话",
  "hint": "美容编辑私藏的宝藏好物"
}
```

```bash
flashad create -p product.jpg -t beauty_skincare -s script.json
```

### Add background music

```bash
flashad create -p product.jpg -t flash_sale --bgm music.mp3
```

## API Usage

```python
from flashad import Engine

engine = Engine()
engine.load_template("health_supplement")
engine.set_product("product.jpg")
engine.set_script({
    "name": "蓝莓辅心片",
    "price": "¥128",
    "original_price": "¥298",
    # ... more fields
})
engine.render("output.mp4")
```

## Template Structure

Each template is a JSON file defining scenes:

```
product_showcase.json
{
  "scenes": [
    {"type": "hook",     "duration": 4.0, "defaults": {...}},
    {"type": "product",  "duration": 7.0, "defaults": {...}},
    {"type": "benefits", "duration": 7.0, "defaults": {...}},
    {"type": "cta",      "duration": 6.0, "defaults": {...}},
    {"type": "outro",    "duration": 3.0, "defaults": {...}}
  ]
}
```

Create your own template by copying an existing one and customizing the scenes.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Templates, new scene types, and bug fixes are all welcome.

## License

MIT - See [LICENSE](LICENSE)

## Roadmap

- [ ] AI script generation (Claude/GPT integration)
- [ ] Voice-over / TTS narration
- [ ] More scene types (comparison, unboxing, testimonial)
- [ ] Web UI for non-developers
- [ ] Direct publishing to Douyin / TikTok
