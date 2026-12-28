"""Q2, Chapter 10, fig:irn-one-factor. The lines of B3LYP/6-31G* before and after the factor, over the measured bands."""

from _q2_10 import FORMALDEHYDE, FULL, HYBRID, MAIN, MEASURED, Strip, arrow, best_factor, lines, page, words

from chb.figlib import figure


@figure("q2-10-one-factor-moves-all", size=(FULL, 2.5), kind="spectrum",
        alt="Three rows on one scale from 3300 to 1000 wavenumbers. Top: the six computed lines of B3LYP/6-31G*. Middle: the same lines after the factor, each "
            "moved to the right, the high ones farther than the low ones. Bottom: the six measured bands, nearly at the same places.")
def fig(c):
    page(c, FULL, 2.5)
    w = [v for v, _ in lines("formaldehyde", MAIN)]
    one, _ = best_factor(FORMALDEHYDE, w)
    s = Strip(c, 3.6, 13.2, 1.3, 4.5, left=3300, right=1000)
    s.axis(ticks=(3000, 2500, 2000, 1500, 1000))
    for v, m in zip(w, FORMALDEHYDE):
        x0, x1, x2 = s.x(v), s.x(one * v), s.x(m)
        c.segment((x0, 4.75), (x0, 5.6), color=HYBRID, width=1.8)
        arrow(c, (x0, 4.7), (x1, 3.95), color=HYBRID, width=0.8)
        c.segment((x1, 3.0), (x1, 3.85), color=HYBRID, width=1.8)
        c.segment((x2, 1.3), (x2, 2.15), color=MEASURED, width=2.2)
    words(c, 3.3, 5.15, "B3LYP/6-31G*", pos="left", color=HYBRID)
    words(c, 3.3, 3.4, f"times {one:.3f}", pos="left", color=HYBRID)
    words(c, 3.3, 1.75, "measured", pos="left")
