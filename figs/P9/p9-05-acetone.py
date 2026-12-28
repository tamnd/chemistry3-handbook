"""P9, Chapter 5: one measured curve of acetone and the three scales on which it can stand. The points are read from data/P9/acetone-helium."""

from _p9_05 import (
    ACETONE,
    BACK,
    FULL,
    GREY,
    INK,
    LIGHT,
    SCALES,
    SHAPE,
    WHO,
    WRONG,
    Plot,
    W,
    bold,
    figure,
    grid,
    page,
    rows,
    tint,
    words,
)

NM = [r[0] for r in ACETONE]
FOUND = {nm: (v, d) for nm, v, d in ACETONE}


def simple(v):
    """A number at a tick with no zeros that say nothing."""
    return f"{v:g}"


@figure("p9-05-acetone-against-colour", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Eleven dots on an axis with equal steps for equal factors. The yield compared with 248 nm falls from 2.89 at 302 nm to 0.133 at 327.5 nm.")
def colour(c):
    page(c, 2.6)
    assert round(FOUND[302][0] / FOUND[320][0], 1) == 9.7 and round(FOUND[302][0] / FOUND[327.5][0]) == 22
    f = Plot(c, (1.3, 1.2, W - 0.3, 5.75), (300, 330), (0.1, 4), log=(False, True))
    f.axes([300, 305, 310, 315, 320, 325, 330], [0.1, 0.2, 0.5, 1, 2, 4], "wavelength in nm", "yield compared with the one at 248 nm", fy=simple)
    c.path([f.at(300, 1), f.at(330, 1)], color=LIGHT, width=1.0, dash="dashed", layer=BACK)
    f.text(329.7, 1, "as much as at 248 nm", "left", dy=0.22, color=LIGHT)
    for nm, (v, d) in FOUND.items():
        assert d / v < 0.05                                # so its bar would be hidden by the dot
        f.mark(nm, v)
    f.text(302, 2.89, "302 nm: 2.89", "right", dx=0.2, dy=0.18)
    f.text(320, FOUND[320][0], "320 nm: 0.299", "right", dx=0.2, dy=0.2)
    f.text(300.6, 0.14, "measured in 2006, lines drawn by us", "right", color=GREY)


@figure("p9-05-a-row-in-error", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="On the left a table with six rows: helium atoms and values. The value 7571 stands between 0.6643 and 0.8366. On the right five dots near a straight line, and at the place of "
            "the sixth an arrow that points up out of the plot.")
def row(c):
    page(c, 2.35)
    want = {(3.80, 0.6625), (7.27, 0.6643), (10.0, 7571), (16.2, 0.8366), (25.3, 0.930), (33.5, 1.047)}
    data = [(float(r["helium_per_cm3"]) / 1e16, float(r["value"])) for r in rows("acetone-helium", "points.csv") if r["wavelength_nm"] == "310.5"]
    for a, b in want:
        assert any(abs(a - x) < 0.006 * x and abs(b - y) < 0.002 * y for x, y in data), (a, b)
    want = sorted(want)
    xs, ys = grid(c, 0.15, 5.7, [2.75, 2.35], [0.72] + [0.62] * 6, GREY)
    words(c, xs[0] + 1.35, ys[0], bold("helium"))
    words(c, xs[1] + 1.15, ys[0], bold("value"))
    shown = ["0.6625", "0.6643", "7571", "0.8366", "0.930", "1.047"]
    for k, ((a, _), b) in enumerate(zip(want, shown, strict=True), 1):
        words(c, xs[0] + 1.35, ys[k], f"{a:.2f}" if a < 10 else f"{a:.1f}")
        words(c, xs[1] + 1.15, ys[k], b)
    words(c, 2.7, 0.75, "helium: 10 to the 16th", color=GREY)
    words(c, 2.7, 0.32, "atoms in a cubic centimetre", color=GREY)
    f = Plot(c, (6.75, 1.2, W - 0.3, 5.1), (0, 40), (0, 1.2))
    f.axes([0, 10, 20, 30, 40], [0, 0.4, 0.8, 1.2], "helium", "value")
    for a, b in want:
        if b < 2:
            f.mark(a, b)
    assert round((f.at(10, 7571)[1] - f.at(10, 0)[1]) / 100, -1) == 250          # centimetres on the page, turned into metres
    c.path([f.at(10, 0.35), f.at(10, 1.36)], color=WRONG, width=2.0, arrow="->")
    f.text(10, 0.3, "one row points up", "right", dx=-0.75, dy=-0.1, color=WRONG)
    f.text(10, 0.3, "to its dot, 250 m away", "right", dx=-0.75, dy=-0.52, color=WRONG)


@figure("p9-05-same-shape-other-height", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The same curve of eleven points three times, one above the other, on an axis with equal steps for equal factors. On the scale 0.37 the first point lies a little above the line at 1, on the scale "
            "0.45 two points lie above it, and on the scale 0.535 two points lie above it and a third one close below.")
def shape(c):
    page(c, 2.7)
    above = {s: sum(s * v > 1 for v, _ in FOUND.values()) for s in SCALES}
    assert above == {0.37: 1, 0.45: 2, 0.535: 2} and round(0.535 * FOUND[308][0], 2) == 0.95
    f = Plot(c, (1.3, 1.2, W - 0.3, 6.0), (300, 330), (0.04, 2), log=(False, True))
    c.polygon([f.at(300, 1), f.at(330, 1), f.at(330, 2), f.at(300, 2)], fill=tint(WRONG, 0.93), color=None, layer=BACK)
    f.axes([300, 305, 310, 315, 320, 325, 330], [0.05, 0.1, 0.2, 0.5, 1, 2], "wavelength in nm", "whole acetyl radicals for each photon", fy=simple)
    c.path([f.at(300, 1), f.at(330, 1)], color=WRONG, width=1.4, dash="dashed")
    f.text(329.7, 1, "more than the first step can give", "left", dy=0.45, color=WRONG)
    for k, (s, (color, dash)) in enumerate(SCALES.items()):
        f.curve(NM, [s * v for v, _ in FOUND.values()], color, 1.3, dash)
        for nm, (v, _) in FOUND.items():
            f.mark(nm, s * v, color, r=0.075, shape=SHAPE[s])
        y = 0.115 / 1.35 ** k
        c.path([f.at(301, y), f.at(303, y)], color=color, width=1.3, dash=dash)
        f.mark(302, y, color, r=0.075, shape=SHAPE[s])
        f.text(303.4, y, f"scale {s:g}, {WHO[s]}", "right", color=color)


@figure("p9-05-above-one", size=(FULL * 0.9, 2.55), aspect="auto", kind="graph",
        alt="Three marks with bars for 302 nm: 1.07 on the scale 0.37, 1.30 on the scale 0.45, 1.55 on the scale 0.535. All stand above a dashed line at 1. On the axis below an arrow marks the largest "
            "scale that is allowed, 0.346.")
def above(c):
    wide = 0.9 * W
    c.view(0, wide, 0, 2.54 * 2.55)
    v, d = FOUND[302]
    assert [round(s * v, 2) for s in SCALES] == [1.07, 1.30, 1.55] and round(1 / v, 3) == 0.346
    f = Plot(c, (1.3, 1.2, wide - 0.3, 5.7), (0.3, 0.6), (0.6, 1.8))
    c.polygon([f.at(0.3, 1), f.at(0.6, 1), f.at(0.6, 1.8), f.at(0.3, 1.8)], fill=tint(WRONG, 0.93), color=None, layer=BACK)
    f.axes([0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6], [0.6, 0.8, 1, 1.2, 1.4, 1.6, 1.8], "the scale: yield at 248 nm", "yield at 302 nm")
    f.curve([0.3, 0.6], [0.3 * v, 0.6 * v], GREY, 0.9)
    c.path([f.at(0.3, 1), f.at(0.6, 1)], color=WRONG, width=1.4, dash="dashed")
    for s, (color, _) in SCALES.items():
        f.bar(s, s * (v - d), s * (v + d), color, 0.13)
        f.mark(s, s * v, color, r=0.055, shape=SHAPE[s])
        f.text(s, s * v, f"{s * v:.2f}, {WHO[s]}", "left", dx=-0.25, dy=0.12, color=color)
    c.path([f.at(1 / v, 1), f.at(1 / v, 0.6)], color=INK, width=1.6, arrow="->")
    f.text(1 / v, 0.72, "at most 0.346", "right", dx=0.15)
    f.text(0.595, 0.93, "allowed: one for each photon at most", "left", color=WRONG)


@figure("p9-05-check-shape-or-height", size=(FULL * 0.95, 2.55), aspect="auto", kind="graph",
        alt="Six wavelengths from 305.5 to 320 nm on three scales, with a plain axis. The scale 0.535 runs from 1.27 to 0.16, the scale 0.45 from 1.07 to 0.13, the scale 0.37 from 0.88 to 0.11.")
def check(c):
    wide = 0.95 * W
    c.view(0, wide, 0, 2.54 * 2.55)
    part = [nm for nm in NM if 305 < nm < 321]
    f = Plot(c, (1.3, 1.2, wide - 0.3, 5.7), (304, 322), (0, 1.4))
    f.axes([305, 310, 315, 320], [0, 0.2, 0.4, 0.6, 0.8, 1, 1.2, 1.4], "wavelength in nm", "whole acetyl radicals for each photon")
    for k, (s, (color, dash)) in enumerate(SCALES.items()):
        f.curve(part, [s * FOUND[nm][0] for nm in part], color, 1.3, dash)
        for nm in part:
            f.mark(nm, s * FOUND[nm][0], color, shape=SHAPE[s])
        y = 0.95 + 0.14 * k
        c.path([f.at(314, y), f.at(315.4, y)], color=color, width=1.3, dash=dash)
        f.mark(314.7, y, color, shape=SHAPE[s])
        f.text(315.7, y, f"scale {s:g}", "right", color=color)
