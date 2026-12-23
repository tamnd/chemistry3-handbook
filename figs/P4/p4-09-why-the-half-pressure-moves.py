"""P4, Chapter 9, fig:alo-why-the-half-pressure-moves. A small hot molecule in a dense gas and a large one in a thin gas."""

from _p4_09 import COOL, FORMED, FULL, HOT, INK, SMALL, card, clock, math, np, page, partner, pl, text, tint

from chb.figlib import figure

H = 2.7


def chain(c, x, y, n, step=0.42, r=0.13, color=HOT):
    """A molecule of n atoms with springs between them, on a small arc."""
    u = np.linspace(-(n - 1) / 2, (n - 1) / 2, n)
    p = [(x + step * v * math.cos(0.06 * v), y + 0.16 * (-1) ** i + 0.02 * v * v) for i, v in enumerate(u)]
    for a, b in zip(p, p[1:], strict=False):
        pl.spring(c, a, b, 3, 0.14, 0.05, color=color)
    for q in p:
        c.circle(q, r, n=36, color=color, fill=tint(color, 0.5), width=0.8)


@figure("p4-09-why-the-half-pressure-moves", size=(FULL, H), kind="particles",
        alt="Left, a hot molecule of three atoms with many partners near it, and a clock that is nearly empty: short. Right, a hot molecule of nine atoms with one partner far away, and a clock that is three "
            "quarters full: long.")
def moves(c):
    page(c, FULL, H)
    near = [(-2.4, 0.6), (-1.75, -0.7), (-1.35, 0.9), (-0.6, -0.95), (-0.2, 1.15), (0.55, -0.8), (0.9, 0.95), (1.55, -0.55), (1.75, 0.6), (2.45, 0.05), (2.35, -0.95), (-2.55, -0.3)]
    for x, name, n, hits, part, words in ((3.45, "small molecule, dense gas", 3, near, 0.08, "a short wait, and hits soon"), (9.95, "large molecule, thin gas", 9, [(2.35, 1.15)], 0.75, "a long wait, and hits late")):
        card(c, x - 3.1, 0.3, x + 3.1, 6.6)
        text(c, x, 6.2, name, INK)
        chain(c, x, 4.15, n)
        for u, v in hits:
            partner(c, x + u, 4.15 + 1.15 * v, 0.16, "")
        clock(c, x - 1.0, 1.75, 0.5, part, FORMED)
        clock(c, x + 1.0, 1.75, 0.5, part, COOL)
        text(c, x - 1.0, 1.0, "opening", FORMED, size=SMALL)
        text(c, x + 1.0, 1.0, "next hit", COOL, size=SMALL)
        text(c, x, 0.58, words, INK, size=SMALL)
