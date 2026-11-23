"""Image pipeline primitives used by the pixelforge CLI.

The functions below operate on plain Python structures so the pipeline can be
unit-tested without any native image dependency.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Sequence

Pixel = tuple[int, int, int]


@dataclass(frozen=True)
class Frame:
    width: int
    height: int
    pixels: Sequence[Pixel]

    def at(self, x: int, y: int) -> Pixel:
        return self.pixels[y * self.width + x]


def quantise(pixels: Iterable[Pixel], levels: int = 4) -> list[Pixel]:
    """Reduce each channel to `levels` buckets."""
    if not 2 <= levels <= 256:
        raise ValueError("levels must be between 2 and 256")
    step = 256 // levels
    out: list[Pixel] = []
    for r, g, b in pixels:
        out.append(((r // step) * step, (g // step) * step, (b // step) * step))
    return out


def to_grayscale(pixels: Iterable[Pixel]) -> list[Pixel]:
    """BT.601 luma conversion."""
    out: list[Pixel] = []
    for r, g, b in pixels:
        y = int(0.299 * r + 0.587 * g + 0.114 * b)
        out.append((y, y, y))
    return out


def resize_nearest(frame: Frame, width: int, height: int) -> Frame:
    """Nearest-neighbour resize, integer maths only."""
    pixels: list[Pixel] = []
    for y in range(height):
        src_y = min(frame.height - 1, y * frame.height // height)
        for x in range(width):
            src_x = min(frame.width - 1, x * frame.width // width)
            pixels.append(frame.at(src_x, src_y))
    return Frame(width=width, height=height, pixels=pixels)


def sprite_sheet(frames: Sequence[Frame], cols: int = 8) -> Frame:
    """Compose frames into a grid, left to right, top to bottom."""
    if not frames:
        raise ValueError("no frames supplied")
    cell_w = max(f.width for f in frames)
    cell_h = max(f.height for f in frames)
    rows = (len(frames) + cols - 1) // cols
    canvas: list[Pixel] = [(0, 0, 0)] * (cell_w * cols * cell_h * rows)

    for index, frame in enumerate(frames):
        ox = (index % cols) * cell_w
        oy = (index // cols) * cell_h
        for y in range(frame.height):
            for x in range(frame.width):
                canvas[(oy + y) * cell_w * cols + (ox + x)] = frame.at(x, y)
    return Frame(width=cell_w * cols, height=cell_h * rows, pixels=canvas)
