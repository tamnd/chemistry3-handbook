"""A1, Chapter 4, fig:spc-check-shares. The shares of the forms of phthalic acid, without a name."""

from _a1_04 import LINE, PKA, STRUT, mean_charge, page, shares

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ACID = PKA["phthalic acid"]
assert abs(mean_charge(ACID, 4.18) - 1) < 0.01 and abs(mean_charge(ACID, 5.41) - 1.5) < 0.01


@figure("a1-04-check-read-shares", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Three curves against the pH from 0 to 9, named a, b and c. Curve a falls and crosses the rising curve b at pH 2.95. Curve b has a hill and crosses the "
            "rising curve c at pH 5.41.")
def curves(c):
    page(c, FULL, 2.4)
    f = ph.Frame(c, (0, 9), (0, 100), box=(1.2, 1.0, 13.1, 5.3))
    c.text((0.35, 5.8), STRUT + "share, \\%", pos="right", color="mutedtext")
    f.axes("", "", "", "", xticks=[p / 2 for p in range(19)], xticklabels=[str(p // 2) if p % 2 == 0 else "" for p in range(19)], yticks=(0, 25, 50, 75, 100), grid=True)
    for k, (x, y, name) in enumerate(((1.0, 90, "a"), (4.18, 97, "b"), (7.6, 90, "c"))):
        f.curve(lambda p, k=k: 100 * shares(ACID, p)[k], color=LINE[k + (k > 1)], width=2.3)
        c.text(f(x, y), STRUT + name, color=LINE[k + (k > 1)] if k else "#4F74C4")
    c.text((7.15, 0.2), "pH", color="mutedtext")
