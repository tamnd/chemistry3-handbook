"""M3, Chapter 7, Section 4 and the paper lab: the cell from three sides, two valleys, blocks of one direction, loops, the temperature of the change."""

from _loop import branch
from _m3_07 import *

BA, TI, OX = "#8FC48F", "#E2E8F0", "#C30503"
A_, C_, OUT = 399.98, 401.80, 13.7                     # pm, record 2100858
WAY = {"U": (0, 1, "#1D4ED8"), "D": (0, -1, "#B45309"), "L": (-1, 0, "#15803D"), "R": (1, 0, "#7C3AED")}
FRESH = ("UUUUUDDD", "UUUDDDDD", "UUULDDDD", "ULLLLLRR", "LLLLLRRR", "LLLDRRRR", "UUUDDRRR", "UUUDDDRR")
FIELD = ("UUUUUUUU", "UUUUUUUU", "UUUUUUUU", "UUUUUUUU", "UUUUUUUR", "UUUUUURR", "UUUUUUUU", "UUUUUUUU")
AFTER = ("UUUUUUUU", "UUUUUUDU", "UUUUUDDU", "UUUUUUUU", "ULUUUUUR", "LLUUUURR", "UUUUUUUR", "UUUUUUUU")
for way in "UD", "LR":
    assert sum(r.count(way[0]) for r in FRESH) == sum(r.count(way[1]) for r in FRESH)


def ball(c, p, r, colour, layer=MARK, dash="solid"):
    c.circle(p, r, fill=colour, color=LINE, width=0.9, layer=layer, dash=dash)


@figure("m3-07-shifted-ion-three-views", size=(FULL, 2.4), aspect="auto", kind="crystal",
        alt="The cell of barium titanate three times: from the front, from above and in space. Barium sits at the corners, oxide in the middle of the faces. From the front, titanium lies above the middle, "
            "187 picometres from the upper oxide ion and 215 from the lower one. From above it lies in the middle.")
