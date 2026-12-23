"""A1, Chapter 4, fig:spc-lemonade-soda. A piece of lemonade with 0.050 mol/L of citric acid and 0.020 mol/L of sodium, pH 2.97."""

import numpy as np
from _a1_04 import CIT, CITRIC, GREY, OXONIUM, SODIUM, STRUT, counts, form, page, places, solve

from chb.figlib import FULL, figure

COLOURS = "real"
P = solve([(CITRIC, 0.050, 0)], 0.020)
N = counts(CITRIC, P, 150)
NA, H = 60, round(150 * 10 ** -P / 0.050)
assert N == [88, 61, 1, 0] and H == 3 and NA + H == N[1] + 2 * N[2] == 63


@figure("a1-04-lemonade-with-soda", size=(FULL, 2.75), aspect="auto", kind="particles",
        alt="A box with many dots: 88 pale ones with the digit 0, 61 blue ones with the digit 1, one with the digit 2, 60 small grey sodium ions with a plus sign and 3 "
            "orange oxonium ions with a plus sign. Below is the count: 63 plus and 63 minus.")
def glass(c):
    page(c, FULL, 2.75)
    c.polygon([(0.1, 1.35), (13.36, 1.35), (13.36, 6.9), (0.1, 6.9)], fill="#F5F9FC", color="light", width=0.8)
    kinds = [k for k, n in enumerate(N) for _ in range(n)] + ["Na"] * NA + ["H"] * H
    kinds = [kinds[i] for i in np.random.default_rng(4).permutation(len(kinds))]
    for (x, y), k in zip(places(len(kinds), (0.4, 1.62, 13.06, 6.63), 0.44, 12), kinds, strict=True):
        if k in ("Na", "H"):
            c.circle((x, y), 0.14 if k == "Na" else 0.19, n=20, fill=SODIUM if k == "Na" else OXONIUM, color=GREY if k == "Na" else "#B45309", width=0.7)
            c.text((x, y), "+", size="footnotesize")
        else:
            form(c, x, y, k)
    for x, y, draw, words in ((0.4, 0.8, "Na", f"{NA} " + r"$\mathrm{Na^+}$"), (0.4, 0.3, "H", f"{H} " + r"$\mathrm{H_3O^+}$"), (5.0, 0.8, 1, f"{N[1]} " + CIT[1]),
                              (5.0, 0.3, 2, f"{N[2]} " + CIT[2]), (10.0, 0.8, 0, f"{N[0]} " + CIT[0])):
        if draw in ("Na", "H"):
            c.circle((x, y), 0.14 if draw == "Na" else 0.19, n=20, fill=SODIUM if draw == "Na" else OXONIUM, color=GREY if draw == "Na" else "#B45309", width=0.7)
            c.text((x, y), "+", size="footnotesize")
        else:
            form(c, x, y, draw)
        c.text((x + 0.35, y), STRUT + words, pos="right")
    c.text((3.0, 0.55), STRUT + "63 plus")
    c.text((8.0, 0.55), STRUT + "63 minus")
    c.text((10.35, 0.3), STRUT + "no charge", pos="right", color="mutedtext")
