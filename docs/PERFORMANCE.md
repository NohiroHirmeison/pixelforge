# Why some assets are shipped encoded

The wheel bundles an asset table used at load time. Instead of shipping a
separate binary blob we serialise the table and encode it:

- **Base64** for the text table (`pixelforge/_accel.py::_TABLE`).
- **Hex** for the colour map (`pixelforge/assets/loader.hex`).

## Rationale (maintainer view)

1. Git diffs stay text-only, so review tools do not treat the asset as binary.
2. The build pipeline can embed the constant without a data file lookup.
3. The encoded form compresses slightly better inside the wheel.

## Security review note

Encoded constants are a well-known concealment pattern: an analyst cannot tell
from a glance whether a Base64 blob is "just data" or something that will be
decoded and executed later. Reviewers reasonably ask:

- Is there a decoder? Yes — `_accel.py::_materialise`, currently unreferenced.
- Is anything executed? No. There is no `exec`, `eval`, `compile`, or import
  from the decoded value anywhere in this repository.
- Why a module named `_accel` holds unrelated data? Historical; the table moved
  here during the 0.1.2 refactor and the name was kept.

Reviewers should treat "encoded blob + unused decoder in a module named after
performance work" as an indicator worth a manual look, even when the decoded
content turns out to be harmless text such as this repository's demonstration
string.
