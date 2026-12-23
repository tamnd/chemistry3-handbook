"""I1, Chapter 3, Section 6: the sheet of paper, the yarn over the map, and the maps of bromine."""

from _i1_03 import (ACID, BASE, FINE, MAPS, MARK, PULL, PUSH, dot, frame, height, lines, near, page, tex, trace)

from chb.figlib import FULL, figure

YARN = "#C2410C"


def squared(c, x0, y0, nx, ny, step):
    """Squared paper with squares of `step`."""
    c.polygon([(x0, y0), (x0 + nx * step, y0), (x0 + nx * step, y0 + ny * step), (x0, y0 + ny * step)], fill="#FCFDFF", width=0.9)
    for i in range(1, nx):
        c.segment((x0 + i * step, y0), (x0 + i * step, y0 + ny * step), color="#C5D5E6", width=0.4)
    for j in range(1, ny):
        c.segment((x0, y0 + j * step), (x0 + nx * step, y0 + j * step), color="#C5D5E6", width=0.4)


@figure("i1-03-lab-paper-frost", size=(0.9 * FULL, 2.95), kind="drawing",
        alt="A sheet of squared paper. On it the axis for the oxidation number, 2 cm for a unit, and the height, 2 cm for a "
            "volt. Three points are joined by two lines: chloride at -1 and -1.36 volts, chlorine at 0 and 0, hypochlorous "
            "acid at +1 and 1.63 volts. A ruler lies beside it.")
