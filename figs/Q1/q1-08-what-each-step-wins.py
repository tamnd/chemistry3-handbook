"""Q1, Chapter 8, fig:hli-what-each-step-wins. A table: what each function knows, its energy, and what is still missing."""

from _q1_08 import DIST, FIXED, FULL, INK, KINETIC, MANY, SEEN, SIZE, SPLIT, THREE, bar, page, text

from chb.figlib import figure

H = 3.1
ROWS = ((r"$\mathrm{e}^{-2r_1 - 2r_2}$", "the average push", FIXED), (r"$\mathrm{e}^{-\zeta(r_1 + r_2)}$", "the size of the cloud", SIZE),
        (r"$\mathrm{e}^{-ar_1 - br_2} + \mathrm{e}^{-br_1 - ar_2}$", "in and out", SPLIT), (r"$\mathrm{e}^{-\zeta(r_1 + r_2)}(1 + b\,r_{12})$", "the distance", DIST),
        (r"the same with $+\,c\,(r_1 - r_2)^2$", "both ways of avoiding", THREE), ("50 terms", "all of the equation", MANY))


@figure("q1-08-what-each-step-wins", size=(FULL, H), kind="graph",
        alt="A table with six rows. One fixed cloud: minus 74.83 electronvolts, 4.17 missing. Best size: minus 77.49, 1.52 missing. In and out: minus 78.25, 0.75 missing. The distance: minus 78.67, 0.33 missing. "
            "Both ways of avoiding: minus 78.98, 0.026 missing. 50 terms: minus 79.014, minus 0.009. Red bars show the missing energy, and they get shorter from row to row.")
def table(c):
    page(c, FULL, H)
    top, step = 7.35, 1.03
    cols = (0.15, 4.95, 8.45, 10.35)
    for x, words in zip(cols, ("function", "it knows", "energy, eV", "still missing, eV")):
        text(c, x, top, words, INK, "right", gap=0)
    c.segment((0.1, top - 0.38), (2.54 * FULL - 0.1, top - 0.38), color=INK, width=0.8)
    for i, (formula, knows, e) in enumerate(ROWS):
        y = top - 0.95 - step * i
        text(c, cols[0], y, formula, INK, "right", gap=0)
        text(c, cols[1], y, knows, INK, "right", gap=0)
        few = abs(e - SEEN) < 0.1
        text(c, cols[2], y, f"${e:.3f}$" if e == MANY else f"${e:.2f}$", INK, "right", gap=0)
        text(c, cols[3], y, f"${e - SEEN:.3f}$" if few else f"${e - SEEN:.2f}$", INK, "right", gap=0)
        w = 0.42 * (e - SEEN)
        if w > 0:
            bar(c, 11.55 + w / 2, y - 0.2, y + 0.2, w, KINETIC)
        c.segment((0.1, y - 0.5), (2.54 * FULL - 0.1, y - 0.5), color="light", width=0.5)
    c.segment((11.55, top - 0.6), (11.55, top - 0.95 - 5 * step - 0.35), color=INK, width=0.6)
    assert [round(e - SEEN, 2) for _, _, e in ROWS[:4]] == [4.17, 1.52, 0.75, 0.33] and [round(e - SEEN, 3) for _, _, e in ROWS[4:]] == [0.026, -0.009]
