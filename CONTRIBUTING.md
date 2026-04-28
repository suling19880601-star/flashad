# Contributing to FlashAd

Thanks for your interest! Here's how to contribute.

## Ways to Contribute

- **Add a template** — The easiest way. Copy an existing JSON template, tweak colors/timing/text, and submit a PR.
- **Add a scene type** — Want a new animation style? Create a new class in `flashad/scenes/`.
- **Fix bugs** — Check the issues tab.
- **Improve docs** — Better README, more examples, translations.

## Project Structure

```
flashad/
├── flashad/
│   ├── engine.py          # Main orchestrator
│   ├── renderer.py        # Frame drawing primitives (Pillow)
│   ├── composer.py        # FFmpeg wrapper
│   ├── cli.py             # Click-based CLI
│   ├── scenes/            # Scene classes
│   │   ├── base.py        #   Abstract base
│   │   ├── hook.py        #   Opening hook
│   │   ├── product.py     #   Product showcase
│   │   ├── benefits.py    #   Benefit cards
│   │   ├── cta.py         #   Call to action
│   │   └── outro.py       #   Closing
│   └── templates/         # JSON template files
│       ├── product_showcase.json
│       ├── health_supplement.json
│       ├── beauty_skincare.json
│       ├── daily_necessities.json
│       └── flash_sale.json
├── examples/
│   └── simple.py
├── tests/
├── README.md
├── CONTRIBUTING.md
├── LICENSE
└── pyproject.toml
```

## Adding a New Scene Type

1. Create `flashad/scenes/myscene.py` that extends `Scene`:

```python
from .base import Scene
from .. import renderer as r
from PIL import Image, ImageDraw, ImageFont

class MyScene(Scene):
    def __init__(self, ctx, data):
        super().__init__(ctx, data.get("duration", 4.0), data)
        # Setup fonts, backgrounds, etc.

    def render_frame(self, i: int) -> Image.Image:
        t = i / max(1, self.total_frames - 1)
        # Draw your frame
        ...
```

2. Register it in `flashad/scenes/__init__.py`
3. Register it in `flashad/engine.py`'s `SCENE_MAP`
4. Use it in your template JSON: `"type": "myscene"`

## Adding a New Template

1. Copy an existing template from `flashad/templates/`
2. Edit the scenes, colors, durations, and default text
3. Test it: `flashad create -p test.jpg -t my_template`
4. Submit a PR with both the JSON file and a sample output screenshot

## Dev Setup

```bash
git clone https://github.com/flashad-dev/flashad.git
cd flashad
pip install -e ".[dev]"
```

Run tests:
```bash
pytest tests/
```

## PR Guidelines

- Keep templates under 30 seconds total (short-form video)
- Use the existing color palette or add a documented new one
- All new scene types must work without external API calls (offline-first)
- Test on both Windows and macOS if possible
