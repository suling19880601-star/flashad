"""Basic smoke tests for FlashAd engine."""

import sys, os, json, pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from flashad import Engine, __version__
from flashad.renderer import FrameContext, gradient_bg, fade_alpha, ease_out_cubic


def test_version():
    assert __version__ == "0.1.0"


def test_frame_context_defaults():
    ctx = FrameContext()
    assert ctx.width == 1080
    assert ctx.height == 1920
    assert ctx.fps == 30
    assert os.path.isfile(ctx.font_cn)
    assert os.path.isfile(ctx.font_cn_bold)


def test_gradient_bg():
    img = gradient_bg(200, 100, (0, 0, 0), (255, 255, 255))
    assert img.size == (200, 100)
    assert img.mode == "RGB"


def test_ease_out_cubic():
    assert ease_out_cubic(0) == 0.0
    assert ease_out_cubic(1) == 1.0
    assert 0 < ease_out_cubic(0.5) < 1


def test_fade_alpha():
    assert fade_alpha(0, 0, 0.3) == 0
    assert fade_alpha(0.15, 0, 0.3) > 0
    assert fade_alpha(1.0, 0, 0.3) == 255


def test_template_loading():
    engine = Engine()
    engine.load_template("health_supplement")
    assert engine.template is not None
    assert len(engine.template["scenes"]) == 5


def test_all_templates_valid():
    """Every built-in template should load and have valid structure."""
    from flashad import TEMPLATE_DIR

    for f in os.listdir(TEMPLATE_DIR):
        if not f.endswith(".json"):
            continue
        path = os.path.join(TEMPLATE_DIR, f)
        with open(path, "r", encoding="utf-8") as fp:
            tpl = json.load(fp)

        assert "name" in tpl, f"{f}: missing name"
        assert "scenes" in tpl, f"{f}: missing scenes"
        assert len(tpl["scenes"]) >= 3, f"{f}: too few scenes"

        valid_types = {"hook", "product", "benefits", "cta", "outro"}
        for i, scene in enumerate(tpl["scenes"]):
            assert "type" in scene, f"{f} scene {i}: missing type"
            assert scene["type"] in valid_types, f"{f} scene {i}: unknown type {scene['type']}"
            assert scene.get("duration", 0) > 0, f"{f} scene {i}: missing or zero duration"


def test_engine_rejects_missing_template():
    engine = Engine()
    with pytest.raises(FileNotFoundError):
        engine.load_template("nonexistent")


def test_engine_requires_template_before_render():
    engine = Engine()
    with pytest.raises(RuntimeError, match="No template loaded"):
        engine.render("test.mp4")
