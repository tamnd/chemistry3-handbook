"""M3, Four ideas from M1 and M2, fig:m3-one-page. Tidy and tangled chains, a cell, a gap, an empty place."""

import math

from _m3_00 import (
    CERAMIC,
    FULL,
    GREY,
    LINE,
    POLYMER,
    PULL,
    RIGHT,
    WRONG,
    figure,
    page,
    tint,
    words,
)

H, W, T = 3.5, 6.5, 4.15
RHO = 4 * 26.98 / (6.02214e23 * (404.9e-10) ** 3)
assert round(RHO, 2) == 2.7
assert round(1239.84 / 1.990) == 623


def frame(c, x, y, n, head):
    c.rounded_rect(x, y, x + W, y + T, 0.12, color="light", width=0.9, fill="#ffffff")
    words(c, x + 0.2, y + T - 0.3, f"{n}  {head}", pos="right", colour=PULL)


def fold(x, y, rows=6, w=0.95, step=0.16):
    """One chain that goes to and fro, with round ends."""
    out = []
    for k in range(rows):
        a, b = (x, x + w) if k % 2 == 0 else (x + w, x)
        out += [(a, y + k * step), (b, y + k * step)]
        if k < rows - 1:
            s = 1 if k % 2 == 0 else -1
            out += [(b + s * step / 2 * math.sin(t), y + k * step + step / 2 * (1 - math.cos(t))) for t in (0.5, 1.0, 1.57, 2.1, 2.6)]
    return out


@figure("m3-00-one-page", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four panels. 1, chains: two tidy blocks where a chain goes to and fro, and a tangle between them; the tidy part is stiff, the tangle soft above its glass temperature. "
            "2, a pattern of atoms seen from the front, with one square cell marked and an atom in the middle of its face; for aluminium four atoms and an edge of 404.9 pm give 2.70 g/cm³. "
            "3, a full band below, an empty one above, and a gap of 1.99 eV between them; light of 623 nm has just this energy. "
            "4, rows of atoms with one empty place; a neighbour steps into it, and on the way it has to get over a hill.")
def four(c):
    page(c, FULL, H)
    a, b, p, q = (0.1, 4.55), (6.85, 4.55), (0.1, 0.2), (6.85, 0.2)

    frame(c, *a, 1, "Chains, tidy and tangled")
    for x, y in ((a[0] + 0.55, a[1] + 1.9), (a[0] + 4.7, a[1] + 1.75)):
        c.path(fold(x, y), color=POLYMER, width=1.6)

    for s in range(3):
        pts = []
        for k in range(81):
            t = k / 80
            x = (a[0] + 0.55) + 0.95 + ((a[0] + 4.7) - (a[0] + 0.55) - 0.95) * t + 0.42 * math.sin(math.pi * t) * math.sin((7 + 2 * s) * t * 2 + s)
            y = a[1] + 2.0 + 0.32 * s * (1 - t) + 0.16 * s * t + 0.55 * math.sin(math.pi * t) * math.sin((9 + s) * t * 1.7 + 2 * s)
            pts.append((x, y))
        c.path(pts, color=tint(POLYMER, 0.35), width=1.4)
    words(c, a[0] + 1.05, a[1] + 1.3, "tidy: stiff")
    words(c, a[0] + 4.55, a[1] + 1.05, ["tangled: soft above the", "glass temperature"])
    words(c, a[0] + 0.2, a[1] + 0.35, "a bag holds, because it has both", "right", GREY)

    frame(c, *b, 2, "One small cell, copied")
    x0, y0, s = b[0] + 0.55, b[1] + 0.6, 0.82
    for i in range(4):
        for j in range(4):
            c.circle((x0 + s * i, y0 + s * j), 0.13, fill=tint(GREY, 0.35), color=GREY, width=0.6)
            if i < 3 and j < 3:
                c.circle((x0 + s * (i + 0.5), y0 + s * (j + 0.5)), 0.13, fill=tint(GREY, 0.6), color=GREY, width=0.6)
    c.polygon([(x0 + s, y0 + s), (x0 + 2 * s, y0 + s), (x0 + 2 * s, y0 + 2 * s), (x0 + s, y0 + 2 * s)], fill=None, color=WRONG, width=1.8)
    c.text((b[0] + 4.7, b[1] + 2.75), r"$\rho=\dfrac{Z\,M}{N_\mathrm{A}\,a^3}$")
    words(c, b[0] + 4.7, b[1] + 1.5, ["aluminium: 4 atoms,", "edge 404.9 pm", f"gives {RHO:.2f} g/cm³"])

    frame(c, *p, 3, "A gap for electrons")
    x0, x1, lo, hi = p[0] + 0.5, p[0] + 3.1, p[1] + 1.35, p[1] + 2.55
    c.polygon([(x0, p[1] + 0.45), (x1, p[1] + 0.45), (x1, lo), (x0, lo)], fill=tint(PULL, 0.55), color=PULL, width=1.0)
    c.polygon([(x0, hi), (x1, hi), (x1, p[1] + 3.45), (x0, p[1] + 3.45)], fill="#ffffff", color=PULL, width=1.0)
    words(c, (x0 + x1) / 2, p[1] + 0.9, "full")
    words(c, (x0 + x1) / 2, p[1] + 3.0, "empty")
    c.path([(x0 + 0.45, hi), (x0 + 0.45, lo)], color=WRONG, width=2.0, arrow="->")
    words(c, x0 + 0.65, (lo + hi) / 2, "1.99 eV", "right", WRONG)
    words(c, p[0] + 4.85, p[1] + 2.2, ["one electron falls:", "light of 623 nm, red"], colour=WRONG)
    words(c, p[0] + 4.85, p[1] + 1.0, ["foreign atoms put", "electrons in, or holes"])

    frame(c, *q, 4, "An empty place lets atoms walk")
    x0, y0, s = q[0] + 0.45, q[1] + 0.7, 0.66
    for i in range(4):
        for j in range(4):
            if (i, j) != (2, 1):
                c.circle((x0 + s * i, y0 + s * j), 0.24, fill=tint(CERAMIC, 0.55 if (i, j) == (1, 1) else 0.8), color=CERAMIC, width=0.8)
    c.path([(x0 + s, y0 + s), (x0 + 2 * s - 0.12, y0 + s)], color=RIGHT, width=2.0, arrow="->")
    xa, xb, base = q[0] + 3.35, q[0] + 6.1, q[1] + 1.35
    c.path([(xa + (xb - xa) * k / 60, base + 0.75 * (1 - math.cos(4 * math.pi * k / 60)) / 2) for k in range(61)], color=LINE, width=1.8)
    c.circle((xa + (xb - xa) / 2, base + 0.16), 0.13, fill=tint(CERAMIC, 0.55), color=CERAMIC, width=0.8)
    words(c, (xa + xb) / 2, q[1] + 2.9, ["each step costs energy,", "and heat pays it"])
    words(c, (xa + xb) / 2, q[1] + 0.75, "hot: many steps")


