"""A1, Chapter 4, fig:spc-water-gives. The ions of ethanoic acid with 0.1 mol/L and with 1e-7 mol/L, as crowds of equal size."""

import numpy as np
from _a1_04 import FILL, HYDROXIDE, KW, OXONIUM, PKA, PRODUCT, RIM, STRUT, TITRANT, frame, mean_charge, page, places, solve

from chb.figlib import FULL, figure

COLOURS = "real"
ACID = PKA["ethanoic acid"]
N = 26                                                        # oxonium ions in each picture
ROWS = []
for ct in (0.1, 1e-7):
    p = solve([(ACID, ct, 0)])
    h = 10 ** -p
    base = round(N * KW / h / h)
    assert abs(h - mean_charge(ACID, p) * ct - KW / h) < 1e-12
    ROWS.append((round(p, 2), N, N - base, base))
assert ROWS == [(2.88, 26, 26, 0), (6.79, 26, 16, 10)]


@figure("a1-04-water-gives-too", size=(FULL, 2.55), aspect="auto", kind="particles",
        alt="Two boxes. Left, pH 2.88: 26 orange oxonium ions and 26 blue ethanoate ions. Right, pH 6.79: 26 oxonium ions, 16 ethanoate ions and 10 green hydroxide "
            "ions.")
def two(c):
    page(c, FULL, 2.55)
    for i, ((p, n, a, b), head) in enumerate(zip(ROWS, ("0.1 mol/L", r"$10^{-7}$ mol/L"), strict=True)):
        x0 = 0.1 + 6.9 * i
        frame(c, x0, 1.1, x0 + 6.36, 5.55, f"ethanoic acid, {head}, pH {p}")
        kinds = ["+"] * n + ["a"] * a + ["b"] * b
        kinds = [kinds[j] for j in np.random.default_rng(3 + i).permutation(len(kinds))]
        for (x, y), k in zip(places(len(kinds), (x0 + 0.35, 1.45, x0 + 6.0, 5.2), 0.54, 5 + i), kinds, strict=True):
            c.circle((x, y), 0.22, n=24, fill={"+": OXONIUM, "a": FILL[1], "b": HYDROXIDE}[k], color={"+": TITRANT, "a": RIM, "b": PRODUCT}[k], width=0.8)
            c.text((x, y), "$+$" if k == "+" else "$-$")
    for x, fill, ink, sign, words in ((0.8, OXONIUM, TITRANT, "$+$", r"$\mathrm{H_3O^+}$"), (4.0, FILL[1], RIM, "$-$", "ethanoate, from the acid"),
                                      (9.3, HYDROXIDE, PRODUCT, "$-$", r"$\mathrm{OH^-}$, from the water")):
        c.circle((x, 0.45), 0.2, n=24, fill=fill, color=ink, width=0.8)
        c.text((x, 0.45), sign)
        c.text((x + 0.35, 0.45), STRUT + words, pos="right")
