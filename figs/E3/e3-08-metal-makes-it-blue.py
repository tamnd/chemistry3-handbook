"""E3, Chapter 8. Three pigments round one ion, and what is left of two blues."""

from _e3_08 import BLUE, COMPUTED, FILL, FULL, GREY, INK, MARK, MEASURED, OXY, atom, dot, figure, graph, letter, math, page, words


@figure("e3-08-metal-makes-it-blue", size=(FULL, 2.8), aspect="auto", kind="structure",
        alt="Left, an aluminium ion with three molecules of the pigment around it. Each molecule holds the ion with two oxygen "
             "atoms. Right, the share of the colour that is left against the days. The usual cabbage blue goes from 100 to 43 "
             "percent in 10 days, the blue with aluminium from 100 to 86 percent in 55 days.")
def metal_makes_it_blue(c):
    page(c, FULL, 2.8)
    x, y = 3.1, 3.7
    for k in range(3):
        t = math.radians(90 + 120 * k)
        u, n = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))

        def at(r, s, u=u, n=n):
            return x + r * u[0] + s * n[0], y + r * u[1] + s * n[1]
        ring = [at(1.45 + 0.42 * math.cos(math.radians(60 * j + 30)), 0.42 * math.sin(math.radians(60 * j + 30))) for j in range(6)]
        c.polygon(ring, fill="white", color=INK, width=1.3)
        for s in (-0.36, 0.36):
            o = at(0.72, 1.15 * s)
            c.segment(o, at(1.45 - 0.42 * math.cos(math.radians(30)), 0.21 * (1 if s > 0 else -1)), color=INK, width=1.3)
            c.segment((x, y), o, color=GREY, width=1.2, dash="dashed")
            letter(c, o, "O", OXY, 0.18)
        far = [at(1.85, -0.3), at(2.45, -0.45), at(2.45, 0.45), at(1.85, 0.3)]
        c.polygon(far, fill=BLUE, color=BLUE, width=3.0)
    c.circle((x, y), 0.33, fill="#D1D5DB", color=GREY, width=1.0, layer=MARK)
    atom(c, x, y, "Al", INK)
    words(c, 3.1, 0.55, "blue: the rest of the pigment", color="mutedtext")
    f = graph(c, (0, 60), (0, 1), (7.3, 1.35, 13.1, 6.1), (0, 10, 20, 30, 40, 50, 60), (0, 0.5, 1), "days", "share that is left", yl=("0", "0.5", "1"))
    for end, y1, color in ((55, 0.86, COMPUTED), (10, 0.43, MEASURED)):
        f.trace((0, end), (1, y1), color, 1.4)
        dot(c, f.P((end, y1)), "full", color)
    dot(c, f.P((0, 1)), "full", MEASURED)
    words(c, *f.P((35, 0.8)), "with aluminium, pH 7", color=COMPUTED)
    words(c, *f.P((12.5, 0.4)), "usual cabbage blue, pH 8", pos="right")
