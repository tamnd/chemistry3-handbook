"""T2, Chapter 6, the last pictures: two wrong ideas, the sheet of the lab, the three tanks and the summary."""

from _t2_06 import (AMBER, BACK, BLUE, FULL, G, GREY, HEAT, RHO, ROSE, cross, dot, gauge, graph, grains, heap, hook, math, page, pipe, pump,
                    rect, says, tank, tint, tube, words)

from chb.figlib import figure


@figure("t2-06-error-pressure-used-up", size=(FULL, 3.2), kind="graph",
        alt="A pipe goes down a hill and then runs level. At three places stands a bar in three parts: height, pressure and speed. At the top height is nearly all. At the foot "
            "pressure is nearly all, and it is larger than before. At the far end the pressure is smaller. The whole bar gets shorter from place to place.")
def used(c):
    page(c, FULL, 3.2)
    y0, m = 1.2, 0.18                                                  # the foot of the bars, and 1 m of head on the page
    bars = ((1.9, 25, 5, "top"), (5.9, 0, 27, "foot"), (9.6, 0, 20, "far end"))
    for x, z, p, name in bars:
        rect(c, x, y0, x + 0.9, y0 + m * z, fill=AMBER, k=0.45, width=0.8) if z else None
        rect(c, x, y0 + m * z, x + 0.9, y0 + m * (z + p), fill=ROSE, k=0.55, width=0.8)
        rect(c, x, y0 + m * (z + p), x + 0.9, y0 + m * (z + p + 0.6), fill=BLUE, k=0.3, width=0.8)
        words(c, x + 0.45, 0.8, name)
        words(c, x + 1.0, y0 + m * (z + p / 2), f"pressure {p} m", pos="right", colour=ROSE)
        if z:
            words(c, x + 1.0, y0 + m * z / 2, f"height {z} m", pos="right", colour=AMBER)
    c.path([(1.6, y0 + m * 30.6), (12.7, y0 + m * 30.6)], color=GREY, width=0.8, dash="dashed")
    words(c, 9.0, y0 + m * 32.4, "without friction all bars would be as high")
    c.path([(0.2, y0 + m * 25), (0.75, y0 + m * 25), (1.25, 0.35), (12.9, 0.35)], color="ink", width=4.6)
    c.path([(0.2, y0 + m * 25), (0.75, y0 + m * 25), (1.25, 0.35), (12.9, 0.35)], color=tint(BLUE, 0.6), width=2.8, layer=3)
    words(c, 6.9, y0 + m * 27.4 + 0.02, "speed", pos="right", colour=BLUE)
    says(c, 13.2, 7.75, "invented")


@figure("t2-06-error-pump-sucks", size=(FULL, 3.1), kind="drawing",
        alt="Two wells with a pump above. On the left arrows pull the water up from the pump, and a cross marks it. On the right the air presses on the open water, and arrows "
            "go up from below, and a hook marks it.")
def sucks(c):
    page(c, FULL, 3.1)
    c.segment((6.73, 0.3), (6.73, 7.5), color=GREY, width=0.6, dash="dashed")
    for x, title in ((2.6, "the wrong idea"), (9.4, "what happens")):
        words(c, x + 0.6, 7.3, title)
        tank(c, x - 1.6, 0.6, x + 1.6, 3.0, 2.3)
        rect(c, x - 0.17, 1.1, x + 0.17, 5.5, colour=None, fill=BLUE, k=0.62, width=0, layer=BACK)
        rect(c, x + 0.17, 5.16, x + 1.3, 5.5, colour=None, fill=BLUE, k=0.62, width=0, layer=BACK)
        c.path([(x - 0.17, 1.1), (x - 0.17, 5.5), (x + 1.3, 5.5)], color="ink", width=1.4)
        c.path([(x + 0.17, 1.1), (x + 0.17, 5.16), (x + 1.3, 5.16)], color="ink", width=1.4)
        pump(c, x + 1.6, 5.33, 0.48)
    for y in (3.0, 4.0):
        c.path([(2.6, y), (2.6, y + 0.8)], color=HEAT, width=2.0, arrow="->")
    words(c, 3.05, 3.9, ["the pump", "pulls"], pos="right", colour=HEAT)
    cross(c, 5.6, 6.3, 0.28)
    for x in (8.1, 8.6, 10.2, 10.7):
        c.arrow((x, 3.7), (x, 2.36), color=ROSE, width=1.8)
    c.arrow((9.4, 1.0), (9.4, 2.3), color=ROSE, width=2.0)
    words(c, 11.2, 3.5, ["the air", "pushes"], pos="right", colour=ROSE)
    words(c, 7.05, 6.4, ["less pressure", "here"], pos="right", colour="ink")
    c.arrow((8.2, 6.1), (9.3, 5.4), color="ink", width=0.7)
    hook(c, 12.4, 6.3, 0.3)


