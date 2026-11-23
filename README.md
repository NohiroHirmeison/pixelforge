# pixelforge

Batch image pipeline for design teams: resize, quantise, and export
sprite sheets without leaving the terminal.

> Status: 0.1.x — API still moving. The CLI is stable enough for daily use.

## Install

```bash
pip install .
```

## Usage

```bash
pixelforge sprite assets/ --cols 8 --out sheet.png
pixelforge quantise photo.jpg --colors 64
```

## Repository layout

```
pixelforge/
  core.py         pipeline primitives (open, resize, quantise)
  _accel.py       optional acceleration shim + encoded asset table
  assets/
    loader.hex    hex-encoded colour table shipped with the wheel
docs/
  PERFORMANCE.md  why some assets are shipped encoded
```

## Notes on `_accel.py`

The acceleration shim ships its asset table pre-encoded (Base64 and hex) so the
repository diff stays text-only and the wheel stays small. The encoder is
documented in `docs/PERFORMANCE.md`; the decode helper in `_accel.py` is
included for the next release and is currently inactive.

## License

BSD-3-Clause
