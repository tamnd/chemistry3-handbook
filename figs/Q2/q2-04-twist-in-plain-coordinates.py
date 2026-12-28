"""Q2, Chapter 4, fig:min-twist-plain. A twist of the methyl group of ethanol by 60 degrees, and the straight way of its hydrogen atoms."""
from _q2_04 import BAD, FULL, HYBRID, STRUT, ball, figure, lines, math, np, page, structure


@figure("q2-04-twist-in-plain-coordinates", size=(FULL, 2.9), kind="drawing",
        alt="Ethanol, seen along its C-C bond. The three hydrogen atoms of the methyl group stand on a circle. Blue arcs lead them round by 60 degrees, and straight red arrows cut across inside the circle. On the right the bond in the middle of the way: 110 pm on the arc, and 97 pm on the straight way.")
def drawing(c):
    from chb.figlib.models import mo
    page(c, FULL, 2.9)
    xyz = 100 * np.array(mo.solid(structure("structures/ethanol.yaml"))[1], float)
    a = xyz[0] - xyz[1]
    a /= np.linalg.norm(a)
    hs = xyz[3:6] - xyz[0]
    assert all(abs(np.linalg.norm(h) - 109) < 2 for h in hs)
    u = hs[0] - (hs[0] @ a) * a
    u /= np.linalg.norm(u)
    v = np.cross(a, u)
    flat = np.array([[h @ u, h @ v] for h in hs])
    r, along = float(np.linalg.norm(flat[0])), float(hs[0] @ a)
    at, k = np.array([3.9, 3.95]), 0.0255
    c.arc(at, k * r, 0, 360, color="light", width=1.0)
    for x, y in flat:
        w = math.atan2(y, x)
        p = at + k * r * np.array([math.cos(w), math.sin(w)])
        q = at + k * r * np.array([math.cos(w + math.pi / 3), math.sin(w + math.pi / 3)])
        c.segment(at, p, color="ink", width=1.8)
        arc = [at + k * r * np.array([math.cos(w + s), math.sin(w + s)]) for s in np.linspace(0.13, math.pi / 3 - 0.04, 24)]
        c.path(arc, color=HYBRID, width=1.8, arrow="->")
        d = (q - p) / np.linalg.norm(q - p)
        c.arrow(p + 0.27 * d, q, color=BAD, width=1.8)
        ball(c, p, "H", 0.27)
    ball(c, at, "C", 0.4)
    lines(c, 3.9, 0.55, "along the $\\mathrm{C{-}C}$ bond, 60° of twist", color="muted")
    half = math.hypot(along, r * math.cos(math.pi / 6))
    full = math.hypot(along, r)
    assert abs(full - 109.5) < 0.1 and abs(half - 96.8) < 0.1
    x = 7.4
    c.segment((x, 5.9), (x + 0.7, 5.9), color=HYBRID, width=2.0)
    lines(c, x + 0.95, 5.9, "twist: one number changes,", "the bond keeps its length", pos="right")
    c.segment((x, 4.5), (x + 0.7, 4.5), color=BAD, width=2.0)
    lines(c, x + 0.95, 4.5, "$x$, $y$ and $z$: nine numbers", "change, the way is straight", pos="right")
    lines(c, x + 0.95, 3.1, "bond $\\mathrm{C{-}H}$ half way:", pos="right")
    lines(c, x + 0.95, 2.6, f"{full:.0f} pm on the arc", pos="right", color=HYBRID)
    lines(c, x + 0.95, 2.1, f"{half:.0f} pm on the straight way", pos="right", color=BAD)