def heads(flow, length, z=18, left=20):
    """The sheet of the lab: (work in kJ, friction for 15 and 20 mm in m, sum in m, kWh for 1 m³, kWh in a year)."""
    f = [pipe(flow, d, length)[3] / RHO / G for d in (0.015, 0.020)]
    total = z + left + f[1]
    one = RHO * G * total / 0.5 / 3.6e6
    return RHO * G * z / 1e3, f, total, one


@figure("t2-06-data-lab-one-house", size=(FULL, 3.6), kind="drawing",
        alt="A sheet with three columns: what is asked, the example of a home on the sixth floor, and an empty column for your own home. The rows are the height, the water in a "
            "year, the flow, the friction for two pipes, the sum of the heads, and the energy for lifting and for heating.")
def sheet(c):
    page(c, FULL, 3.6)
    work, f, total, one = heads(2.0e-4, 18)
    warm = 1000 * 4.19 * 35 / 3600
    assert round(f[0], 1) == 2.1 and round(f[1], 1) == 0.5 and round(one, 2) in (0.21, 0.22) and round(warm) == 41
    rows = (("height $z$ of my tap", "18 m"), ("water in a year", "100 m³"), ("flow of my tap", "0.20 L/s"), ("friction with 15 mm", f"{f[0]:.1f} m"), ("friction with 20 mm", f"{f[1]:.1f} m"),
            ("height, tap and friction", "40 m"), ("energy to lift 1 m³", "0.22 kWh"), ("the same for a year", "22 kWh"), ("heat for 1 m³, 10 to 45 °C", "41 kWh"),
            ("heat over lifting", "about 200"))
    x, h, top = (0.4, 5.9, 9.3, 13.0), 0.68, 8.1
    for a, b, t, col in ((x[0], x[1], "what", GREY), (x[1], x[2], "sixth floor", BLUE), (x[2], x[3], "my home", ROSE)):
        rect(c, a, top, b, top + 0.75, colour=GREY, fill=col, k=0.82, width=0.9)
        words(c, (a + b) / 2, top + 0.38, t)
    for k, (t, v) in enumerate(rows):
        y = top - h * (k + 1)
        for a, b in zip(x, x[1:]):
            rect(c, a, y, b, y + h, colour=GREY, fill=None, width=0.7)
        words(c, x[0] + 0.2, y + h / 2, t, pos="right")
        words(c, (x[1] + x[2]) / 2, y + h / 2, v, colour=BLUE)
    words(c, x[0], 0.75, "I guessed: lifting takes one part of", pos="right")
    c.segment((5.35, 0.55), (7.35, 0.55), color=GREY, width=0.8)
    says(c, 13.0, 0.75, "computed")


@figure("t2-06-problem-three-tanks", size=(FULL, 2.9), kind="apparatus",
        alt="One main with three pipes that lead down to three equal tanks. Pipe A is narrow and short, pipe B is of middle width and length, pipe C is wide and long.")