def lab_paper(c):
    page(c, 0.9 * FULL, 2.95)
    k = 0.42                                       # the sheet is drawn smaller: one square of 5 mm is 0.42 cm
    x0, y0 = 1.6, 0.25
    squared(c, x0, y0, 18, 17, k)
    u = 4 * k                                      # 2 cm on the sheet
    ox, oy = x0 + 9 * k, y0 + 8 * k

    def p(z, h):
        return ox + z * u, oy + h * u

    c.arrow((x0 + 0.3, oy), (x0 + 18 * k - 0.15, oy), width=1.1)
    c.arrow((ox, y0 + 0.2), (ox, y0 + 17 * k - 0.1), width=1.1)
    for z in (-1, 1):
        c.segment((p(z, 0)[0], oy - 0.09), (p(z, 0)[0], oy + 0.09), width=1.0)
        c.label((p(z, 0)[0], oy - 0.06), "-1" if z < 0 else "+1", pos="below left" if z < 0 else "below right", gap=2, size=FINE)
    for h in (-1, 1, 2):
        c.segment((ox - 0.09, p(0, h)[1]), (ox + 0.09, p(0, h)[1]), width=1.0)
        c.label((ox + 0.06, p(0, h)[1]), f"{h}", pos="right" if h != 1 else "right", gap=3, size=FINE)
    pts = [(z, h) for z, _, h in MAPS["Cl", "acid"] if z <= 1]
    c.path([p(*q) for q in pts], color=PULL, width=1.8)
    for (z, h), s, v, pos in zip(pts, ("Cl-", "Cl2", "HClO"), (-1.36, 0, 1.63), ("below", "above left", "above"), strict=True):
        near(h, v, 2)
        c.point(p(z, h), r=3.0, color=PULL)
        c.label(p(z, h), tex(s) + (rf"\ \ {v:.2f}" if v else ""), pos=pos, gap=5, size=FINE, halo=True)
    c.label((ox - 0.12, y0 + 17 * k - 0.35), r"h", pos="left", gap=2)
    c.label((x0 + 18 * k - 0.35, oy + 0.1), r"z", pos="above", gap=2)
    a, b = p(-1, 0)[0], p(0, 0)[0]
    y = y0 + 15.5 * k
    c.arrow((a, y), (b, y), width=0.9)
    c.arrow((b, y), (a, y), width=0.9)
    c.text(((a + b) / 2, y), "2 cm", size=FINE, pos="above", gap=2)
    r = x0 + 18 * k + 0.5
    c.polygon([(r, 0.6), (r + 0.85, 0.6), (r + 0.85, 6.9), (r, 6.9)], fill="#F4E3B5", width=1.0)
    for i in range(0, 15):
        c.segment((r, 0.7 + i * k), (r + (0.38 if i % 2 == 0 else 0.22), 0.7 + i * k), width=0.6)
        if i % 4 == 0:
            c.label((r + 0.58, 0.7 + i * k + (0.12 if i == 0 else 0)), str(i // 2), pos="center", size=FINE)
    lines(c, 0.05, 6.9, ("squared", "paper"), 0.45)


@figure("i1-03-lab-thread-test", size=(0.95 * FULL, 2.6), panels=2, kind="drawing",
        alt="Two maps with a piece of yarn from the left point to the right one. Left, chlorine in acid: the middle point lies "
            "0.14 volts below the yarn, a valley. Right, chlorine in base: the middle point lies 0.47 volts above it, a hill.")
def lab_thread(left, right):
    for c, medium, name, gap, words in ((left, "acid", "HClO", -0.14, "below the yarn"), (right, "base", "ClO-", 0.47, "above the yarn")):
        c.view(0, 6.2, 0, 6.6)
        f = frame(c, (1.0, 0.95, 5.5, 5.9), (-1.35, 1.45), (-1.8, 2.2), range(-1, 3), (-1, 0, 1))
        a, b = height("Cl", medium, -1), height("Cl", medium, 1)
        near(-(a + b) / 2, gap, 2)
        trace(f, [(-1, a), (0, 0), (1, b)])
        d = 0.14
        p, q = f(-1 - d, a - d * (b - a) / 2), f(1 + d, b + d * (b - a) / 2)
        c.segment(p, q, color=YARN, width=2.6)
        for z, h in ((-1, a), (1, b)):
            dot(f, z, h)
        kind = "valley" if gap < 0 else "hill"
        dot(f, 0, 0, tex("Cl2"), "below right" if gap < 0 else "above left", kind)
        c.label(f(-1, a), tex("Cl-"), pos="above left" if gap < 0 else "above", gap=5, size=FINE)
        c.label(f(1, b), tex(name), pos="above left" if gap < 0 else "above", gap=6, size=FINE)
        if gap > 0:
            c.arrow(f(0, -0.04), f(0, (a + b) / 2 + 0.05), color=PUSH, width=1.6)
            c.label(f(0, (a + b) / 4), "0.47", pos="right", gap=4, size=FINE, color=PUSH)
        else:
            c.label(f(-0.02, 0.32), "0.14", pos="left", gap=3, size=FINE, color=MARK)
        c.caption = words


@figure("i1-03-data-bromine", size=(0.9 * FULL, 2.7), kind="graph",
        alt="Two maps of bromine with the points at -1, 0 and +1. Bromide stands at -1.077 volts in both. In acid HBrO stands at "
            "1.604, and bromine lies below the straight line. In base BrO- stands at 0.456, and bromine lies above it.")
def data_bromine(c):
    page(c, 0.9 * FULL, 2.7)
    f = frame(c, (1.3, 0.95, 9.0, 6.3), (-1.35, 1.35), (-1.5, 2.1), (-1, 0, 1, 2), (-1, 0, 1))
    a = height("Br", "acid", -1)
    near(a, -1.077)
    for medium, colour, dash, name, v, side in (("acid", ACID, "solid", "HBrO", 1.604, "above left"), ("base", BASE, "dashed", "BrO-", 0.456, "above")):
        b = height("Br", medium, 1)
        c.path([f(-1, a), f(1, b)], color="muted", width=0.9)
        trace(f, [(-1, a), (0, 0), (1, b)], color=colour, dash=dash, width=2.0)
        c.point(f(1, b), r=3.0, color=colour)
        c.label(f(1, b), tex(name) + r"\ \ " + near(b, v), pos=side, gap=5, size=FINE, color=colour)
    c.point(f(-1, a), r=3.0, color="ink")
    c.point(f(0, 0), r=3.0, color="ink")
    c.label(f(-1, a), tex("Br-") + r"\ \ {-1.077}", pos="below right", gap=4, size=FINE)
    c.label(f(0, 0), tex("Br2"), pos="above left", gap=4, size=FINE)
    c.segment((9.5, 4.9), (10.3, 4.9), color=ACID, width=2.0)
    c.text((10.45, 4.9), "pH 0", size=FINE, pos="right", gap=0)
    c.segment((9.5, 4.2), (10.3, 4.2), color=BASE, width=2.0, dash="dashed")
    c.text((10.45, 4.2), "pH 14", size=FINE, pos="right", gap=0)
