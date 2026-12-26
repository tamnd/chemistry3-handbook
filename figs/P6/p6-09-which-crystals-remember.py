"""P6, Chapter 9, fig:lef-which-remember. What eight solids keep near 0 K."""

from _p6_09 import FULL, MANY, SMALL, STORE, R, grid, hatch, log, page, rect, words
from chb.figlib import figure

SOLIDS = (("argon", "a ball", 0), ("nitrogen", "two equal ends", 0), ("hydrogen chloride", "found its order at 98 K", 0),
          (r"a ring with Cl and NO$_2$", "two ends", 2.96), ("ice", "six ways, two rules", 3.4), ("carbon monoxide", "two ends", 4.6),
          ("a ring with Cl and Br", "two ends", 5.7), ("laughing gas, NNO", "two ends", 6.0))


@figure("p6-09-which-crystals-remember", size=(FULL, 2.95), kind="graph",
        alt="Eight solids with bars. Argon, nitrogen and hydrogen chloride: 0. A ring with chlorine and a nitro group: 2.96. Ice: 3.4. "
            "Carbon monoxide: 4.6. A ring with chlorine and bromine: 5.7. Laughing gas: 6. A dashed line stands at 5.76, R times the "
            "logarithm of 2.")
def f(c):
    page(c, FULL, 2.95)
    x0, k, top = 7.9, 0.78, 6.75
    grid(c, [x0 + k * v for v in range(7)], 1.0, top)
    for v in range(7):
        words(c, x0 + k * v, 0.72, str(v), size=SMALL)
    words(c, x0 + 3 * k, 0.28, "leftover entropy in J/(K mol)", size=SMALL)
    x = x0 + k * R * log(2)
    c.segment((x, 1.0), (x, top), color=STORE, width=1.2, dash="dashed")
    words(c, x, top + 0.3, r"$R\ln2$", size=SMALL, color=STORE)
    for i, (name, why, v) in enumerate(SOLIDS):
        y = 6.4 - 0.71 * i
        words(c, 0.2, y, name, pos="right")
        words(c, 4.45, y, why, pos="right", size=SMALL, color=STORE)
        if v:
            rect(c, x0, y - 0.21, x0 + k * v, y + 0.21, color=MANY, fill=MANY, k=0.6, width=0.8)
            hatch(c, x0, y - 0.21, x0 + k * v, y + 0.21)
        words(c, x0 + k * v + 0.13, y, ("0", "2.96", "3.4", "4.6", "5.7", "6")[(0, 2.96, 3.4, 4.6, 5.7, 6.0).index(v)], pos="right",
              color=MANY if v else "ink")
