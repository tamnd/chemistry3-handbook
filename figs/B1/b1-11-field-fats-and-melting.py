"""B1, Chapter 11, fig:lip-fats. The melting points of four acids with 18 carbon atoms, and the tails of seven fats."""

from _b1 import page
from _b1_11 import COLD, EDGE, GREY, TAIL, Frame, heading, rows, say, tint
from chb.figlib import FULL, figure

H = 3.3
ACIDS = (("stearic", 0, 69, 69), ("oleic", 1, 13, 16), ("linoleic", 2, -7, -5), ("linolenic", 3, -16.5, -11))
NAMES = {"beef tallow": "beef fat"}
INKS = (tint(TAIL, 0.1), "#F1D58A", COLD)


@figure("b1-11-field-fats-and-melting", size=(FULL, H), kind="graph",
        alt="Left: four melting points against the number of bends. Stearic acid, no bend, 69 °C. Oleic acid, one, 13 to 16 °C. Linoleic acid, two, near minus 6 °C. Linolenic acid, three, minus 16 to minus 11 °C. Right: seven bars of 100 percent. Coconut oil is 82 percent straight tails, butter and beef fat about 50, lard 39, olive oil 14 with 73 percent of one bend, canola oil 7 with 63, sunflower oil 10 with 66 percent of two bends and more.")
def f(c):
    page(c, FULL, H)
    g = Frame(c, (1.05, 1.5, 4.9, 7.15), (-0.5, 3.5), (-30, 80), (0, 1, 2, 3), (-20, 0, 20, 40, 60, 80), "bends in the tail", "melts at, °C")
    c.segment(g(-0.5, 20), g(3.5, 20), color=GREY, width=0.9, dash="dashed")
    say(c, 4.85, g(0, 26)[1], "a room", GREY, "left")
    q = [g(n, (lo + hi) / 2) for _, n, lo, hi in ACIDS]
    c.path(q, color=TAIL, width=0.9, dash="dotted")
    for (name, n, lo, hi), p in zip(ACIDS, q, strict=True):
        if hi - lo > 2:
            c.segment(g(n, lo), g(n, hi), color=TAIL, width=1.6)
            for v in (lo, hi):
                c.segment(g(n, v) - (0.1, 0), g(n, v) + (0.1, 0), color=TAIL, width=1.4)
        c.circle(p, 0.08, color=TAIL, fill=TAIL)
        if n < 3:
            say(c, p[0] + 0.22, p[1] + (0.0, 0.0, 0.12)[n], name, "ink", "right")
        else:
            say(c, p[0] - 0.22, p[1] - 0.12, name, "ink", "left")
    x0, x1 = 7.35, 12.95
    data = sorted(rows("O1/fat-chains/extract/fats.csv"), key=lambda r: -float(r["saturated"]) + float(r["more_double_bonds"]))
    y = 6.4
    for t in (0, 50, 100):
        x = x0 + (x1 - x0) * t / 100
        c.segment((x, 1.45), (x, 6.75), color="light", width=0.6)
        say(c, x, 1.15, str(t))
    say(c, x1, 0.6, r"percent of the mass", "ink", "left")
    for r in data:
        parts = [float(r[k]) for k in ("saturated", "one_double_bond", "more_double_bonds")]
        x = x0
        for v, ink in zip(parts, INKS, strict=True):
            w = (x1 - x0) * v / 100
            c.polygon([(x, y - 0.25), (x + w, y - 0.25), (x + w, y + 0.25), (x, y + 0.25)], color="white", width=0.6, fill=ink)
            if v > 19:
                say(c, x + w / 2, y, f"{v:.0f}", "ink" if ink == INKS[1] else "white")
            x += w
        c.polygon([(x0, y - 0.25), (x1, y - 0.25), (x1, y + 0.25), (x0, y + 0.25)], color=GREY, width=0.6)
        say(c, x0 - 0.15, y, NAMES.get(r["fat_name"], r["fat_name"]), "ink", "left")
        y -= 0.72
    x = 5.75
    heading(c, x, 7.55, "tails with", "ink", "right")
    for name, ink, x in (("no bend", INKS[0], 7.75), ("one", INKS[1], 9.75), ("two and more", INKS[2], 11.0)):
        c.polygon([(x, 7.42), (x + 0.26, 7.42), (x + 0.26, 7.68), (x, 7.68)], color=GREY, width=0.5, fill=ink)
        say(c, x + 0.36, 7.55, name, "ink", "right")
