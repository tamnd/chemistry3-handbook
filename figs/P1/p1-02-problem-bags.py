"""P1, Chapter 2, fig:mol-problem-bags. Four closed bags with labels on four scales; one label is wrong."""

from _p1_02 import MARK, bag, scale

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

ONE, TWO = 7.52, 8.50                                  # g, the masses that the problem gives
BAGS = (("A", 1, "376.0 g"), ("B", 1, "1128.0 g"), ("C", 2, "425.0 g"), ("D", 2, "225.6 g"))
SIZE = {"A": 0.75, "B": 1.05, "C": 0.8, "D": 0.62}
for name, kind, mass in BAGS:                          # a right label gives a whole number, and the wrong one does not
    m = float(mass.split()[0])
    n, other = m / (ONE if kind == 1 else TWO), m / (TWO if kind == 1 else ONE)
    good, bad = (other, n) if name == "D" else (n, other)
    assert abs(good - round(good)) < 1e-6 and abs(bad - round(bad)) > 0.2


@figure("p1-02-problem-bags", size=(FULL, 1.95), kind="drawing",
        alt="Four closed bags, each on a scale and each with a label. A, one euro, 376.0 g. B, one euro, 1128.0 g. C, two "
            "euro, 425.0 g. D, two euro, 225.6 g.")
def bags(c):
    for k, (name, kind, mass) in enumerate(BAGS):
        x = 5.0 * k
        top = scale(c, x, 0, mass)
        s = SIZE[name]
        bag(c, x, top, w=2.4 * s, h=2.4 * s, colour="muted")
        c.text((x, top + 0.85 * s), {1: "1 €", 2: "2 €"}[kind], pos="center", gap=0)
        c.text((x - 1.9, 3.3), name, pos="center", gap=0, color=MARK)
