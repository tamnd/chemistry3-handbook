"""O3, Chapter 1: three mechanisms one law."""

from _o3_01 import GREY, LEFT_OVER, MODELS, math, np, page, way, words

from chb.figlib import FULL, figure

def hill(c, x0, y0, spots, **kw):
    pts = []
    for (a, u), (b, v) in zip(spots, spots[1:]):
        t = np.linspace(0, 1, 24)
        pts += [(x0 + a + (b - a) * s, y0 + u + (v - u) * (1 - math.cos(math.pi * s)) / 2) for s in t]
    c.path(pts, color="ink", width=1.4, **kw)


@figure("o3-01-three-mechanisms-one-law", size=(FULL, 2.6), aspect="auto", kind="energy-profile",
        alt="Three energy profiles that are drawn and not measured. One step: A and B go over one pass to P. A balance first: A and "
            "B go over a low pass to the valley of a hidden species I, and then over a high pass to P. A dead end: from A and B a "
            "high pass leads to P on the right, and a low pass leads to the valley D on the left, with no way on.")
def three_mechanisms_one_law(c):
    page(c, FULL, 2.6)
    for k, t in enumerate(("one step", "a balance, then a slow step", "a dead end beside the way")):
        x = 0.12 + 4.52 * k
        c.rounded_rect(x, 0.85, x + 4.32, 5.75, 0.08, color=GREY, width=0.7)
        words(c, x + 2.16, 6.2, t)
        words(c, x + 2.16, 0.42, "$r = k\\,[\\mathrm{A}][\\mathrm{B}]$", LEFT_OVER)
    hill(c, 0.12, 0, [(0.3, 2.6), (0.9, 2.6), (2.2, 5.0), (3.5, 1.7), (4.05, 1.7)])
    words(c, 0.82, 2.2, "A + B")
    words(c, 3.9, 1.3, "P")
    hill(c, 4.64, 0, [(0.3, 2.6), (0.75, 2.6), (1.3, 3.6), (1.85, 3.05), (2.75, 5.0), (3.65, 1.7), (4.05, 1.7)])
    words(c, 5.3, 2.2, "A + B")
    words(c, 6.49, 2.65, "I", MODELS["C"])
    words(c, 8.42, 1.3, "P")
    hill(c, 9.16, 0, [(0.25, 3.05), (0.6, 3.05), (1.15, 3.6), (1.8, 2.6), (2.75, 5.0), (3.65, 1.7), (4.05, 1.7)])
    words(c, 9.55, 2.65, "D", MODELS["B"])
    words(c, 10.95, 2.2, "A + B")
    words(c, 12.94, 1.3, "P")
