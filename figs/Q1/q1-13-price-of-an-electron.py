"""Q1, Chapter 13, fig:scf-price-of-an-electron. The price of the first electron of helium, beryllium and neon in three ways."""
from _q1_13 import FULL, GREY, ONE, TOTAL, bar, frame, page, rows

from chb.figlib import figure


@figure("q1-13-price-of-an-electron", size=(FULL, 2.9), kind="graph",
        alt="Three groups of three bars, the price of the first electron in hartree. Helium: 0.918 from the level, 0.862 with the ion computed anew, 0.904 measured. "
            "Beryllium: 0.309, 0.296, 0.343. Neon: 0.850, 0.722, 0.792. In each group the second bar is lower than the first and the third higher than the second.")
def prices(c):
    page(c, FULL, 2.9)
    t = {r["atom"]: [float(r[k]) for k in ("highest_level_hartree", "ion_anew_minus_atom_hartree", "measured_first_ionization_hartree")] for r in rows("atoms.csv")}
    f = frame(c, (0, 12), (0, 1), (1.0, 1.0, 13.0, 5.7))
    f.axes("", "", xticks=(), yticks=(0, 0.25, 0.5, 0.75, 1), over=(0.1, 0.25))
    c.text((0.55, 6.3), r"price in $E_\mathrm{h}$", pos="right", gap=0)
    for i, (atom, name) in enumerate((("He", "helium"), ("Be", "beryllium"), ("Ne", "neon"))):
        a, b, m = t[atom][0], t[atom][1], t[atom][2]
        a = abs(a)
        assert b < a and b < m
        for j, (y, colour) in enumerate(((a, GREY), (b, ONE), (m, TOTAL))):
            x = 0.55 + 4 * i + 0.98 * j
            p, q = f(x, 0), f(x + 0.86, y)
            bar(c, *p, *q, colour, k=0.6 if colour != TOTAL else 0.35)
            c.text(((p[0] + q[0]) / 2, q[1]), f"{y:.3f}", pos="above", gap=2, size="footnotesize", tick=True)
        c.text((f(2.0 + 4 * i, 0)[0], 0.55), name)
    x = 4.0
    for words, colour, w in (("the level", GREY, 2.35), ("the ion anew", ONE, 2.95), ("measured", TOTAL, 2.2)):
        bar(c, x, 6.95, x + 0.35, 7.2, colour, k=0.6 if colour != TOTAL else 0.35)
        c.text((x + 0.45, 7.07), words, pos="right", gap=0)
        x += w
