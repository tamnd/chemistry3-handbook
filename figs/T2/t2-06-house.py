"""T2, Chapter 6, the pictures of the first section: the house, the gauges, the purses and the line of the pressure."""

from _t2_06 import (AMBER, BACK, BLUE, FULL, G, GREY, HEAT, RHO, ROSE, STILL, dot, flux, gauge, grains, graph, heap, math, page, person, pipe, pump, rect, says, tint,
                    tube, valve, words)

from chb.figlib import figure

STEP = RHO * G * 3 / 1e5                                               # bar for a floor of 3 m
RUB = pipe(3.0e-4, 0.015, 3)[3] / 1e5                                  # friction of 3 m of the pipe
FAST = RHO * pipe(3.0e-4, 0.015, 3)[0] ** 2 / 2 / 1e5
SHUT = [5.0 - STEP * k for k in range(11)]
OPEN = [5.0] + [5.0 - (STEP + RUB) * k - FAST for k in range(1, 11)]
assert round(SHUT[10], 2) == 2.06 and round(OPEN[10], 2) == 1.35


@figure("t2-06-opening-tenth-floor", size=(FULL, 3.6), kind="story",
        alt="A house with a cellar and ten floors, cut open. One pipe goes up through all floors, and each floor has a pressure gauge with two "
            "needles. With all taps closed the pressure falls from 5.00 bar in the cellar to 2.06 on the tenth floor. When a person on the "
            "tenth floor opens a tap, it is 1.35 there, and all gauges above the cellar fall.")
def opening(c):
    page(c, FULL, 3.6)
    h, y0, x0, x1 = 0.70, 0.45, 1.5, 8.3
    for k in range(11):
        y = y0 + h * k
        rect(c, x0, y, x1, y + h, colour=GREY, fill=STILL if k == 0 else AMBER, k=0.80 if k == 0 else 0.93, width=0.7, layer=BACK)
        words(c, x0 - 0.15, y + h / 2 + (0.1 if k == 0 else 0), "cellar" if k == 0 else str(k), pos="left")
        gauge(c, 4.5, y + h / 2, 0.29, OPEN[k] / 6, SHUT[k] / 6 if k else None)
        c.segment((3.4, y + h / 2), (4.21, y + h / 2), color=BLUE, width=1.4)
        words(c, 9.9, y + h / 2, f"{SHUT[k]:.2f}")
        words(c, 12.0, y + h / 2, f"{OPEN[k]:.2f}", colour=ROSE)
        if 0 < k < 10:
            rect(c, 6.9, y + 0.16, 7.5, y + 0.54, colour=GREY, fill=BLUE, k=0.88, width=0.6)
    top = y0 + 11 * h
    c.path([(x0 - 0.3, top), (4.9, top + 0.75), (x1 + 0.3, top)], color="ink", width=1.6)
    c.path([(x0, y0), (x0, top), (x1, top), (x1, y0)], color="ink", width=1.4)
    c.path([(x0 - 1.2, y0 + 0.13), (3.4, y0 + 0.13), (3.4, top - 0.15), (6.5, top - 0.15), (6.5, top - 0.24)], color=BLUE, width=3.0)
    for j in (-1, 0, 1):
        c.segment((6.5 + 0.05 * j, top - 0.24), (6.5 + 0.11 * j, top - 0.62), color=BLUE, width=0.6, dash="dashed")
    person(c, 6.95, top - h + 0.02, 0.55)
    words(c, 9.9, top + 0.55, ["all taps", "closed"])
    words(c, 12.0, top + 0.55, ["a tap open", "on floor 10"], colour=ROSE)
    says(c, 13.2, 0.18, "computed in bar above the air outside")


@figure("t2-06-three-views-pipe", size=(FULL, 2.95), kind="three-views",
        alt="Three panels. What you see: a pipe under a sink. What the water does: eddies carry lumps of water to the rough wall. What the "
            "gauge says: a pressure that falls in a straight line along the way.")
