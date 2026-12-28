"""Q2, Chapter 5, fig:sad-not-the-line. The two valleys of ammonia with the levels of the nitrogen atom, and three numbers that are not the same."""
from _q2_05 import BACK, FULL, HYBRID, MEASURED, PASS, STRUT, figure, frame, lines, np, num, page, tint, umbrella_curve, umbrella_levels

CM = 0.0119626566          # kJ/mol for 1 cm⁻¹


@figure("q2-05-barrier-is-not-the-line", size=(FULL, 3.4), aspect="auto", kind="energy-profile",
        alt="A curve with two valleys and a hill between them. Four horizontal lines are the levels: the lowest two lie so close that they look like one, the next two are a little apart. A violet arrow goes from the bottom of a valley to the top of the hill. A black arrow goes from the lowest level to the next one, and this is the line of the spectrum.")
def chart(c):
    page(c, FULL, 3.4)
    _, _, g, low, wall, _ = umbrella_curve("B3LYP-D4")
    e = umbrella_levels("B3LYP-D4")
    x0, y0, x1, y1 = 1.3, 1.15, 9.3, 7.8
    top = 1000 * (int(wall / CM / 1000) + 1)
    f = frame(c, (-58, 58), (0, top), (x0, y0, x1, y1))
    x = np.linspace(-58, 58, 233)
    c.path([f(a, b) for a, b in zip(x, g(x) / CM, strict=True) if b <= top], color=HYBRID, width=2.0)
    c.segment((x0, y0), (x1, y0), color="ink", width=0.8)
    c.segment((x0, y0), (x0, y1), color="ink", width=0.8)
    for t in range(-40, 41, 20):
        c.segment(f(t, 0), f(t, 0) + (0, 0.1), color="ink", width=0.8)
        c.text(f(t, 0) - (0, 0.28), num(t, 0), size="footnotesize")
    for t in range(0, top + 1, 500):
        c.segment(f(-58, t), f(-58, t) + (0.1, 0), color="ink", width=0.8)
        c.text(f(-58, t) - (0.12, 0), str(t), pos="left", gap=0, size="footnotesize")
    c.text(((x0 + x1) / 2, 0.35), STRUT + "height $h$ of the nitrogen atom, pm")
    c.text((x0 - 0.15, y1 + 0.4), STRUT + "energy, cm⁻¹", pos="right", gap=0)
    # a level goes from wall to wall, where the curve is lower than it
    for v in e:
        for s in (-1, 1):
            a = [t for t in x if t * s > 0 and g(t) / CM < v]
            c.segment(f(min(a), v), f(max(a), v), color=MEASURED, width=1.3)
        if g(0) / CM < v:
            c.segment(f(-20, v), f(20, v), color=MEASURED, width=1.3)
    a, b = e[0], (e[2] + e[3]) / 2
    c.arrow(f(-low, a), f(-low, b), color=MEASURED, width=1.6)
    c.arrow(f(0, 0), f(0, wall / CM), color=PASS, width=1.6)
    c.arrow(f(0, wall / CM), f(0, 0), color=PASS, width=1.6)
    for y, color, words in ((6.9, PASS, (f"{num(wall / CM, 0)} cm⁻¹, from the floor", "to the pass: the barrier")),
                            (4.9, MEASURED, (f"{num(b - a, 0)} cm⁻¹, from level", "to level: the line that", "a spectrum shows")),
                            (2.6, "muted", (f"{num(a, 0)} cm⁻¹: even the lowest", "level lies over the floor"))):
        c.polygon([(9.85, y + 0.3), (9.95, y + 0.3), (9.95, y - 0.42 * len(words) + 0.1), (9.85, y - 0.42 * len(words) + 0.1)],
                  color="white", fill=tint(color if color != "muted" else "#64748B", 0.3), width=0, layer=BACK)
        lines(c, 10.1, y, *words, pos="right", color=color)
