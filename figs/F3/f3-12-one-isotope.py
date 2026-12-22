"""F3, Chapter 12, fig:awt-one-isotope. The shares of the isotopes of seven elements as rows of 100 percent, and the entry of the
table. Shares from refs/nistisotopes2015.yaml, entries from elements.yaml."""

from _f3_12 import HEAVY, LIGHT, MEAN, OTHER, WEIGHT, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SHARES = {"F": ((19, 1.0),), "P": ((31, 1.0),), "Au": ((197, 1.0),), "Cl": ((35, 0.7576), (37, 0.2424)),
          "Zn": ((64, 0.4917), (66, 0.2773), (67, 0.0404), (68, 0.1845), (70, 0.0061)),
          "Pb": ((204, 0.014), (206, 0.241), (207, 0.221), (208, 0.524))}
SHADES = (LIGHT, HEAVY, OTHER, MEAN, "#555555")
assert all(abs(sum(x for _, x in v) - 1) < 1e-3 for v in SHARES.values())


def entry(s):
    w = WEIGHT[s]
    return "[{}, {}]".format(*w["interval"]) if "interval" in w else f"{w['value']} ± {w['uncertainty']}"


@figure("f3-12-one-isotope", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Six rows of equal length, one for each element, cut into the shares of the isotopes. Fluorine, phosphorus and gold "
            "are one uncut piece. Chlorine has two pieces, zinc five and lead four. Beside each row stands its atomic weight: "
            "nine to eleven digits for the uncut rows, few for the others.")
def one_isotope(c):
    n = len(SHARES)
    f = ph.Frame(c, (-0.07, 1.55), (0, n + 0.5))
    for k, (s, parts) in enumerate(SHARES.items()):
        y0, y1, at = n - k - 0.86, n - k - 0.14, 0.0
        c.text(f(-0.02, (y0 + y1) / 2), s, pos="left", gap=0)
        for (a, x), colour in zip(parts, SHADES, strict=False):
            c.polygon([f(at, y0), f(at + x, y0), f(at + x, y1), f(at, y1)], fill=tint(colour, 0.7), color=colour, width=0.7)
            if x > 0.03:
                c.text(f(at + x / 2, (y0 + y1) / 2), str(a), size="footnotesize")
            at += x
        c.text(f(1.03, (y0 + y1) / 2), entry(s), pos="right", gap=0, color=MEAN)
    c.text(f(0, n + 0.25), "shares of the isotopes, by mass number", pos="right", gap=0)
    c.text(f(1.03, n + 0.25), "atomic weight", pos="right", gap=0, color=MEAN)
