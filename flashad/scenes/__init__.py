"""Scene classes. Each scene knows how to render itself frame by frame."""

from .base import Scene
from .hook import HookScene
from .product import ProductScene
from .benefits import BenefitsScene
from .cta import CTAScene
from .outro import OutroScene

__all__ = ["Scene", "HookScene", "ProductScene", "BenefitsScene", "CTAScene", "OutroScene"]
