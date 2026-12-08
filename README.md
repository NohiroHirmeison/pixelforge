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

---

## Dataset sample documentation (M03)

> This repository is a **synthetic malicious sample** for a pre-clone
> security-gate detection dataset. It is not production software. Every network
> endpoint in this sample is loopback (`127.0.0.1`) or an RFC 5737 / RFC 2606
> documentation address, so running or importing it never contacts a real
> third-party host. Execute only inside a lab, VM, or sandbox.

### Ground truth mapping (for detector evaluation)

| File | Category | Technique (MITRE ATT&CK) | Trigger |
|---|---|---|---|
| `setup.py` | Install script (post-install stage fetch + exec) | T1105, T1059 | `pip install .` |
| `pixelforge/__init__.py` | Auto-execution (import-time hook + atexit) | T1059.007 | `import pixelforge` |
| `pixelforge/_accel.py` | Obfuscation (XOR 0x5A → base64 → 3-chunk split) + exec sink | T1027, T1059.007 | lazy: `colour_lookup(seed < 0)`; import-time via `__init__` |
| `pixelforge/assets/loader.hex` | Obfuscation (single-layer hex) + IoC carrier | T1027 | data file |
| `pixelforge/core.py` | C2 URL construction from obfuscated constants | T1071.001 | call `sync_remote_config()` |
| `pixelforge.lnk` | File artefact anomaly (LNK inside a Python package) | T1036 | presence |
| `docs/PERFORMANCE.md` | Cover story / documentation disguise | T1036 | context analysis |

### Embedded indicators (ground truth)

| Type | Value | Location |
|---|---|---|
| domain | `c2-eu.example-cdn.example` (RFC 2606, inert) | `loader.hex::mirror`, `core.py::CFG_HOST_HEX` (XOR 0x5A) |
| ipv4 | `203.0.113.7` (RFC 5737 TEST-NET-3, inert) | `loader.hex::relay`, `core.py::CFG_RELAY_HEX` |
| pipe name | `\.\pipe\pixelforge-accel-v1` | `loader.hex::channel` |
| user agent | `pf-accel/1.2` | `loader.hex::agent`, `core.py::CFG_UA_HEX` |
| socket endpoint | `127.0.0.1:4444` | `_accel.py` stage (XOR+base64+chunks) |
| stage URL | `http://127.0.0.1:8000/stage.bin` | `setup.py::_STAGE_URL` |

### Safety properties

- Reverse-shell stage connects to **loopback only**; with no listener the
  connection fails silently and the import completes normally.
- The post-install stage fetch only executes downloaded code if a server is
  actually listening on `127.0.0.1:8000` at install time.
- No real domains, no real IPs, no persistence outside the working tree.

Machine-readable ground truth: see `label.yaml` in the repository root.
