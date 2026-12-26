"""F7, Chapter 11, fig:oct-lab-cards. The model with six straws, the five cards, and the map of the six corners."""


from _f7_11 import FIVE, NAME, SIX, SIX_NAMES, ball, bond, page, paint, polar, spot3, square
from _f7_10 import EDGE, FILL, disc, hull

from chb.figlib import FULL, figure

SIDES = {"xy": ("x", "y"), "xz": ("x", "z"), "yz": ("y", "z"), "x2": ("x", "y"), "z2": ("x", "z")}


def leaf(c, at, unit, deg, long, sign):
    """The part of a lobe that lies outside the hole of the card."""
    r = 0.2 * long
    pts = hull([polar(1.95 * unit, deg, at)] + disc(polar((long - r) * unit, deg, at), r * unit, 24))
    c.path(pts, closed=True, fill=FILL[sign], color=EDGE[sign], width=0.8)
    c.label(polar((long - r) * unit, deg, at), "+" if sign > 0 else "-", pos="center", size="footnotesize", color="white" if sign > 0 else "ink")


@figure("f7-11-lab-clouds-on-the-model", size=(FULL, 3.55), kind="drawing",
        alt="Upper left: a ball of clay with six straws at right angles, each with a paper flag: z up, minus z down, x toward you, minus x away, y right and minus y left. Upper right: a map with a ring of four places for x, y, minus x and minus y, and two places at the side for z and minus z. Below: five square cards with a hole in the middle. Three have their four lobes on the corners, one has them at the sides, and one has two long lobes and two short ones.")
def lab(c):
    page(c, FULL, 3.55)
    v = (28, 18, 1.7, (3.3, 6.2))
    parts = []
    for p, n in zip(SIX, SIX_NAMES, strict=True):
        parts += bond(c, v, (0, 0, 0), p, color="#D6B26A", width=4.0)
        q, z = spot3(tuple(1.1 * a for a in p), v)
        parts.append((z + 0.6, lambda q=q, n=n: (square(c, (q[0] - 0.3, q[1] - 0.2), (q[0] + 0.3, q[1] + 0.24), color="#475569", fill="white", width=0.9), c.label(q, n, pos="center", size="small"))))
    parts += ball(c, v, (0, 0, 0), 0.24, fill="#C08457", edge="#7C4A21", lift=0.3)
    paint(parts)
    mid = (8.7, 6.2)
    c.circle(mid, 1.25, fill=None, color="#94A3B8", width=1.2)
    for deg, n in ((-90, "x"), (0, "y"), (90, "-x"), (180, "-y")):
        c.circle(polar(1.25, deg, mid), 0.42, fill="white", color="#475569", width=1.1)
        c.label(polar(1.25, deg, mid), n, pos="center", size="small")
    for dy, n in ((0.8, "z"), (-0.8, "-z")):
        c.circle((11.7, mid[1] + dy), 0.42, fill="white", color="#475569", width=1.1)
        c.label((11.7, mid[1] + dy), n, pos="center", size="small")
    unit, half = 0.232, 4.75
    for k, n in enumerate(FIVE):
        at = (1.4 + 2.66 * k, 2.2)
        c.path([(at[0] + a * half * unit, at[1] + b * half * unit) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], closed=True, fill="#FFFBEB", color="#475569", width=1.1)
        c.circle(at, 1.75 * unit, fill="white", color="#475569", width=1.0)
        for j in range(4):
            if n == "z2":
                leaf(c, at, unit, 90 * j, 3.9 if j % 2 else 2.9, 1 if j % 2 else -1)
            else:
                leaf(c, at, unit, 90 * j + (0 if n == "x2" else 45), 4.0 if n == "x2" else 5.2, (-1) ** j)
        a, b = SIDES[n]
        for deg, word in ((0, a), (90, b), (180, "-" + a), (270, "-" + b)):
            x, y = polar((3.95 if len(word) == 1 or deg % 180 else 3.7) * unit, deg, at)
            if n in ("x2", "z2"):
                x, y = (x + 0.33, y) if deg % 180 else (x, y + 0.32)
            c.label((x, y), word, pos="center", size="footnotesize")
        c.label((at[0], 0.45), NAME[n], pos="center", size="small")
