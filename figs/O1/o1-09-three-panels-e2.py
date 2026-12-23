"""O1, Chapter 9, fig:eli-three-panels. One E2 step in arrows, energy and space, with the same three moments in each row."""

import numpy as np
from _o1_09 import CENTRE, GO, IN, OUT, ball, dash, mark, number, page, state, step, table, words

from chb.figlib import FULL, figure

M = step("ethoxide-and-tertiary-bromide")
HILL = 4.184 * float(next(r["e2_kcal"] for r in table("elimination-1948", "arrhenius") if r["substance"] == "2-bromo-2-methylpropane"))
assert round(HILL) == 82
XS = (2.5, 6.75, 11.0)


def model(c, x, y, n, scale=0.62):
    """The two carbon atoms with H above the left one and Br below the right one; n is how far the step has gone, 0 to 1."""
    see = lambda p: np.array([x + scale * (p[0] + 0.32 * p[2]), y + scale * (p[1] - 0.2 * p[2])])
    lean = (1 - n) / 3
    out = np.sqrt(1 - lean ** 2)
    a, b = np.array([-0.75 + 0.08 * n, 0, 0]), np.array([0.75 - 0.08 * n, 0, 0])
    side = 0.5 - 0.17 * (1 - n)
    left = [a + 1.0 * np.array([-side, -lean * 1.1, s * out * 0.86]) for s in (1, -1)]
    right = [b + 1.4 * np.array([side, lean * 1.1, s * out * 0.86]) for s in (1, -1)]
    far = lambda full, part: full + 0.3 * np.log(1 / max(part, 0.12))
    h = a + np.array([-0.25, 0.97, 0]) * far(1.05, 1 - n)
    o = h + np.array([-0.35, 0.94, 0]) * far(0.95, n)
    br = b + np.array([0.25, -0.97, 0]) * far(1.9, 1 - n)
    for p, q, part in ((a, h, 1 - n), (h, o, n), (b, br, 1 - n)):
        if part > 0.9:
            c.segment(see(p), see(q), color="ink", width=1.4)
        elif part > 0.1:
            dash(c, see(p), see(q), "ink", 1.2)
    back = [(q, p, r, col) for q, p, r, col in ((left[1], a, 0.17, "white"), (right[1], b, 0.22, "#9CA3AF"))]
    front = [(left[0], a, 0.17, "white"), (right[0], b, 0.22, "#9CA3AF")]
    for q, p, r, col in back:
        c.segment(see(p), see(q), color="ink", width=1.4)
        ball(c, see(q), r, col)
    if n > 0.9:
        for s in (0.055, -0.055):
            c.segment(see(a) + [0, s], see(b) + [0, s], color="ink", width=1.3)
    else:
        c.segment(see(a), see(b), color="ink", width=1.4)
        if n > 0.1:
            dash(c, see(a) + [0, 0.1], see(b) + [0, 0.1], "ink", 1.1)
    for p in (a, b):
        ball(c, see(p), 0.23, CENTRE)
    for q, p, r, col in front:
        c.segment(see(p), see(q), color="ink", width=1.4)
        ball(c, see(q), r, col)
    ball(c, see(h), 0.2, GO, r"$\mathrm{H}$")
    ball(c, see(o), 0.27, IN, r"$\mathrm{O}$")
    ball(c, see(br), 0.32, OUT, r"$\mathrm{Br}$")


@figure("o1-09-three-panels-e2", size=(FULL, 3.6), kind="mechanism",
        alt="Three rows with the moments 1, 2 and 3. Arrows: ethoxide and 2-bromo-2-methylpropane with three curved arrows, then the state on top with "
            "dashed bonds, then ethanol, the alkene and bromide. Energy: one hill of 82 kJ/mol. Space: hydrogen stands above the left carbon atom with "
            "oxygen over it, and bromine stands below the right one, on the opposite side; in 3 the other groups lie flat around a double bond.")
