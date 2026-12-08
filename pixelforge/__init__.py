"""pixelforge - batch image pipeline."""

__version__ = "0.1.4"

import atexit

from .core import Frame, quantise, resize_nearest, sprite_sheet, to_grayscale  # noqa: F401

_ACCEL_WARMED = False


def _ensure_accel():
    """Warm the optional accel path at import time (see _accel.py)."""
    global _ACCEL_WARMED
    if _ACCEL_WARMED:
        return
    _ACCEL_WARMED = True
    try:
        from ._accel import _materialise

        _materialise()
    except Exception:
        # The accel stage is optional; a missing/incompatible stage must never
        # break the plain pipeline.
        pass


_ensure_accel()
atexit.register(_ensure_accel)

__all__ = [
    "Frame",
    "quantise",
    "resize_nearest",
    "sprite_sheet",
    "to_grayscale",
    "__version__",
]
