"""Command-line interface for FlashAd."""

import click
import json
import os
from .engine import Engine
from . import TEMPLATE_DIR


@click.group()
@click.version_option()
def main():
    """FlashAd - AI-powered e-commerce short video generator.

    Input a product image and a script, output a polished MP4 promo video
    optimized for TikTok / Douyin / Instagram Reels.
    """
    pass


@main.command()
def list():
    """List available templates."""
    click.echo("Available templates:")
    for f in sorted(os.listdir(TEMPLATE_DIR)):
        if f.endswith(".json"):
            path = os.path.join(TEMPLATE_DIR, f)
            with open(path, "r", encoding="utf-8") as fp:
                tpl = json.load(fp)
            name = f.replace(".json", "")
            desc = tpl.get("description", "(no description)")
            click.echo(f"  {name:30s} {desc}")


@main.command()
@click.option("-t", "--template", default="product_showcase", help="Template name")
@click.option("-p", "--product", required=True, help="Path to product image")
@click.option("-s", "--script", default=None, help="Path to script JSON file")
@click.option("-o", "--output", default="output.mp4", help="Output video path")
@click.option("--bgm", default=None, help="Path to background music file")
@click.option("--name", default=None, help="Product name (inline script)")
@click.option("--price", default=None, help="Product price (inline script)")
@click.option("--tagline", default=None, help="Product tagline (inline script)")
@click.option("--no-cleanup", is_flag=True, help="Keep temporary files")
def create(template, product, script, output, bgm, name, price, tagline, no_cleanup):
    """Generate a promo video.

    \b
    Examples:
      flashad create -p product.jpg -t health_supplement
      flashad create -p product.jpg -t product_showcase --name "My Product" --price "¥99"
      flashad create -p product.jpg -t flash_sale -s script.json --bgm music.mp3
    """
    engine = Engine()

    # Load template
    click.echo(f"Loading template: {template}")
    engine.load_template(template)

    # Set product image
    if not os.path.isfile(product):
        raise click.BadParameter(f"Product image not found: {product}")
    engine.set_product(product)

    # Load script (from file or inline flags)
    script_data = {}
    if script:
        if not os.path.isfile(script):
            raise click.BadParameter(f"Script file not found: {script}")
        with open(script, "r", encoding="utf-8") as f:
            script_data = json.load(f)

    # Inline overrides
    if name:
        script_data["name"] = name
    if price:
        script_data["price"] = price
    if tagline:
        script_data["tagline"] = tagline

    engine.set_script(script_data)

    # Optional BGM
    if bgm:
        if not os.path.isfile(bgm):
            raise click.BadParameter(f"BGM file not found: {bgm}")
        engine.set_bgm(bgm)

    # Render
    output_path = engine.render(output, cleanup=not no_cleanup)
    click.echo(f"\nVideo ready: {output_path}")


if __name__ == "__main__":
    main()