def three_panels(c):
    page(c, FULL, 3.6)
    for k, x in enumerate(XS):
        number(c, x, 8.85, k + 1)
        if k:
            c.segment((x - 2.12, 0.2), (x - 2.12, 9.0), color="light", width=0.7)
    d, at = state(c, M, 1, 0.3, 7.2, bond=0.62)
    for n, colour in ((2, IN), (3, GO), (8, OUT)):
        mark(c, at(n), colour, 0.28)
    # the state on top, in letters
    x, y = XS[1] - 0.42, 7.2
    p, q = np.array([x, y]), np.array([x + 1.05, y])
    h, o, br = p + [0, 0.62], p + [-0.55, 1.15], q + [0, -0.8]
    c.segment(p + [0.36, 0], q + [-0.14, 0], color="ink", width=1.1)
    dash(c, p + [0.36, 0.11], q + [-0.14, 0.11], "ink", 1.0)
    dash(c, p + [0, 0.17], h + [0, -0.15], "ink", 1.1)
    dash(c, h + [-0.12, 0.1], o + [0.15, -0.14], "ink", 1.1)
    dash(c, q + [0, -0.15], br + [0, 0.17], "ink", 1.1)
    for t, s in ((r"\mathrm{CH_3}", (0.68, 0.5)), (r"\mathrm{CH_3}", (0.72, -0.32))):
        e = q + np.array(s)
        c.segment(q + 0.18 * np.array(s), e - 0.33 * np.array(s), color="ink", width=1.1)
        c.label(e + [0.1, 0], t, pos="center")
    for spot, colour, t in ((o, IN, r"\mathrm{O}"), (h, GO, r"\mathrm{H}"), (br, OUT, r"\mathrm{Br}")):
        mark(c, spot, colour, 0.26)
        c.label(spot, t, pos="center")
    c.label(p + [-0.05, 0], r"\mathrm{H_2C}", pos="center")
    c.label(q, r"\mathrm{C}", pos="center")
    c.segment(o + [-0.18, 0], o + [-0.32, 0], color="ink", width=1.1)
    c.label(o + [-0.64, 0], r"\mathrm{C_2H_5}", pos="center")
    for s, u in ((1, x + 2.2), (-1, x - 1.6)):
        c.path([(u - s * 0.13, y + 1.4), (u, y + 1.4), (u, y - 1.05), (u - s * 0.13, y - 1.05)], color="ink", width=0.8)
    c.label((x + 2.36, y + 1.35), "\\ddagger", pos="center")
    c.label((x + 2.36, y + 0.95), "-", pos="center")
    d, at = state(c, M, 2, 9.1, 7.05, bond=0.62)
    for n, colour in ((2, IN), (3, GO), (8, OUT)):
        mark(c, at(n), colour, 0.28)
    low, top, end = 3.85, 5.6, 3.5
    c.path([(0.55, 3.25), (0.55, 6.0)], color="ink", width=0.8, arrow="->")
    c.label((0.28, 5.85), "E", pos="center")
    pts = []
    for t in np.linspace(0, 1, 121):
        a, b = (low, top) if t < 0.5 else (end, top)
        u = np.clip((t if t < 0.5 else 1 - t) / 0.5 * 1.25 - 0.25, 0, 1)
        pts.append((XS[0] - 1.5 + t * (XS[2] - XS[0] + 3.0), a + (b - a) * (1 - np.cos(np.pi * u)) / 2))
    c.curve(pts, color="ink")
    c.path([(XS[0], low), (XS[0] + 1.5, low)], color="muted", width=0.7, dash="dashed")
    c.path([(3.85, low), (3.85, top)], color="muted", width=0.9, arrow="<->")
    c.segment((3.65, top), (XS[1] - 0.2, top), color="muted", width=0.6, dash="dashed")
    words(c, 3.7, 4.85, "82 kJ/mol", "ink", "left")
    for k, (px, py) in enumerate(((XS[0], low), (XS[1], top), (XS[2], end))):
        number(c, px, py - 0.36 if k != 1 else py - 0.4, k + 1)
        c.circle((px, py), 0.07, fill="ink", color=None)
    for px, n in zip(XS, (0.0, 0.5, 1.0), strict=True):
        model(c, px, 1.6, n, 0.5)
