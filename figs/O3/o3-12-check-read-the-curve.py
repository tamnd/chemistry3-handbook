"""O3, Chapter 12: check read the curve."""

from _o3_12 import KW, total
from _o3_12_draw import FULL, page, axes, curve, model, MODELS, np, tag, words, figure


@figure("o3-12-check-read-the-curve", size=(FULL, 2.65), aspect="auto", kind="graph",
        alt="Three graphs of lg k against pH. A falls with slope minus one and is flat from pH 6 on. B falls and rises with "
            "its lowest point at pH 7 and no flat part. C rises with slope one and bends down to a flat part near pH 6.")
def check_read_the_curve(c):
    page(c, FULL, 2.65)
    x = np.linspace(0, 14, 281)
    h = 10.0 ** -x
    cases = (("A", np.log10(total(x, (1e-7, 1e-1, 1e-9), KW))), ("B", np.log10(total(x, (1e-14, 1e-1, 1e-1), KW))), ("C", -2 + np.log10(1e-6 / (1e-6 + h))))
    for j, (name, y) in enumerate(cases):
        x0 = 1.15 + 4.35 * j
        at = axes(c, (x0, x0 + 3.55, 1.1, 5.5), (0, 14), (-10, 0), [0, 2, 4, 6, 8, 10, 12, 14], [-8, -4, 0], "pH", "", ywords=None if j == 0 else ["", "", ""])
        for t in (2, 4, 6, 8, 10, 12):
            c.segment(at(t, -10), at(t, 0), color="light", width=0.5, layer=0)
        curve(c, at, x, y, (-10, 0), MODELS[name], 2.1)
        tag(c, name, x0 + 1.8, 6.05)
    words(c, 0.2, 6.05, "$\\lg k$", pos="right")
    model(c, 13.4, 0.25)
