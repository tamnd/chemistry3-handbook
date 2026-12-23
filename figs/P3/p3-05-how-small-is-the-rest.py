"""P3, Chapter 5, fig:low-share. The entropy of benzoic acid at 25 degrees in slices of 10 K."""

from _p3_05 import ENTROPY, S, page, rect, tint, words

from chb.figlib import FULL, figure


@figure("p3-05-how-small-is-the-rest", size=(FULL, 1.75), aspect="auto", kind="graph",
        alt="A long bar that stands for 167.59 J/(mol K), cut into slices of 10 K. The first slice, from 0 to 10 K, is a thin line at the left end with 0.65. The slices around 50 K are the widest, "
            "and near 298 K a slice has 5.")
def slices(c):
    page(c, FULL, 1.75)
    x0, wide, y0, y1 = 0.5, 12.4, 1.7, 2.9
    total = S(298.16)
    assert round(total, 2) == 167.59 and round(S(10), 3) == 0.645 and round(100 * S(10) / total, 1) == 0.4

    def at(T):
        return x0 + wide * S(T) / total

    edges = [10.0 * k for k in range(30)] + [298.16]
    for k, (a, b) in enumerate(zip(edges, edges[1:])):
        rect(c, at(a), y0, at(b), y1, ENTROPY if k == 0 else tint(ENTROPY, 0.6 if k % 2 else 0.82), None)
    rect(c, x0, y0, x0 + wide, y1, None, "ink", 0.9)
    for T in (50, 100, 150, 200, 250, 298.16):
        c.segment((at(T), y0), (at(T), y0 - 0.15), color="ink", width=0.8)
        words(c, at(T), y0 - 0.45, f"{T:.0f} K", size="footnotesize")
    words(c, x0 + wide / 2, 0.55, "temperature at the edge of the slice", "mutedtext")
    c.arrow((1.15, 3.75), (0.55, 3.0), color="ink", width=1.3)
    words(c, 1.3, 3.8, "0 to 10 K: 0.65", ENTROPY, pos="right")
    step = S(295) - S(285)
    assert round(step, 1) in (4.9, 5.0), step
    mid = (at(280) + at(290)) / 2
    c.arrow((mid - 0.5, 3.75), (mid, 3.0), color="ink", width=1.3)
    words(c, mid - 0.6, 3.8, "ten kelvin here: 5", ENTROPY, pos="left")