def views(c):
    page(c, FULL, 2.95)
    for x, name in ((2.2, "what you see"), (6.75, "what the water does"), (11.2, "what the gauges say")):
        words(c, x, 7.0, name)
    # a pipe with a tap over a glass
    c.path([(0.5, 5.3), (2.9, 5.3), (2.9, 4.6)], color=GREY, width=9)
    c.path([(0.5, 5.3), (2.9, 5.3), (2.9, 4.6)], color=tint(GREY, 0.6), width=6)
    c.segment((2.0, 5.45), (2.0, 5.9), color=GREY, width=2.4)
    c.segment((1.6, 5.9), (2.4, 5.9), color=GREY, width=3.0)
    c.segment((2.9, 4.5), (2.9, 1.9), color=BLUE, width=3.4)
    rect(c, 2.35, 1.3, 3.45, 2.3, colour=None, fill=BLUE, k=0.75, width=0, layer=BACK)
    c.path([(2.3, 3.0), (2.35, 1.3), (3.45, 1.3), (3.5, 3.0)], color="ink", width=1.2)
    words(c, 2.2, 0.75, "water runs out")
    # lumps of water between the walls
    rect(c, 4.75, 1.3, 8.75, 5.8, colour=None, fill=BLUE, k=0.90, width=0, layer=BACK)
    for y, s in ((1.3, 1), (5.8, -1)):
        pts = [(4.75, y)] + [(4.75 + 0.2 * k, y + s * (0.20 if k % 2 else 0.05)) for k in range(21)] + [(8.75, y)]
        c.path([(4.75, y - s * 0.3), *pts, (8.75, y - s * 0.3)], closed=True, color=STILL, width=0.8, fill=tint(STILL, 0.75))
    for x, y, r, s in ((5.45, 2.2, 0.45, 1), (6.75, 2.15, 0.35, 1), (8.0, 2.35, 0.5, 1), (5.7, 4.85, 0.5, -1), (7.1, 4.95, 0.35, -1), (8.15, 4.8, 0.45, -1), (6.4, 3.0, 0.3, 1)):
        pts = [(x + r * (0.25 + 0.75 * k / 50) * math.cos(s * k / 50 * 3.4 * math.pi), y + r * (0.25 + 0.75 * k / 50) * math.sin(s * k / 50 * 3.4 * math.pi)) for k in range(51)]
        c.path(pts, color=BLUE, width=1.1, arrow="->")
    c.arrow((5.0, 3.65), (8.5, 3.65), color="ink", width=2.0)
    words(c, 6.75, 0.55, "eddies at the wall")
    g = graph(c, (10.0, 1.3, 12.7, 5.8), (0, 1), (0, 1.15), [], [], "way", "pressure", low=0.55)
    c.path([g(0, 1), g(1, 0.3)], color=ROSE, width=2.0)
    for s in (0, 0.33, 0.67, 1):
        dot(c, *g(s, 1 - 0.7 * s), 0.09, ROSE)


@figure("t2-06-look-here-first", size=(FULL, 2.7), kind="drawing",
        alt="One level pipe with a gauge before and a gauge after a box with a question mark. The second needle stands lower. Below it three "
            "things that can stand in the box: a pump, a filter of sand, and a floating bed.")
def look(c):
    page(c, FULL, 2.7)
    tube(c, 0.8, 5.4, 4.2, 0.6)
    tube(c, 8.0, 12.6, 4.2, 0.6)
    rect(c, 5.4, 3.55, 8.0, 4.85, colour="ink", fill=AMBER, k=0.85, width=1.4)
    words(c, 6.7, 4.2, "what is here?")
    gauge(c, 3.3, 5.75, 0.62, 0.8, stem=0.65)
    gauge(c, 10.1, 5.75, 0.62, 0.35, stem=0.65)
    c.arrow((1.1, 4.2), (2.5, 4.2), color="ink", width=1.8)
    c.arrow((11.0, 4.2), (12.4, 4.2), color="ink", width=1.8)
    words(c, 6.7, 5.9, ["the difference", "is the price of the way"], colour=ROSE)
    c.arrow((4.6, 5.9), (4.05, 5.85), color=ROSE, width=0.9)
    c.arrow((8.8, 5.9), (9.35, 5.85), color=ROSE, width=0.9)
    words(c, 0.6, 1.6, ["the same", "picture", "with:"], pos="right")

    for x, name in ((4.1, "a pump"), (7.5, "a filter"), (10.9, "a floating bed")):
        tube(c, x - 1.35, x + 1.35, 1.65, 0.36) if name == "a pump" else None
        words(c, x, 0.35, name)
    pump(c, 4.1, 1.65, 0.5)
    for x, loose, top in ((7.5, 1.0, 1.95), (10.9, 1.45, 2.5)):
        rect(c, x - 0.6, 0.8, x + 0.6, 2.75, colour=None, fill=BLUE, k=0.88, width=0, layer=BACK)
        for s in (-1, 1):
            c.segment((x + s * 0.6, 0.8), (x + s * 0.6, 2.75), color="ink", width=1.2)
        c.segment((x - 0.6, 1.0), (x + 0.6, 1.0), color=GREY, width=1.4, dash="dashed")
        grains(c, heap(x - 0.58, 1.02, x + 0.58, top, 0.11, 3, loose, 0.0 if loose == 1 else 0.5), k=0.5)
    c.arrow((8.5, 2.7), (8.5, 1.1), color=BLUE, width=1.3)
    c.arrow((11.9, 1.1), (11.9, 2.7), color=BLUE, width=1.3)