def tanks(c):
    page(c, FULL, 2.9)
    tube(c, 0.6, 12.8, 6.3, 0.5)
    c.arrow((0.8, 6.3), (2.2, 6.3), color="ink", width=1.8)
    words(c, 6.7, 6.95, "the main")
    for x, w, name, size, turns in ((2.4, 2.6, "A", "20 mm, 10 m", 0), (6.6, 4.0, "B", "25 mm, 20 m", 1), (10.9, 5.8, "C", "32 mm, 100 m", 4)):
        pts = [(x, 6.05), (x, 5.45)]
        for k in range(turns):
            y = 5.45 - 0.42 * k
            s = 1 if k % 2 == 0 else -1
            pts += [(x + s * 1.1, y), (x + s * 1.1, y - 0.42)]
        if turns:
            pts.append((x, 5.45 - 0.42 * turns))
        pts.append((x, 2.75))
        c.path(pts, color="ink", width=w + 1.8)
        c.path(pts, color=tint(BLUE, 0.5), width=w)
        tank(c, x - 1.1, 1.2, x + 1.1, 2.6, 1.6)
        words(c, x - 0.45, 4.75 if turns == 0 else 3.35, name, pos="left")
        words(c, x, 0.7, size)


@figure("t2-06-summary-flow", size=(FULL, 2.6), kind="drawing",
        alt="Five small pictures in a row: two gauges on a pipe, a falling curve with a dot, two curves that cross, a pipe in open water with the air pressing, and "
            "a bed of grains with an arrow from below.")
def summary(c):
    page(c, FULL, 2.6)
    w = 2.52
    for k, (a, b) in enumerate((("a price", "friction"), ("one chart", "for all pipes"), ("one point", "pump and pipe"), ("a push", "of the air"), ("a bed", "it lies or floats"))):
        x = 0.25 + (w + 0.09) * k
        rect(c, x, 1.7, x + w, 5.7, colour=GREY, fill=None, width=0.8)
        words(c, x + w / 2, 1.2, a)
        words(c, x + w / 2, 0.7, b, colour=GREY)
        q = x + w / 2
        if k == 0:
            tube(c, x + 0.15, x + w - 0.15, 2.9, 0.5)
            gauge(c, x + 0.7, 4.3, 0.42, 0.8, stem=0.7)
            gauge(c, x + w - 0.7, 4.3, 0.42, 0.3, stem=0.7)
        elif k in (1, 2):
            g = graph(c, (x + 0.35, 2.2, x + w - 0.3, 5.1), (0, 1), (0, 1), [], [], over=0.05)
            if k == 1:
                c.path([g(0.05, 0.95), g(0.4, 0.3)], color="ink", width=1.4)
                c.path([g(0.42 + 0.55 * t / 20, 0.5 - 0.33 * (t / 20) ** 0.6) for t in range(21)], color=BLUE, width=1.8)
                dot(c, *g(0.62, 0.5 - 0.33 * (0.2 / 0.55) ** 0.6), 0.1, ROSE)
            else:
                c.path([g(t / 20, 0.9 - 0.6 * (t / 20) ** 2) for t in range(21)], color=ROSE, width=1.8)
                c.path([g(t / 20, 0.25 + 0.7 * (t / 20) ** 2) for t in range(21)], color=BLUE, width=1.8)
                dot(c, *g(math.sqrt(0.5), 0.6), 0.11)
        elif k == 3:
            rect(c, x + 0.2, 2.0, x + w - 0.2, 2.8, colour=None, fill=BLUE, k=0.75, width=0, layer=BACK)
            rect(c, q - 0.17, 2.2, q + 0.17, 4.7, colour=None, fill=BLUE, k=0.6, width=0, layer=BACK)
            c.path([(q - 0.17, 2.2), (q - 0.17, 5.2), (q + 0.17, 5.2), (q + 0.17, 2.2)], color="ink", width=1.3)
            for s in (-0.75, 0.75):
                c.arrow((q + s, 4.0), (q + s, 2.85), color=ROSE, width=1.6)
        else:
            rect(c, q - 0.6, 2.6, q + 0.6, 5.2, colour=None, fill=BLUE, k=0.88, width=0, layer=BACK)
            for s in (-1, 1):
                c.segment((q + s * 0.6, 2.4), (q + s * 0.6, 5.2), color="ink", width=1.2)
            c.segment((q - 0.6, 2.6), (q + 0.6, 2.6), color=GREY, width=1.4, dash="dashed")
            grains(c, heap(q - 0.58, 2.62, q + 0.58, 4.6, 0.12, 3, 1.3, 0.4), k=0.5)
            c.arrow((q, 1.8), (q, 2.5), color=BLUE, width=1.8)


assert abs(18 * RHO * G / 1e3 - 176) < 1
