"""Main engine: orchestrates template loading, frame rendering, and video composition."""

import json, os, shutil, tempfile, time
from .renderer import FrameContext
from .composer import Composer
from .scenes import HookScene, ProductScene, BenefitsScene, CTAScene, OutroScene


SCENE_MAP = {
    "hook": HookScene,
    "product": ProductScene,
    "benefits": BenefitsScene,
    "cta": CTAScene,
    "outro": OutroScene,
}

TEMPLATE_DIR = os.path.join(os.path.dirname(__file__), "templates")


class Engine:
    """FlashAd video generation engine.

    Usage:
        engine = Engine()
        engine.load_template("product_showcase")
        engine.set_product("product.jpg")
        engine.set_script({"name": "蓝莓辅心片", "benefits": [...], "price": "128"})
        engine.render("output.mp4")
    """

    def __init__(self, width: int = 1080, height: int = 1920, fps: int = 30):
        self.ctx = FrameContext(width=width, height=height, fps=fps)
        self.composer = Composer(fps=fps)
        self.template = None
        self.script = {}
        self.product_path = None
        self._tmpdir = None

    # ------------------------------------------------------------------
    # Configuration
    # ------------------------------------------------------------------

    def load_template(self, name: str) -> "Engine":
        """Load a template by name (without .json extension)."""
        path = os.path.join(TEMPLATE_DIR, f"{name}.json")
        if not os.path.isfile(path):
            available = [f.replace(".json","") for f in os.listdir(TEMPLATE_DIR) if f.endswith(".json")]
            raise FileNotFoundError(f"Template '{name}' not found. Available: {available}")
        with open(path, "r", encoding="utf-8") as f:
            self.template = json.load(f)
        print(f"Loaded template: {self.template.get('name', name)}")
        return self

    def set_product(self, image_path: str) -> "Engine":
        """Set the product image."""
        self.product_path = os.path.abspath(image_path)
        return self

    def set_script(self, data: dict) -> "Engine":
        """Set the script/content that fills the template.

        Typical keys: name, tagline, features, benefits, price, original_price,
                      badge, cta, brand, info, question, subtitle, hint
        """
        self.script = data
        return self

    def set_bgm(self, audio_path: str) -> "Engine":
        """Set background music (optional)."""
        self.bgm_path = os.path.abspath(audio_path)
        return self

    # ------------------------------------------------------------------
    # Render
    # ------------------------------------------------------------------

    def render(self, output_path: str, cleanup: bool = True) -> str:
        """Generate the video and save to output_path.

        Returns the absolute path to the generated video.
        """
        if not self.template:
            raise RuntimeError("No template loaded. Call load_template() first.")

        self._tmpdir = tempfile.mkdtemp(prefix="flashad_")
        output_path = os.path.abspath(output_path)
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)

        print(f"Rendering {len(self.template['scenes'])} scenes...")
        t_start = time.time()

        clip_paths = []
        for i, scene_cfg in enumerate(self.template["scenes"]):
            scene_type = scene_cfg["type"]
            scene_class = SCENE_MAP.get(scene_type)
            if not scene_class:
                print(f"  Skipping unknown scene type: {scene_type}")
                continue

            # Merge template defaults with user script
            data = {**scene_cfg.get("defaults", {}), **self.script}
            if scene_type == "product":
                data["product_image"] = self.product_path or data.get("product_image", "")

            scene = scene_class(self.ctx, data)
            prefix = f"scene_{i:02d}"
            print(f"  Scene {i+1}/{len(self.template['scenes'])}: {scene_type} "
                  f"({scene.total_frames} frames, {scene.duration_sec:.1f}s)")

            # Render frames
            paths = scene.render_all(prefix)

            # Encode to clip
            clip_path = os.path.join(self._tmpdir, f"{prefix}.mp4")
            pattern = os.path.join(scene.out_dir(prefix), f"{prefix}_%04d.png")
            ok = self.composer.encode_sequence(pattern, clip_path)
            if ok:
                clip_paths.append(clip_path)
            else:
                raise RuntimeError(f"Failed to encode scene {prefix}")

        # Concatenate all clips
        print("Concatenating...")
        final_tmp = os.path.join(self._tmpdir, "_concat.mp4")

        if not self.composer.concat(clip_paths, final_tmp):
            raise RuntimeError("Failed to concatenate clips")

        # Add audio if specified
        if hasattr(self, 'bgm_path') and os.path.isfile(self.bgm_path):
            print("Mixing audio...")
            with_audio = os.path.join(self._tmpdir, "_with_audio.mp4")
            if self.composer.add_audio(final_tmp, self.bgm_path, with_audio):
                shutil.move(with_audio, output_path)
            else:
                shutil.move(final_tmp, output_path)
        else:
            shutil.move(final_tmp, output_path)

        elapsed = time.time() - t_start
        size_mb = os.path.getsize(output_path) / (1024 * 1024)
        print(f"Done: {output_path} ({size_mb:.1f}MB, {elapsed:.1f}s)")

        if cleanup:
            shutil.rmtree(self._tmpdir, ignore_errors=True)

        return output_path