@figure("t2-06-needles-along-a-pipe", size=(FULL, 3.0), kind="apparatus",
        alt="A level pipe of 100 metres with five gauges, drawn twice. Above, the tap is closed, and all five show 3.0 bar. Below, the tap is "
            "open, and they show 3.0, 2.5, 2.0, 1.5 and 1.0 bar.")
def needles(c):
    page(c, FULL, 3.0)
    for y, name, p, col in ((4.55, "tap closed", [3.0] * 5, GREY), (0.95, "tap open", [3.0, 2.5, 2.0, 1.5, 1.0], ROSE)):
        tube(c, 1.7, 12.0, y, 0.42)
        words(c, 0.9, y + 1.35, name.split(), colour="ink")
        for k, v in enumerate(p):
            x = 2.4 + 2.2 * k
            gauge(c, x, y + 1.18, 0.55, v / 4, stem=0.42, colour=ROSE)
            words(c, x, y + 2.05, f"{v:.1f} bar", colour=ROSE)
            if y < 2:
                words(c, x, 0.35, f"{25 * k} m")
        valve(c, 12.0, y, 0.3)
    c.arrow((0.5, 0.95), (1.6, 0.95), color="ink", width=1.6)
    for j in (0, 1, 2):
        c.arrow((12.4, 0.95 + 0.05 * (1 - j)), (13.1, 0.95 + 0.35 * (1 - j) - 0.1), color=BLUE, width=1.0)


@figure("t2-06-three-purses", size=(FULL, 2.8), kind="drawing",
        alt="Three purses in a row: pressure, height and speed, with arrows both ways between them. An arrow from a pump goes into the first "
            "one. A wavy arrow leaves below: friction, which becomes warmth and does not come back.")
def purses(c):
    page(c, FULL, 2.8)
    xs = (4.0, 7.4, 10.8)
    for x, name, sign in zip(xs, ("pressure", "height", "speed"), (r"$p/\rho g$", "$z$", r"$\bar u^2/2g$")):
        pts = [(x - 0.45, 5.6), (x - 0.35, 5.25), (x - 1.05, 4.4), (x - 1.0, 3.55), (x - 0.6, 3.25), (x + 0.6, 3.25), (x + 1.0, 3.55), (x + 1.05, 4.4), (x + 0.35, 5.25),
               (x + 0.45, 5.6)]
        c.path(pts, closed=True, color=AMBER, width=1.4, fill=tint(AMBER, 0.82), smooth=False)
        c.segment((x - 0.42, 5.25), (x + 0.42, 5.25), color=AMBER, width=2.2)
        words(c, x, 4.35, name)
        words(c, x, 3.72, sign)
    for a, b in ((xs[0], xs[1]), (xs[1], xs[2])):
        c.arrow((a + 1.2, 4.55), (b - 1.2, 4.55), color="ink", width=1.4)
        c.arrow((b - 1.2, 4.0), (a + 1.2, 4.0), color="ink", width=1.4)
    words(c, 7.4, 6.35, "you can change one into the other, and back")
    words(c, 1.0, 5.15, ["a pump", "puts in"], colour=BLUE)
    c.arrow((0.5, 4.3), (2.75, 4.3), color=BLUE, width=2.4)
    rect(c, 2.8, 2.05, 12.0, 2.35, colour=STILL, fill=STILL, k=0.75, width=0.9)
    for x in xs:
        c.arrow((x, 3.15), (x, 2.42), color=STILL, width=1.3)
    for x in (6.6, 7.4, 8.2):
        flux(c, (x, 1.98), (x, 0.75), "heat", width=1.5)
    words(c, 5.9, 1.3, ["friction", "takes out"], pos="left", colour=STILL)
    words(c, 8.9, 1.3, ["warmth:", "it does not come back"], pos="right", colour=HEAT)


