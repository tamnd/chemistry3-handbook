"""F7, Chapter 12, fig:brk-five. The five d levels while two ligands go away."""

from _f7_12 import MIRROR, NAME, SIX, TURN, d_cloud, line, page, paint, plot, six, small_row

from chb.figlib import FULL, figure

E_PI = 0.25
LEVEL = {"x2": (lambda w: 3.0, "B1g", MIRROR), "z2": (lambda w: 1 + 2 * w, "A1g", MIRROR), "xy": (lambda w: 4 * E_PI, "B2g", TURN), "xz": (lambda w: (2 + 2 * w) * E_PI, "Eg", TURN)}


@figure("f7-12-five-levels-on-the-way", size=(FULL, 3.5), kind="graph",
        alt="The heights of the d levels in units of e sigma, over the weight w of the two ligands on z. At the left end w is 1.4, at the right end 0. The level x squared minus y squared stays at 3. The level z squared falls from 3.8 through 3 at w = 1 down to 1. The level xy stays at 1. The pair xz and yz falls from 1.2 through 1 at w = 1 down to one half. Under the axis are three octahedra: pressed, regular, and with the two ligands gone.")
def levels(c):
    page(c, FULL, 3.5)
    p = plot(c, (1.5, 2.85), (10.6, 8.3), (1.4, 0.0), (0, 4.2))
    c.arrow(p(1.4, 0), (1.5, 8.55), color="muted", width=0.9)
    c.label((1.5, 8.72), r"E/e_\sigma", pos="center", size="small")
    for y in range(5):
        c.segment((1.42, p(1, y)[1]), (1.5, p(1, y)[1]), color="muted", width=0.9)
        c.label((1.3, p(1, y)[1]), str(y), pos="left", gap=0, size="small")
    c.segment(p(1, 0), p(1, 3.9), color="muted", width=0.8, dash="dashed")
    for n, (f, r, color) in LEVEL.items():
        line(c, p, f, 1.4, 0.0, color=color, width=2.2 if n != "xz" else 3.4)
        y = p(0, f(0))[1] + {"z2": 0.38, "xy": -0.1}.get(n, 0)
        c.label((10.85, y), small_row(r), pos="right", gap=0, size="small", color=color)
        c.label((11.7, y), NAME[n] + (r",\; yz" if n == "xz" else ""), pos="right", gap=0, size="small")
    assert LEVEL["z2"][0](1) == LEVEL["x2"][0](1) == 3 and LEVEL["xy"][0](1) == LEVEL["xz"][0](1) == 1 and LEVEL["z2"][0](0) == 1 and LEVEL["xz"][0](0) == 0.5
    c.label((p(1, 0)[0] + 0.15, p(1, 3.35)[1]), small_row("Eg"), pos="right", gap=0, size="small", color=MIRROR)
    c.label((p(1, 0)[0] + 0.15, p(1, 1.35)[1]), small_row("T2g"), pos="right", gap=0, size="small", color=TURN)
    for w, x, far in ((1.4, 1.85, 0.8), (1, p(1, 0)[0], 1.0), (0, 10.3, None)):
        places = tuple(q for q in SIX if not q[2]) if far is None else tuple(tuple(a * (far if q[2] else 1) for a in q) for q in SIX)
        paint(six(c, (28, 20, 0.72, (x, 1.1)), places, r=0.17))
        c.label((x + (0.42 if w == 1.4 else 0), 2.45), f"w = {w:g}", pos="center", size="small")
    for x, y, n in ((6.6, 6.95, "x2"), (8.9, 5.35, "z2")):
        paint(d_cloud(c, (28, 20, 1.0, (x, y + 0.45 if n == "x2" else y + 0.75)), n, 0.5, size=None))
