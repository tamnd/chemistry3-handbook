"""O2, Chapter 5, fig:acy-soap. A fat with its three ester bonds, and what is left after the cut. No substance and no condition is named."""

from _o2_05 import IN, OUT, R3, np, page, way, words

from chb.figlib import FULL, figure

H = 3.2


def bond(c, p, q, colour="ink", double=False):
    p, q = np.asarray(p, float), np.asarray(q, float)
    if not double:
        c.path([p, q], color=colour, width=0.9)
        return
    n = np.array([-(q - p)[1], (q - p)[0]]) / np.linalg.norm(q - p) * 0.05
    for s in (1, -1):
        c.path([p + s * n, q + s * n], color=colour, width=0.9)


def tail(c, x, y, n, b, up):
    """A chain of n carbon atoms from (x, y) to the right."""
    pts = [(x + b * R3 * k, y + (0.5 * b if (k % 2 == 1) == up else 0)) for k in range(n + 1)]
    c.path(pts, color="ink", width=0.9)


def side(c, x, y, b, n, free):
    """One acid part with its C=O; free gives the carboxylate."""
    a = (x + b * R3, y + 0.5 * b)
    bond(c, (x + 0.17, y + 0.1), a)
    bond(c, a, (a[0], a[1] + 0.62 * b), double=True)
    words(c, a[0], a[1] + b, "O", "#B91C1C")
    words(c, x, y, r"$\mathrm{O^{-}}$" if free else "O", OUT if not free else "#B91C1C")
    c.path([(a[0] + b * R3 * k, a[1] - (0.5 * b if k % 2 else 0)) for k in range(n + 1)], color="ink", width=0.9)


@figure("o2-05-soap-is-an-ester-cut", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left, a fat: a short backbone of three carbon atoms, each with an oxygen atom that is joined to a C=O with a long zigzag chain. A dashed line crosses the three "
            "bonds between C=O and oxygen. Right, the pieces: glycerol, with three OH groups, and three carboxylate ions with long chains, bracketed with the word soap.")
def fat(c):
    page(c, FULL, H)
    b = 0.5
    ys = (6.0, 3.95, 1.9)
    spine = [(0.55, y) for y in ys]
    c.path(spine, width=0.9)
    for y in ys:
        c.path([(0.55, y), (1.05, y)], width=0.9)
        side(c, 1.25, y, b, 9, False)
    c.path([(1.5, 7.2), (1.5, 1.35)], color="#BE123C", width=1.2, dash="dashed")
    words(c, 1.75, 1.15, "the bonds that open", "#BE123C", "right")
    words(c, 2.6, 7.5, "a fat: three esters in one molecule")
    way(c, 6.15, 3.95, 0.9)
    x = 7.65
    c.path([(x, y) for y in ys], width=0.9)
    for y in ys:
        c.path([(x, y), (x + 0.42, y)], width=0.9)
        words(c, x + 0.48, y, "OH", OUT, "right")
        side(c, 9.25, y - 0.1, b, 7, True)
    words(c, 7.9, 0.75, "glycerol", OUT)
    words(c, 10.9, 0.75, "three carboxylate ions: soap", IN)