def cell(c):
    page(c, FULL, 2.4)
    s = 2.7 / 400
    y0 = 2.0
    for x0, up, title in ((0.65, C_, "from the front"), (4.85, A_, "from above")):
        w, h = A_ * s, up * s
        rect(c, x0, y0, x0 + w, y0 + h, colour=GREY, width=0.9)
        for p in ((x0, y0), (x0 + w, y0), (x0, y0 + h), (x0 + w, y0 + h)):
            ball(c, p, 0.3, BA)
        for p in ((x0 + w / 2, y0), (x0 + w / 2, y0 + h), (x0, y0 + h / 2), (x0 + w, y0 + h / 2)):
            ball(c, p, 0.24, OX)
        mid = (x0 + w / 2, y0 + h / 2)
        front = up == C_
        ti = (mid[0], mid[1] + (4 * OUT * s if front else 0))
        ball(c, ti, 0.19, TI, LABEL)
        c.circle(mid, 0.27, color=OX, width=1.1, dash="dashed", layer=LABEL)
        words(c, x0 + w / 2, 5.6, title)
        if front:
            c.segment((x0 + w / 2 + 0.45, ti[1]), (x0 + w / 2 + 0.45, y0 + h), color=LINE, width=0.8)
            c.segment((x0 + w / 2 + 0.45, ti[1]), (x0 + w / 2 + 0.45, y0), color=LINE, width=0.8)
            c.segment((x0 + w / 2 + 0.36, ti[1]), (x0 + w / 2 + 0.54, ti[1]), color=LINE, width=0.8)
            for y in (y0, y0 + h):
                c.segment((x0 + w / 2 + 0.36, y), (x0 + w / 2 + 0.54, y), color=LINE, width=0.8)
            words(c, x0 + w / 2 + 0.55, (ti[1] + y0 + h) / 2, "187", pos="right", gap=0)
            words(c, x0 + w / 2 + 0.55, (ti[1] + y0) / 2, "215", pos="right", gap=0)
            words(c, x0 + w / 2, 1.28, "distances in pm")
        else:
            words(c, x0 + w / 2, 1.28, "no shift to be seen")
    s = 2.3 / 400
    ox, oy = 9.0, 1.95

    def at(x, y, z):
        """x to the right, y away from the reader, z up, in parts of the cell; z of titanium is in the text above."""
        return ox + A_ * s * (x + 0.42 * y), oy + C_ * s * z + A_ * s * 0.3 * y

    for y in (1, 0):
        c.path([at(0, y, 0), at(1, y, 0), at(1, y, 1), at(0, y, 1)], closed=True, color=GREY if not y else "muted", width=0.9, layer=BACK if y else MAIN)
    for x, z in ((0, 0), (1, 0), (0, 1), (1, 1)):
        c.segment(at(x, 0, z), at(x, 1, z), color="muted", width=0.9, layer=BACK)
    put = [(at(x, y, z), 0.26, BA, y) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    put += [(at(*p), 0.21, OX, p[1]) for p in ((0.5, 1, 0.5), (0, 0.5, 0.5), (1, 0.5, 0.5), (0.5, 0.5, 0), (0.5, 0.5, 1), (0.5, 0, 0.5))]
    ti = at(0.5, 0.5, 0.5 + 4 * OUT / C_)
    put.append((ti, 0.17, TI, 0.45))
    for p, r, col, y in sorted(put, key=lambda q: -q[3]):
        if p == at(0.5, 0, 0.5):
            c.circle(p, r, color=OX, width=1.1, dash="dashed", layer=LABEL)
        else:
            ball(c, p, r, col)
    words(c, 10.6, 5.6, "in space")
    x = 0.65
    for col, r, w, dx in ((BA, 0.2, "barium 2+", 2.5), (TI, 0.16, "titanium 4+", 2.7), (OX, 0.18, "oxide 2−", 2.2)):
        ball(c, (x, 0.5), r, col)
        words(c, x + 0.3, 0.5, w, pos="right", gap=0)
        x += dx
    c.circle((x, 0.5), 0.2, color=OX, width=1.1, dash="dashed", layer=LABEL)
    words(c, x + 0.3, 0.5, "oxide in front of titanium, left open", pos="right", gap=0)


@figure("m3-07-two-valleys", size=(FULL, 2.6), aspect="auto", kind="energy-profile",
        alt="Energy against the place of the titanium ion in three pictures. Cool and at rest there are two equal valleys with a hill between them. In a field the right valley is deeper and the left one shallow. "
            "Warm, there is one valley in the middle.")
def valleys(c):
    page(c, FULL, 2.6)
    for i, (w, f, place, lo) in enumerate((("cool, at rest", lambda u: -2 * u * u + u**4, (-1, 1), 0), ("cool, in a field", lambda u: -2 * u * u + u**4 - 0.7 * u, (1.08,), 0),
                                         ("warm", lambda u: 1.3 * u * u + 0.35 * u**4 - 1.6, (0,), 0))):
        x0 = 0.75 + 4.35 * i
        at = plot(c, (x0, 1.35, x0 + 3.35, 5.05), (-1.65, 1.65), (-2.0, 1.4), (), (), "place of titanium", "energy" if i == 0 else "")
        lim = 1.58 if i == 0 else 1.6
        us = [-lim + 2 * lim * k / 200 for k in range(201)]
        pts = [at(u, f(u)) for u in us if f(u) <= 1.45]
        c.path(pts, color=SOLID, width=2.0)
        x, _ = at(0, -2)
        c.path([(x, 1.35), (x, 5.0)], color="muted", width=0.7, dash="dashed", layer=BACK)
        words(c, x, 1.03, "middle")
        for k, u in enumerate(place):
            p = at(u, f(u))
            c.circle((p[0], p[1] + 0.21), 0.17, fill=TI if k == len(place) - 1 else "#ffffff", color=LINE, width=1.0, dash="solid" if k == len(place) - 1 else "dashed", layer=MARK)
        words(c, x, 6.15, w)
        if i == 1:
            arrow(c, x - 0.6, 5.55, x + 0.6, 5.55, LINE, 1.8)
    says(c, 13.35, 0.14, "model")


def domains(c, x, y, rows, d=0.44):
    """The board of rows with its upper left corner at (x, y)."""
    for j, row in enumerate(rows):
        for i, w in enumerate(row):
            dx, dy, col = WAY[w]
            a, b = x + i * d, y - j * d
            c.path([(a, b), (a + d, b), (a + d, b - d), (a, b - d)], closed=True, color=None, width=0, fill=tint(col, 0.78), layer=FILL)
            m = (a + d / 2, b - d / 2)
            c.path([(m[0] - 0.13 * dx, m[1] - 0.13 * dy), (m[0] + 0.15 * dx, m[1] + 0.15 * dy)], arrow="->", color=col, width=1.0, layer=MARK)
            if i + 1 < len(row) and row[i + 1] != w:
                c.segment((a + d, b), (a + d, b - d), color=LINE, width=1.3, layer=MAIN)
            if j + 1 < len(rows) and rows[j + 1][i] != w:
                c.segment((a, b - d), (a + d, b - d), color=LINE, width=1.3, layer=MAIN)
    n, m = len(rows[0]), len(rows)
    rect(c, x, y - m * d, x + n * d, y, colour=LINE, width=1.3)


@figure("m3-07-blocks-of-one-direction", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A square of small arrows three times. Fresh from the oven there are blocks that point up, down, left and right, and as many arrows point up as down. In a strong field that points up nearly all arrows point up. "
            "After the field is gone most of them still point up, and a few small blocks point elsewhere.")
def blocks(c):
    page(c, FULL, 2.2)
    for i, (rows, a, b) in enumerate(((FRESH, "fresh from the oven", "together: nothing"), (FIELD, "in a strong field", "together: nearly all up"), (AFTER, "the field is gone", "together: most of it stays"))):
        x = 0.55 + 4.4 * i
        domains(c, x, 4.75, rows)
        words(c, x + 1.76, 5.15, a)
        words(c, x + 1.76, 0.8, b)
    arrow(c, 8.78, 2.2, 8.78, 3.8, LINE, 2.6)
    says(c, 13.35, 0.2, "drawn")


def loop(c, box_, labels=True):
    x0, y0, x1, y1 = box_
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2

    def at(u, v):
        return xm + u * (x1 - x0) / 6.2, ym + v * (y1 - y0) / 2.6
    c.path([(x0 - 0.1, ym), (x1 + 0.25, ym)], arrow="->", width=1.0, color=LINE)
    c.path([(xm, y0 - 0.05), (xm, y1 + 0.25)], arrow="->", width=1.0, color=LINE)
    for sd in (1, -1):
        c.path([at(-3 + 6 * k / 300, branch(-3 + 6 * k / 300, sd)) for k in range(301)], color=SOLID, width=2.2)
        # the direction of the way
        for u in ((-0.86, -1.12) if sd > 0 else (0.86, 1.12)), ((1.9, 1.6) if sd > 0 else (-1.9, -1.6)):
            c.path([at(u[0], branch(u[0], sd)), at(u[1], branch(u[1], sd))], arrow="->", color=SOLID, width=2.2, layer=MARK)
    return at


@figure("m3-07-loop-of-a-ferroelectric", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A closed loop of polarization against field. On the way down from a strong field the polarization at zero field is still large; it reaches zero at a field the other way. The way up is the same turned round. "
            "At both ends the loop is flat.")
def loops(c):
    page(c, FULL, 3.0)
    at = loop(c, (1.3, 0.75, 12.1, 6.7))
    words(c, 12.5, at(0, 0)[1] - 0.32, "field", pos="left", gap=0)
    words(c, at(0, 0)[0] + 0.2, 7.05, "polarization", pos="right", gap=0)
    for u, sd, w, dx, dy, pos in ((0, 1, ["what stays", "at zero field"], 0.25, -0.62, "right"), (0, -1, ["what stays", "at zero field"], -0.25, 0.62, "left")):
        p = at(u, branch(u, sd))
        dot(c, *p, LINE, 0.11)
        words(c, p[0] + dx, p[1] + dy, w, pos=pos, gap=0)
    p, q = at(-1, 0), at(1, 0)
    for r in (p, q):
        dot(c, *r, CRACK, 0.11)
    words(c, p[0] - 0.35, p[1] + 0.62, ["the field that", "makes it forget"], pos="left", gap=0)
    words(c, q[0] + 0.35, q[1] - 0.62, ["the field that", "makes it forget"], pos="right", gap=0)
    e = at(3, branch(3, 1))
    words(c, e[0], e[1] + 0.35, ["nearly all point along the field"], pos="left", gap=0)
    e = at(-3, branch(-3, 1))
    words(c, e[0], e[1] - 0.35, ["nearly all point the other way"], pos="right", gap=0)
    says(c, 13.35, 0.2, "drawn")


@figure("m3-07-check-read-the-loop", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="A loop of polarization against field with five points. A: zero field, above. B: no polarization, field to the left. C: the lower left end. D: zero field, below. E: no polarization, field to the right.")
def readit(c):
    page(c, FULL, 2.5)
    at = loop(c, (1.6, 0.45, 11.6, 5.75))
    words(c, 12.0, at(0, 0)[1] - 0.32, "field", pos="left", gap=0)
    words(c, at(0, 0)[0] + 0.2, 6.05, "polarization", pos="right", gap=0)
    for name, u, v, dx, dy in (("A", 0, branch(0, 1), 0.28, 0.32), ("B", -1, 0, -0.32, 0.3), ("C", -3, branch(-3, 1), -0.1, 0.36), ("D", 0, branch(0, -1), -0.28, -0.32), ("E", 1, 0, 0.32, -0.3)):
        p = at(u, v)
        dot(c, *p, LINE, 0.11)
        words(c, p[0] + dx, p[1] + dy, name, gap=0)
    says(c, 13.35, 0.2, "drawn")


@figure("m3-07-too-warm-to-choose", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A model of the permittivity against temperature from 20 to 220 degrees Celsius. It rises to a sharp peak at 120 degrees and falls on the other side. Below the peak a small picture shows two valleys, above it one valley.")
def warm(c):
    page(c, FULL, 2.7)
    at = plot(c, (1.2, 1.35, 12.6, 5.9), (20, 220), (0, 1.05), (20, 60, 100, 120, 160, 200), (0, 0.5, 1), "temperature, °C", "permittivity, our units")

    def f(t):
        x = t - 120
        return 1 / (1 + (abs(x) * (2 if x < 0 else 1)) / 6)      # two valleys: twice as stiff as one, at the same distance from the change
    line(c, at, [(20 + k / 4, f(20 + k / 4)) for k in range(801)], SOLID, 2.2)
    p, q = at(120, 0), at(120, 1.05)
    c.path([p, (q[0], q[1] + 0.2)], color=CRACK, width=0.9, dash="dashed")
    for x, y, g, w in ((3.3, 3.6, lambda u: -2 * u * u + u**4, "it chooses a side"), (10.7, 3.6, lambda u: 1.3 * u * u - 1, "the middle is best")):
        c.path([(x + 0.75 * u, y + 0.55 * g(u)) for u in [-1.5 + 3 * k / 60 for k in range(61)] if g(u) <= 1.0], color=PULL, width=1.8)
        words(c, x, y + 0.95, w)
        u = 1 if x < 5 else 0
        c.circle((x + 0.75 * u, y + 0.55 * g(u) + 0.17), 0.13, fill=TI, color=LINE, width=0.9, layer=MARK)
    says(c, 13.35, 0.25, "model")


@figure("m3-07-lab-sixteen-squares", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Two boards of four by four squares. The left one is numbered row by row from 1 to 16. In the right one arrows point up and down in turn, so that no two neighbours agree.")
def board(c):
    page(c, FULL, 2.2)
    d = 1.05
    for x0, kind in ((1.2, 0), (8.0, 1)):
        for j in range(4):
            for i in range(4):
                x, y = x0 + i * d, 4.95 - j * d
                rect(c, x, y - d, x + d, y, colour=LINE, width=1.1, fill="#ffffff", layer=FILL)
                if kind == 0:
                    words(c, x + d / 2, y - d / 2, str(4 * j + i + 1), gap=0)
                else:
                    sg = 1 if (i + j) % 2 == 0 else -1
                    arrow(c, x + d / 2, y - d / 2 - 0.3 * sg, x + d / 2, y - d / 2 + 0.33 * sg, WAY["U" if sg > 0 else "D"][2], 2.2)
        words(c, x0 + 2 * d, 0.38, "the numbers of the squares" if kind == 0 else "the start: 0 of 24 pairs agree")
