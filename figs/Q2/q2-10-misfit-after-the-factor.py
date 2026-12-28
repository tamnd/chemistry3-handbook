"""Q2, Chapter 10, fig:irn-misfit. What is left after the best factor, band by band, for three methods."""

from _q2_10 import FORMALDEHYDE, FULL, GREY, HUE, SMALL, best_factor, lines, page, pl, rect, words

from chb.figlib import figure


@figure("q2-10-misfit-after-the-factor", size=(FULL, 2.7), kind="graph",
        alt="Six groups of three bars, one group for each band of formaldehyde from 1167 to 2843, for Hartree-Fock, B3LYP and PBE. The bars show the measured "
            "band minus the scaled wave, some up and some down.")
def fig(c):
    page(c, FULL, 2.7)
    left = {}
    for m in ("HF", "B3LYP", "PBE"):
        w = [v for v, _ in lines("formaldehyde", (m, "6-31g*"))]
        one, _ = best_factor(FORMALDEHYDE, w)
        left[m] = [a - one * b for a, b in zip(FORMALDEHYDE, w)]
    top = 20 * (int(max(abs(v) for r in left.values() for v in r) / 20) + 1)
    f = pl.Frame(c, (0, 6), (-top, top), box=(1.8, 0.95, 13.2, 5.9))
    step = 20 if top <= 60 else 40
    for t in range(-top, top + 1, step):
        c.segment(f(0, t), f(6, t), color=GREY, width=0.3 if t else 1.0)
        words(c, 1.6, f(0, t)[1], str(t).replace("-", "$-$"), pos="left", size=SMALL)
    for j, m in enumerate(("HF", "B3LYP", "PBE")):
        for i, v in enumerate(left[m]):
            x = i + 0.27 + 0.23 * j
            (x0, y0), (x1, y1) = f(x - 0.1, 0), f(x + 0.1, v)
            rect(c, x0, min(y0, y1), x1, max(y0, y1), color=HUE[m], fill=HUE[m], k=0.45)
        words(c, 8.2 + 1.7 * j, 6.45, m, color=HUE[m])
    for i, v in enumerate(FORMALDEHYDE):
        words(c, f(i + 0.5, 0)[0], 0.45, f"{v:g}")
    words(c, 0.2, 6.45, "measured minus scaled / cm$^{-1}$", pos="right")
