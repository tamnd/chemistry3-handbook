"""O1, How to use this book, fig:o1-three-linked-pictures. One SN2 act in arrows, energy and space, with what each row tells and leaves out."""

import numpy as np
from _o1_08 import CENTRE, IN, OUT, ball, dash, mark, page, state, step, table, umbrella, words

from chb.figlib import FULL, figure

M = step("hydroxide-and-bromomethane")
HILL = 4.184 * float(next(r["e_kcal_per_mol"] for r in table("rates-1946", "arrhenius") if r["bromide"] == "bromomethane"))
assert round(HILL) == 84
H = 3.4
XS = (4.5, 7.95, 11.35)
ROWS = [(7.05, "arrows", ("which pair", "goes where?")), (4.05, "energy", ("how high is", "the hill?")), (1.35, "space", ("where do the", "atoms stand?"))]


def number(c, x, y, k):
    c.circle((x, y), 0.24, fill="white", color="ink", width=0.8)
    c.text((x, y), str(k))


def model(c, x, y, n, scale=0.48):
    """The moment with the part n of the new bond, a little turned, so that the three hydrogen atoms stand apart."""
    o, k, b, *hs = [np.array(p) for p in umbrella(n)]
    see = lambda p: np.array([x + scale * (p[0] + 0.3 * p[2]), y + scale * (p[1] - 0.16 * p[2])])
    for p, part in ((o, n), (b, 1 - n)):
        if part > 0.95:
            c.segment(see(p), see(k), color="ink", width=1.4)
        elif part > 0.05:
            dash(c, see(p), see(k), "ink", 1.2)
    for front in (False, True):
        for h in hs:
            if (h[2] > 0) == front:
                c.segment(see(k), see(h), color="ink", width=1.4)
                ball(c, see(h), 0.16, "white")
        if not front:
            ball(c, see(k), 0.24, CENTRE)
    ball(c, see(o), 0.25, IN, "$\\mathrm{O}$")
    ball(c, see(b), 0.31, OUT, "$\\mathrm{Br}$")


@figure("o1-00-three-linked-pictures", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three rows with the moments 1, 2 and 3 side by side. Arrows, which pair goes where: hydroxide and bromomethane with two curved arrows, "
            "then the state on top with two dashed bonds, then methanol and bromide. Energy, how high is the hill: a curve that starts at 1, "
            "goes over one hill of 84 kJ/mol at 2, and ends lower at 3. Space, where do the atoms stand: in 1 the three hydrogen atoms lean "
            "toward the oxygen atom that comes, in 2 they stand upright, in 3 they lean the other way.")
def three_linked(c):
    page(c, FULL, H)
    for y, name, ask in ROWS:
        words(c, 0.1, y + 0.5, name, "accent", "right")
        for i, t in enumerate(ask):
            words(c, 0.1, y - 0.42 * i, t, "ink", "right", size="small")
    for y in (5.9, 2.55):
        c.segment((0.1, y), (13.3, y), color="light", width=0.8)
    for k, x in enumerate(XS):
        number(c, x, 8.3, k + 1)
    # arrows
    y = 6.95
    for k, x, left in ((1, XS[0], 1.72), (2, XS[2], 1.3)):
        d, at = state(c, M, k, x - left, y, letters=(3,), bond=0.6)
        for n, colour in ((2, IN), (3, CENTRE), (4, OUT)):
            mark(c, at(n), colour, 0.3)
    x = XS[1]
    for q, t, colour in ((-1.1, r"\mathrm{HO}", IN), (0.0, r"\mathrm{CH_3}", CENTRE), (1.1, r"\mathrm{Br}", OUT)):
        mark(c, (x + q, y), colour, 0.34)
        c.label((x + q, y), t, pos="center")
    dash(c, (x - 0.78, y), (x - 0.35, y), "ink", 1.1)
    dash(c, (x + 0.37, y), (x + 0.8, y), "ink", 1.1)
    for s in (1, -1):
        c.path([(x + s * 1.38, y + 0.42), (x + s * 1.5, y + 0.42), (x + s * 1.5, y - 0.42), (x + s * 1.38, y - 0.42)], color="ink", width=0.8)
    c.label((x + 1.64, y + 0.42), "\\ddagger", pos="center")
    c.label((x + 1.64, y + 0.05), "-", pos="center")
    # energy
    low, top, end = 3.2, 5.0, 2.85
    pts = []
    for t in np.linspace(0, 1, 121):
        a = low if t < 0.5 else end
        q = np.clip((t if t < 0.5 else 1 - t) / 0.5 * 1.25 - 0.25, 0, 1)
        pts.append((XS[0] - 1.4 + t * (XS[2] - XS[0] + 2.8), a + (top - a) * (1 - np.cos(np.pi * q)) / 2))
    c.curve(pts, color="ink")
    c.path([(XS[0], low), (XS[0] + 1.35, low)], color="muted", width=0.7, dash="dashed")
    c.path([(5.8, low), (5.8, top)], color="muted", width=0.9, arrow="<->")
    c.segment((5.6, top), (XS[1] - 0.2, top), color="muted", width=0.6, dash="dashed")
    words(c, 5.65, 4.1, "84 kJ/mol", "ink", "left")
    for k, (x, y) in enumerate(((XS[0], low), (XS[1], top), (XS[2], end))):
        number(c, x, y + 0.42, k + 1)
        c.circle((x, y), 0.07, fill="ink", color=None)
    # space
    for x, n, off in zip(XS, (0.02, 0.5, 0.98), (0.25, 0.0, -0.25), strict=True):
        model(c, x + off, 1.3, n)
