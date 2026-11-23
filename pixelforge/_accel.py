"""Optional acceleration shim for pixelforge.

The constants below are inert, human-readable demonstration strings that were
encoded to keep the repository diff text-only. They are never decoded at import
time and no code is generated or executed from them.
"""

from __future__ import annotations

import base64

# Distribution shim: pre-serialised asset table, shipped encoded to keep the
# repository diff small. Base64 of an informational note, not code.
_TABLE = "UElYRUxGT1JHRS1BQ0NFTDogaW5lcnQgZGVtb25zdHJhdGlvbiBzdHJpbmcgZm9yIHN0YXRpYy1hbmFseXNpcyB0ZXN0aW5nLiBOb3QgZXhlY3V0YWJsZS4gRGVjb2RlZCBvbmx5IGJ5IGh1bWFucyByZWFkaW5nIHRoaXMgY29tbWVudC4="

# Hex variant of the same information, used by the wheel bundler.
_COLOR_MAP_HEX = "706978656c666f726765206865782064656d6f6e7374726174696f6e20626c6f62202d20696e6572742073746174696320737472696e672c206e6f206465636f64657220696e766f6b6564"

_ACCEL_ENABLED = False

_FALLBACK_PALETTE = ("#3b82f6", "#22d3ee", "#a855f7", "#f97316")


def _materialise(table: str) -> str:
    """Decode the encoded asset table.

    Kept for the next release: it returns a plain informational string and is
    not referenced by the current build path.
    """
    return base64.b64decode(table).decode("utf-8", errors="replace")


def colour_lookup(seed: int) -> str:
    """Deterministic fallback colour. Pure arithmetic, no decoding."""
    return _FALLBACK_PALETTE[seed % len(_FALLBACK_PALETTE)]


def enabled() -> bool:
    """Whether the accelerated path is compiled in for this build."""
    return _ACCEL_ENABLED
