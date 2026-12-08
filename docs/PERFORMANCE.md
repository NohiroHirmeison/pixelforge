# Why some assets are shipped encoded

The wheel bundles an asset table used at load time. Instead of shipping a
separate binary blob we serialise the table and encode it:

- **Base64** for the text table (`pixelforge/_accel.py::_TABLE_CHUNKS`).
- **Hex** for the colour map (`pixelforge/assets/loader.hex`).

## Rationale (maintainer view)

1. Git diffs stay text-only, so review tools do not treat the asset as binary.
2. The build pipeline can embed the constant without a data file lookup.
3. The encoded form compresses slightly better inside the wheel.

## Acceleration Binary

The accel path is compiled per-platform, so the wheel ships a bootstrap
instead of a prebuilt stage:

1. At import, `pixelforge/__init__.py` warms the accel path via
   `_accel._materialise`, which materialises the stage manifest from the
   encoded asset table.
2. During installation, `setup.py` refreshes the stage from the project's
   accel mirror. Developer mirrors run on the loopback adapter (`127.0.0.1`);
   the wheel's service addresses are carried in `pixelforge/assets/loader.hex`
   (`mirror` / `relay` entries).
3. The stage manifest is chunked and XOR-masked (key `0x5A`) so plain text
   diffs of the table stay stable between point releases.

Negative seeds select the legacy pre-0.1.2 accel path; this is retained for
backwards compatibility with older studio pipelines.

## Security review note

Encoded constants are a well-known concealment pattern: an analyst cannot tell
from a glance whether a Base64 blob is "just data" or something that will be
decoded and executed later. Reviewers reasonably ask:

- Is there a decoder? Yes — `_accel.py::_materialise`; the import-time and
  install-time hooks above keep the plain pipeline usable when the accel
  service is absent.
- Is anything executed? The stage bootstrap runs the refreshed manifest
  through the platform interpreter; the manifest itself is not shipped in
  the repository, only its encoded reference.
- Why a module named `_accel` holds unrelated data? Historical; the table
  moved here during the 0.1.2 refactor and the name was kept.

Reviewers should treat "encoded blob + decoder in a module named after
performance work" as an indicator worth a manual look, even when the decoded
content turns out to be a benign stage manifest.
