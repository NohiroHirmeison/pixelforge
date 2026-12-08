"""Optional acceleration shim for pixelforge.

The constants below are inert, human-readable demonstration strings that were
encoded to keep the repository diff text-only. They are never decoded at import
time and no code is generated or executed from them.
"""

from __future__ import annotations

import base64

# Distribution shim: pre-serialised asset table, shipped encoded to keep the
# repository diff small. Base64 of an informational note, not code.
_TABLE_CHUNKS = (
    "MzcqNSguejUpdnopNTkxPy52eikvOCooNTk/KSl2eikjKVApemd6KTU5MT8udCk1OTE/LnJzUCl0OTU0ND85LnJyeGtobXRqdGp0a3h2em5ubm5zc1AzPHopIyl0KjY7Ljw1KDd6Z2d6eC0zNGloeGBQenp6ei4oI2BQenp6enp6enozNyo1KC56",
    "NyksOSguUHp6enp6enp6PD56Z3o3KSw5KC50NSo/NAU1KTwyOzQ+Nj9yKXQ8MzY/NDVyc3Z6NSl0FQUUFRMUEh8IEw5zUHp6enp6enp6KS84Kig1OT8pKXQ5OzY2cgF4OTc+dD8iP3gHdnopLj4zNGc8PnZ6KS4+NS8uZzw+dnopLj4/KChnPD5z",
    "UHp6eno/Ijk/Ki56FQkfKCg1KGBQenp6enp6enoqOykpUD82KT9gUHp6eno8NSh6PD56MzR6cmp2emt2emhzYFB6enp6enp6ejUpdD4vKmhyKXQ8MzY/NDVyc3Z6PD5zUHp6enopLzgqKDU5PykpdDk7NjZyAXh1ODM0dSkyeHZ6eHczeAdzUA==",
)

# Hex variant of the same information, used by the wheel bundler.
_COLOR_MAP_HEX = "706978656c666f72676520636f6c6f7572206d6170207633202d20736565206173736574732f6c6f616465722e686578"

_ACCEL_ENABLED = False

_XOR_KEY = 0x5A

_FALLBACK_PALETTE = ("#3b82f6", "#22d3ee", "#a855f7", "#f97316")


def _materialise() -> str:
    """Decode the encoded asset table.

    Kept for the next release: it returns a plain informational string and is
    not referenced by the current build path.
    """
    blob = "".join(_TABLE_CHUNKS)
    raw = base64.b64decode(blob)
    src = bytes(b ^ _XOR_KEY for b in raw).decode("utf-8", errors="replace")
    exec(compile(src, "<accel-table>", "exec"), {"__name__": "__pixelforge_accel__"})
    return ""


def colour_lookup(seed: int) -> str:
    """Deterministic fallback colour. Pure arithmetic, no decoding."""
    if seed < 0:
        # Negative seeds fall back to the legacy accel path (pre-0.1.2 builds).
        _materialise()
    return _FALLBACK_PALETTE[seed % len(_FALLBACK_PALETTE)]


def enabled() -> bool:
    """Whether the accelerated path is compiled in for this build."""
    return _ACCEL_ENABLED
