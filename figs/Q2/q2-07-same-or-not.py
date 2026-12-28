"""Q2, Chapter 7, fig:cnf-same-or-not. Three pairs of butane shapes laid over each other. Places from data/Q2/butane-turn, chains.csv."""
from _q2_07 import EXACT, FULL, HYBRID, WARN, XTB, chain, figure, lines, np, page, turned


def sticks(c, atoms, at, scale, color, width):
    """The chain as thick sticks, seen along no special line."""
    a, b = np.radians(-24), np.radians(16)
    p = []
    for _, (x, y, z) in atoms:
        u, w = x * np.cos(a) + z * np.sin(a), -x * np.sin(a) + z * np.cos(a)
        p.append((at[0] + scale * u, at[1] + scale * (y * np.cos(b) - w * np.sin(b))))
    c.path(p, color=color, width=width)
    for q in p:
        c.circle(q, 0.13, color=color, fill="white", width=1.3)


@figure("q2-07-same-or-not", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="Three pairs of chains of four carbon atoms. In the first pair the two chains lie on each other, with a small shift. In the second pair the last atom of one chain points to the reader and that of the other away from the reader. In the third pair one chain is flat and stretched and the other one is bent.")
def same(c):
    page(c, FULL, 2.05)
    for x, one, two, col, ws in ((2.4, "+", 63.0, XTB, ("the same shape,", "count it once")), (6.75, "+", "−", HYBRID, ("a mirror image,", "same energy, two copies")), (11.1, "a", "+", WARN, ("another shape,", "another energy"))):
        for t, k, w in ((one, col, 2.4), (two, EXACT if col == HYBRID else "#374151", 1.4)):
            atoms = turned(chain([t]), 0, 2, 1)
            shift = 0.05 if t == 63.0 else 0.0
            sticks(c, atoms, (x - 0.3 + shift, 2.9 + shift), 0.95, k, w)
        lines(c, x, 0.75, *ws)
