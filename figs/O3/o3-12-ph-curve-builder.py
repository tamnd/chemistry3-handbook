"""O3, Chapter 12: ph curve builder."""

from _o3_12 import KW, lowest, total
from _o3_12_draw import FULL, page, axes, BASE, curve, FREE, GREY, math, model, np, WATER, words, figure


@figure("o3-12-ph-curve-builder", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Three small graphs of lg k against pH. In each the thin curve is the model reaction from before, and the thick "
            "one has one constant a hundred times as large. Water lifts the floor, acid moves the left arm to the right, base "
            "moves the right arm to the left.")
def ph_curve_builder(c):
    page(c, FULL, 2.75)
    k = (1e-6, 1e-2, 1.0)
    x = np.linspace(0, 14, 281)
    for j, (name, ink) in enumerate((("water × 100", WATER), ("acid × 100", FREE), ("base × 100", BASE))):
        x0 = 1.15 + 4.35 * j
        at = axes(c, (x0, x0 + 3.55, 1.1, 5.7), (0, 14), (-8, 0), [0, 7, 14], [-8, -4, 0], "pH", "", ywords=None if j == 0 else ["", "", ""])
        new = tuple(v * (100 if i == j else 1) for i, v in enumerate(k))
        curve(c, at, x, np.log10(total(x, k, KW)), (-8, 0), GREY, 1.1, "dashed")
        curve(c, at, x, np.log10(total(x, new, KW)), (-8, 0), ink, 2.2)
        words(c, x0 + 1.8, 6.55, name, ink)
        p, v = lowest(new, KW)
        c.circle(at(p, math.log10(v)), 0.09, fill="white", color=ink, width=1.1, layer=6)
        words(c, at(p, 0)[0], at(0, math.log10(v))[1] - 0.38, f"pH {p:.0f}", ink)
    words(c, 0.25, 6.1, "$\\lg k$", pos="right")
    model(c, 13.4, 0.25)
