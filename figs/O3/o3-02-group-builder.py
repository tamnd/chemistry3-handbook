"""O3, Chapter 2: group builder."""

from _o3_02 import ALKANES, bill
from _o3_02_draw import FULL, page, bones, GREY, LARGE_RING, lines, OUT, SMALL_RING, words, figure


NAMES = [["ethane", "propane", "butane", "pentane"], ["2-methylpropane", "2-methylbutane", "2-methylpentane", "2-methylhexane"],
         ["2,2-dimethylpropane", "2,2-dimethylbutane", "2,2-dimethylpentane", "2,2-dimethylhexane"]]
def chain(c, x, y, ends, links):
    """The plain lines of the molecule with its middle at (x, y): a zigzag, with the branches at its second corner."""
    n, a, h = links + 2 + (1 if ends else 0), 0.42, 0.24
    p = [(x + a * (k - (n - 1) / 2), y + (h / 2 if k % 2 else -h / 2)) for k in range(n)]
    bones(c, p, [(k, k + 1) for k in range(n - 1)], "ink", 1.5)
    tips = {0: (), 1: ((0, 0.48),), 2: ((-0.24, 0.42), (0.24, 0.42))}[ends]
    for u, v in tips:
        c.segment(p[1], (p[1][0] + u, p[1][1] + v), color="ink", width=1.5)


@figure("o3-02-group-builder", size=(FULL, 3.2), aspect="auto", kind="structure",
        alt="Twelve alkanes as plain lines in three rows and four columns. The rows are no branch, one branch and two "
            "branches at one carbon atom, the columns are none to three CH2 groups. Under each molecule stand the sum of its "
            "bill and the measured heat of formation. The two differ by less than 1 kilojoule per mole in the first row, by "
            "at most 2 in the second, and by at most 5 in the third.")
def group_builder(c):
    page(c, FULL, 3.2)
    minus = lambda v: f"$-${abs(v):.1f}"
    c.segment((2.35, 0.85), (2.35, 7.9), color=GREY, width=0.7)
    c.segment((0.25, 7.15), (13.2, 7.15), color=GREY, width=0.7)
    for k, t in enumerate(("no $\\mathrm{CH_2}$", "one $\\mathrm{CH_2}$", "two $\\mathrm{CH_2}$", "three $\\mathrm{CH_2}$")):
        words(c, 3.75 + 2.75 * k, 7.55, t, SMALL_RING)
    for i, rows in enumerate((["no branch"], ["one branch"], ["two branches", "at one carbon"])):
        y = 6.15 - 2.05 * i
        lines(c, 0.25, y - 0.2, rows, pos="right")
        for k, n in enumerate(NAMES[i]):
            x = 3.75 + 2.75 * k
            chain(c, x, y + (0 if i == 0 else -0.1), i, k)
            words(c, x - 0.08, y - 0.75, minus(bill(n)), LARGE_RING, pos="left")
            words(c, x + 0.08, y - 0.75, minus(ALKANES[n][5]), OUT, pos="right")
    words(c, 0.25, 0.42, "blue: the sum of the bill;", LARGE_RING, pos="right")
    words(c, 4.75, 0.42, "orange: measured;", OUT, pos="right")
    words(c, 7.95, 0.42, "gas at 298 K, kJ/mol", "mutedtext", pos="right")
