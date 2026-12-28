"""T4, Chapter 2, fig:fed-steps-to-a-bottle. From natural gas to a milk bottle, with the molecules on the way."""

from _t4_02 import FULL, MARK, arrow, ball, bottle, box, figure, page, words

H = "#FFFFFF"


def mol(c, x, y, n, double=False, d=0.42):
    """A small flat molecule: n carbon atoms in a row with their hydrogen atoms."""
    x0 = x - d * (n - 1) / 2
    for i in range(n):
        a = x0 + d * i
        ends = [(a, y + 0.36), (a, y - 0.36)]
        if not double:
            ends += ([(a - 0.36, y)] if i == 0 else []) + ([(a + 0.36, y)] if i == n - 1 else [])
        for q in ends:
            c.segment((a, y), q, color="ink", width=0.9)
            c.circle(q, 0.09, color="ink", width=0.8, fill=H, layer=MARK)
        if i:
            for e in ((-0.05, 0.05) if double else (0,)):
                c.segment((a - d, y + e), (a, y + e), color="ink", width=0.9)
    for i in range(n):
        ball(c, x0 + d * i, y, 0.13)


@figure("t4-02-steps-to-a-bottle", size=(FULL, 2.3), kind="particles",
        alt="Five boxes with arrows. Natural gas has many molecules with one carbon atom and a few with two. Next ethane with two carbon atoms, then ethene with a double bond, then a long chain, then a milk "
            "bottle.")
def views(c):
    page(c, FULL, 2.3)
    names = (("natural gas", ["taken from", "the ground"]), ("ethane", ["taken out", "of the gas"]), ("ethene", ["has lost", "two H"]), ("polyethylene", ["thousands", "in a chain"]),
             ("a bottle", ["melted", "and blown"]))
    for k, (name, low) in enumerate(names):
        x = 1.35 + 2.72 * k
        box(c, x - 1.12, 1.4, x + 1.12, 4.7)
        words(c, x, 5.15, name)
        words(c, x, 0.75, low, colour="mutedtext")
        if k:
            arrow(c, [(x - 1.6, 3.05), (x - 1.15, 3.05)], colour="ink")
    for dx, dy in ((-0.55, 1.05), (0.55, 1.05), (-0.55, -1.05), (0.55, -1.05)):
        mol(c, 1.35 + dx, 3.05 + dy, 1)
    mol(c, 1.35, 3.05, 2)
    mol(c, 4.07, 3.05, 2)
    mol(c, 6.79, 3.05, 2, double=True)
    pts = [(9.51 - 0.85 + 0.19 * i, 3.05 + (0.1 if i % 2 else -0.1)) for i in range(10)]
    c.path([(8.5, 2.98), *pts, (10.52, 3.12)], color="ink", width=1.0)
    for p in pts:
        ball(c, *p, r=0.085)
    bottle(c, 12.23, 1.8, 2.4)
