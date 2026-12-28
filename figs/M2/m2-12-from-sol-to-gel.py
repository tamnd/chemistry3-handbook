"""A sol, a gel and a dry solid with pores, all with the same two metals."""

from _m2_making import *

INKS = (AMBER, BLUE)
NODES = ((0.0, 0.9), (0.9, 0.0), (1.1, 1.3), (0.35, 2.2), (0.0, 3.1), (1.5, 3.2), (2.0, 2.2), (2.3, 0.75), (3.2, 0.0), (3.3, 1.5), (2.8, 3.1), (3.6, 2.5))
EDGES = ((0, 2), (1, 2), (2, 3), (3, 4), (3, 5), (5, 6), (2, 7), (6, 7), (7, 8), (7, 9), (6, 9), (9, 11), (10, 11), (5, 10))


def net():
    """Points along the threads of the net, about 0.2 apart."""
    out = []
    for i, j in EDGES:
        (x0, y0), (x1, y1) = NODES[i], NODES[j]
        n = max(int(math.dist(NODES[i], NODES[j]) / 0.2), 1)
        for k in range(n + 1):
            s = k / n
            bend = 0.14 * math.sin(math.pi * s) * (1 if (i + j) % 2 else -1)
            out.append((x0 + (x1 - x0) * s - bend * (y1 - y0) / 1.5, y0 + (y1 - y0) * s + bend * (x1 - x0) / 1.5))
    kept = []
    for p in out:
        if all(math.dist(p, q) > 0.13 for q in kept):
            kept.append(p)
    return kept


@figure("m2-12-from-sol-to-gel", size=(FULL, 2.4), aspect="auto", kind="particles",
        alt="Three panels. Sol: small particles in two colours float in a liquid. Gel: the same particles form a net that goes through all of the liquid. Dry: the liquid is gone, and the net is drawn together to a smaller solid with pores. The two colours are mixed in all three.")
def sol(c):
    page(c, FULL, 2.4)
    pts, rnd = net(), random.Random(8)
    inks = [INKS[rnd.random() < 0.5] for _ in pts]
    for k, (t, note_) in enumerate((("sol", "particles float"), ("gel", "a net holds the liquid"), ("dry", "smaller, with pores"))):
        x = 0.3 + 4.5 * k
        if k < 2:
            c.polygon([(x, 1.2), (x + 3.9, 1.2), (x + 3.9, 4.9), (x, 4.9)], fill=tint(BLUE, 0.92), color=EDGE, width=1.0)
        else:
            c.polygon([(x, 1.2), (x + 3.9, 1.2), (x + 3.9, 4.9), (x, 4.9)], color=SOFT, width=1.0, dash="dashed")
        words(c, x + 1.95, 5.5, t)
        words(c, x + 1.95, 0.7, note_, colour="mutedtext")
        if k < 2:
            c.arrow((x + 3.98, 3.05), (x + 4.42, 3.05), color="ink", width=1.5)
    free, tries = [], 0
    while len(free) < len(pts) and tries < 20000:
        tries += 1
        p = (rnd.uniform(0.12, 3.78), rnd.uniform(0.12, 3.58))
        if all(math.dist(p, q) > 0.24 for q in free):
            free.append(p)
    for (x, y), ink in zip(free, inks, strict=False):
        c.circle((0.3 + x, 1.2 + y), 0.09, fill=tint(ink, 0.2), color=ink, width=0.6)
    for (x, y), ink in zip(pts, inks, strict=True):
        c.circle((4.95 + x, 1.45 + y), 0.09, fill=tint(ink, 0.2), color=ink, width=0.6)
    for (x, y), ink in zip(pts, inks, strict=True):
        c.circle((9.3 + 0.95 + 0.6 * x, 1.32 + 0.6 * y), 0.09, fill=tint(ink, 0.2), color=ink, width=0.6)
