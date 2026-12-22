"""F1, Chapter 11, fig:cha-tree. Four places are filled one after the other, and the tree has sixteen ends."""

from itertools import product

from _f1_11 import HEAVY, LIGHT, ways

from chb.figlib import FULL, MARK, figure

STEP, GAP = 3.0, 0.36
ENDS = list(product((0, 1), repeat=4))          # 0 is a bromine-79, 1 a bromine-81


def height(way):
    """The height of the knot that belongs to the first places in `way`: the middle of all ends behind it."""
    rows = [i for i, e in enumerate(ENDS) if e[:len(way)] == way]
    return -GAP * sum(rows) / len(rows)


@figure("f1-11-tree", size=(FULL, 2.9), kind="drawing",
        alt="A tree that grows from left to right. It forks at each of four places, so it has 2, 4, 8 and then 16 ends. Blue "
            "dots are bromine-79, red dots are bromine-81. Beside each end stands its number of bromine-81 atoms. One end has 0, "
            "four have 1, six have 2, four have 3, and one has 4.")
def tree(c):
    for n in range(4):
        for way in product((0, 1), repeat=n):
            for heavy in (0, 1):
                p, q = (STEP * n, height(way)), (STEP * (n + 1), height((*way, heavy)))
                c.segment(p, q, color="muted", width=0.8)
                c.circle(q, 0.13, fill=HEAVY if heavy else LIGHT, color="none", width=0, layer=MARK)
    c.circle((0, height(())), 0.1, fill="ink", color="none", width=0, layer=MARK)
    counts = [sum(e) for e in ENDS]
    assert [counts.count(k) for k in range(5)] == [ways(4, k) for k in range(5)]
    for i, k in enumerate(counts):
        c.text((4 * STEP + 0.35, -GAP * i), str(k), pos="right", gap=0, size="footnotesize")
    for n in range(4):
        c.text((STEP * (n + 1), 0.62), f"place {n + 1}", pos="center")
    c.text((4 * STEP + 0.95, 0.62), "heavy", pos="right", gap=0)
    c.circle((0.1, -4.6), 0.13, fill=LIGHT, color="none", width=0)
    c.text((0.35, -4.6), r"$^{79}\mathrm{Br}$", pos="right", gap=0)
    c.circle((0.1, -5.2), 0.13, fill=HEAVY, color="none", width=0)
    c.text((0.35, -5.2), r"$^{81}\mathrm{Br}$", pos="right", gap=0)
