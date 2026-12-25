"""P6, Chapter 13, fig:nei-ring-numbers. The three energies of the ring of four at four temperatures."""

from _p6_13 import (
    ENERGY,
    FACTOR,
    FULL,
    GREY,
    MANY,
    SMALL,
    STORE,
    exp,
    page,
    rect,
    shares,
    words,
)
from chb.figlib import figure


@figure("p6-13-ring-in-numbers", size=(FULL, 2.5), kind="drawing",
        alt="A table for a ring of four at kT = 0.5, 1, 2 and 4. Energy -4, 2 ways: factors 2981, 54.6, 7.39, 2.72 and shares 99.8, "
            "90.1, 54.6, 29.9 percent. Energy 0, 12 ways: factor 1, shares 0.2, 9.9, 44.4, 66.0. Energy +4, 2 ways: the factor is "
            "below one, shares 0.0, 0.0, 1.0, 4.0.")
def f(c):
    page(c, FULL, 2.5)
    ways = {4: 2, 0: 12, -4: 2}
    temps = (0.5, 1, 2, 4)
    left, step = 4.1, 2.35
    words(c, 0.2, 5.85, "energy", pos="right", color=STORE)
    words(c, 1.75, 5.85, "ways", pos="right", color=STORE)
    for i, t in enumerate(temps):
        words(c, left + step * i + 0.85, 5.85, rf"$kT = {t}\,\varepsilon_\mathrm{{n}}$", color=STORE)
    c.segment((0.1, 5.45), (13.3, 5.45), color=STORE, width=0.8)
    for r, (e, n) in enumerate(ways.items()):
        y = 4.65 - 1.65 * r
        words(c, 0.2, y, {4: r"$+4\,\varepsilon_\mathrm{n}$", 0: "0", -4: r"$-4\,\varepsilon_\mathrm{n}$"}[e], pos="right", color=ENERGY)
        words(c, 1.95, y, str(n), pos="right", color=MANY)
        for i, t in enumerate(temps):
            x = left + step * i
            p = shares(t, ways)[e]
            v = exp(-e / t)
            name = f"{v:.0f}" if v > 100 else f"{v:.1f}" if v > 10 else f"{v:.3g}" if v >= 0.01 else f"{v:.4f}"
            words(c, x + 0.85, y + 0.42, "factor " + name, size=SMALL, color=FACTOR)
            rect(c, x, y - 0.33, x + 1.7, y + 0.08, color=GREY, width=0.5)
            if p > 0.002:
                rect(c, x, y - 0.33, x + 1.7 * p, y + 0.08, color=None, fill=MANY, k=0.45)
            words(c, x + 0.85, y - 0.6, f"{100 * p:.1f} \\%", size=SMALL)
        if r < 2:
            c.segment((0.1, y - 0.86), (13.3, y - 0.86), color=GREY, width=0.3)
    assert f"{shares(1, ways)[-4]:.3f} {shares(2, ways)[-4]:.3f} {shares(4, ways)[-4]:.3f}" == "0.901 0.546 0.299"