@figure("t2-06-line-of-pressure", size=(FULL, 3.2), kind="graph",
        alt="A level pipe with a narrow part in the middle, and below it the pressure along the way. It falls slowly, drops at the mouth of "
            "the narrow part, falls steeply in it, comes back a little behind it and falls slowly again.")
def line(c):
    page(c, FULL, 3.2)
    wide, thin, u1 = 0.050, 0.030, 1.0
    u2 = u1 * (wide / thin) ** 2
    dyn = lambda u: RHO * u * u / 2e3                                  # noqa: E731
    fall = lambda u, d, n: 0.02 * n / d * dyn(u)                       # noqa: E731
    p = [20.0]
    p.append(p[-1] - fall(u1, wide, 10))
    p.append(p[-1] - (dyn(u2) - dyn(u1)) - 0.5 * (1 - (thin / wide) ** 2) * dyn(u2))
    p.append(p[-1] - fall(u2, thin, 2))
    p.append(p[-1] + (dyn(u2) - dyn(u1)) - RHO * (u2 - u1) ** 2 / 2e3)
    p.append(p[-1] - fall(u1, wide, 10))
    x0, w = 1.5, 11.0
    at = lambda m: x0 + w * m / 22                                     # noqa: E731
    low = [(x0, 5.95), (at(10), 5.95), (at(10), 6.21), (at(12), 6.21), (at(12), 5.95), (x0 + w, 5.95)]
    high = [(x, 13.2 - y) for x, y in low]
    c.path([*low, *reversed(high)], closed=True, color=None, fill=tint(BLUE, 0.82), layer=BACK)
    for wall in (low, high):
        c.path(wall, color="ink", width=1.6)
    c.arrow((x0 + 0.4, 6.6), (x0 + 1.6, 6.6), color="ink", width=1.6)
    c.arrow((at(10.15), 6.6), (at(12) + 0.75, 6.6), color="ink", width=1.6)
    g = graph(c, (x0, 1.4, x0 + w, 4.8), (0, 22), (0, 24), [0, 5, 10, 15, 20], [0, 10, 20], "way in m", "pressure in kPa", over=0.12)
    xs = (0, 10, 10, 12, 12, 22)
    c.path([g(a, b) for a, b in zip(xs, p)], color=ROSE, width=2.2)
    for m in (10, 12):
        c.segment((at(m), 5.95), (at(m), 1.4), color=GREY, width=0.6, dash="dashed")
    words(c, at(9.7), g(0, 13.4)[1], "changed into speed", pos="left")
    words(c, at(12.3), g(0, 15.0)[1], "a part comes back", pos="right")
    words(c, at(3.2), g(0, 21.9)[1], "slowly spent", pos="right")
    words(c, at(9.7), g(0, 7.6)[1], "quickly spent", pos="left")
    c.arrow((at(9.75), g(0, 7.6)[1]), (at(11.1), g(0, 10.2)[1]), color="ink", width=0.7)
    says(c, 13.2, 0.25, "computed")


@figure("t2-06-check-which-needle", size=(FULL, 1.9), kind="apparatus",
        alt="A level pipe in three parts of equal length: wide, narrow and middle. Six gauges without needles stand on it, A and B at the ends "
            "of the wide part, C and D at the ends of the narrow part, E and F at the ends of the middle part.")
def which(c):
    page(c, FULL, 1.9)
    y = 1.35
    parts = ((1.3, 5.0, 1.1, "wide"), (5.0, 8.7, 0.36, "narrow"), (8.7, 12.4, 0.66, "middle"))
    names = iter("ABCDEF")
    for x0, x1, h, name in parts:
        tube(c, x0, x1, y, h)
        words(c, (x0 + x1) / 2, 0.3, name)
        for x in (x0 + 0.62, x1 - 0.62):
            gauge(c, x, 3.4, 0.44, None, stem=2.96 - y - h / 2, name=next(names))
    for x, a, b in ((5.0, 1.1, 0.36), (8.7, 0.36, 0.66)):
        for s in (-1, 1):
            c.segment((x, y + s * a / 2), (x, y + s * b / 2), color="ink", width=1.3)
    c.arrow((0.3, y), (1.7, y), color="ink", width=1.8)
    c.arrow((12.0, y), (13.2, y), color="ink", width=1.8)
