"""P7, Chapter 12, fig:pou-opening-two-pipes. Four pipes after seven years: a current and a balance."""

from _p7 import STRUT, page
from _p7_06 import bar
from _p7_12 import LONG, OXIDIZED, SITES, pipes, tint

from chb.figlib import FULL, figure

WEIGHED = {n: pipes()[n][2] for n in LONG}
assert list(WEIGHED.values()) == [125, 71, 55, 4.8] and all(abs(LONG[n] / pipes()[n][1] - 1) < 0.021 for n in LONG)


@figure("p7-12-opening-two-pipes", size=(FULL, 2.7), kind="graph",
        alt="Pairs of level bars for four pipes: grams of iron lost in seven years, computed from a current and weighed. Berwick Lock 168 and 125, Bonnet Carre 104 and 71, Grenada Dam 65 "
            "and 55, Sardis Dam 6.4 and 4.8.")
def opening(c):
    page(c, FULL, 2.7)
    x0, k, y = 3.3, 9.0 / 180, 5.75
    for v in (0, 50, 100, 150):
        c.segment((x0 + k * v, 0.95), (x0 + k * v, 6.0), color="light", width=0.6)
        c.text((x0 + k * v, 0.68), f"{v}")
    c.text((x0 + k * 90, 0.24), STRUT + "grams of iron lost in seven years")
    for name in LONG:
        a, b = LONG[name], WEIGHED[name]
        bar(c, x0, y - 0.45, x0 + k * a, y, OXIDIZED, "white")
        bar(c, x0, y - 0.95, x0 + k * b, y - 0.5, OXIDIZED, tint(OXIDIZED, 0.35))
        c.text((x0 - 0.15, y - 0.475), STRUT + SITES[name[0]], pos="left", gap=2)
        c.text((x0 + k * a, y - 0.225), STRUT + f"{a:g}" + (" computed" if name == "F8" else ""), pos="right", gap=3)
        c.text((x0 + k * b, y - 0.725), STRUT + f"{b:g}" + (" weighed" if name == "F8" else ""), pos="right", gap=3)
        y -= 1.2
    c.segment((x0, 0.95), (x0, 6.0), width=1.0)
