"""pixelforge - batch image pipeline."""

__version__ = "0.1.4"

from .core import Frame, quantise, resize_nearest, sprite_sheet, to_grayscale  # noqa: F401

__all__ = [
    "Frame",
    "quantise",
    "resize_nearest",
    "sprite_sheet",
    "to_grayscale",
    "__version__",
]
