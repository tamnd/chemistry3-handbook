"""O2, Chapter 14, fig:ser-bead. One round of a chain that grows on a bead."""

from _o2_14 import CENTRE, IN, NOTE, OUT, goes, math, np, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 2.75
X = (1.4, 4.95, 8.5, 12.02)


def bead(c, x, y, colours, cap, ready=False):
    """A bead with a chain that stands on it. cap is True for a coat on the last unit."""
    t = np.linspace(math.radians(18), math.radians(162), 40)
    c.polygon(np.stack([x + 1.25 * np.cos(t), y - 1.2 + 1.25 * np.sin(t)], axis=1), fill=tint("muted", 0.7), color="muted", width=1.1)
    n = len(colours)
    c.path([(x, y), (x, y + 0.45 + 0.5 * (n - 1))], color="ink", width=1.2, layer=FILL)
    for k, ink in enumerate(colours):
        c.circle((x, y + 0.45 + 0.5 * k), 0.23, n=48, color=ink, fill=tint(ink, 0.7), width=1.0)
    top = y + 0.45 + 0.5 * (n - 1)
    if cap:
        hat(c, x, top + 0.24)
    else:
        c.path([(x, top + 0.23), (x, top + 0.42)], color=IN, width=1.2)
        words(c, x, top + 0.62, r"$\mathrm{NH_2}$", IN)


def hat(c, x, y):
    c.polygon([(x - 0.3, y - 0.06), (x + 0.3, y - 0.06), (x + 0.18, y + 0.32), (x - 0.18, y + 0.32)], fill=tint(NOTE, 0.5), color=NOTE, width=1.0)


@figure("o2-14-chain-on-a-bead", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four pictures from left to right of a round bead with a chain of small circles that stands on it. First: two units, and the last one wears a brown cap, the coat. Second: the "
            "cap is off, and an NH2 group stands at the top. Third: a new unit with a cap and an X comes, and more of them float round the bead. Fourth: three units on the bead with the "
            "cap on top, and drops of liquid carry the loose units away. An arrow leads from the last picture back to the second one.")
def round_(c):
    page(c, FULL, H)
    old = [CENTRE, CENTRE]
    y = 2.1
    bead(c, X[0], y, old, True)
    bead(c, X[1], y, old, False)
    bead(c, X[2], y, old, False)
    bead(c, X[3], y, [*old, IN], True)
    for dx, dy, first in ((0.85, 2.75, True), (-1.05, 2.5, False), (1.15, 1.35, False), (-1.05, 1.1, False)):
        p = (X[2] + dx, y + dy)
        c.circle(p, 0.23, n=48, color=IN, fill=tint(IN, 0.7), width=1.0)
        hat(c, p[0], p[1] + 0.24)
        words(c, p[0] - 0.36, p[1] - 0.12, "X", OUT)
        if first:
            goes(c, (p[0] - 0.35, p[1] - 0.4), (X[2] + 0.35, y + 1.75), IN)
    for dx, dy in ((-1.1, 1.5), (1.05, 1.3)):
        p = (X[3] + dx, y + dy)
        c.circle(p, 0.19, n=48, color="muted", fill=tint("muted", 0.8), width=0.8)
        goes(c, (p[0], p[1] - 0.3), (p[0], p[1] - 1.0), "muted")
    for x, rows in zip(X, (("the coat waits", "on the last unit"), ("coat off", ""), ("units with a", "ready C=O, in excess"), ("linked, and the", "rest washed away")), strict=True):
        words(c, x, 0.7 if rows[1] else 0.48, rows[0])
        if rows[1]:
            words(c, x, 0.28, rows[1])
    for a, b in zip(X, X[1:], strict=False):
        goes(c, (a + 1.4 if a < 8 else a + 1.45, y + 0.35), (b - 1.4 if a < 8 else b - 1.4, y + 0.35), width=1.2)
    c.path([(X[3], 5.0), (X[3], 6.25), (X[1], 6.25)], color="ink", width=1.1)
    goes(c, (X[1], 6.25), (X[1], 4.35), width=1.1)
    words(c, X[2] + 0.1, 6.55, "the next round")
