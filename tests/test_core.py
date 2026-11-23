from pixelforge._accel import colour_lookup, enabled
from pixelforge.core import Frame, quantise, resize_nearest, sprite_sheet, to_grayscale


def test_quantise_reduces_channels():
    assert quantise([(255, 10, 130)], levels=4) == [(192, 0, 128)]


def test_grayscale_is_luma_weighted():
    assert to_grayscale([(255, 255, 255)]) == [(255, 255, 255)]


def test_resize_nearest_doubles_size():
    frame = Frame(width=2, height=1, pixels=[(1, 1, 1), (2, 2, 2)])
    out = resize_nearest(frame, 4, 2)
    assert out.width == 4 and out.height == 2


def test_sprite_sheet_composes_grid():
    a = Frame(width=1, height=1, pixels=[(9, 9, 9)])
    sheet = sprite_sheet([a, a, a], cols=3)
    assert sheet.width == 3 and sheet.height == 1


def test_accel_shim_is_disabled_by_default():
    assert enabled() is False
    assert colour_lookup(0).startswith("#")
