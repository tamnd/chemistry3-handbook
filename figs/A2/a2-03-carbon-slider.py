"""A2, Chapter 3, fig:twp-slider. Four stops of a slider: the pattern of 1, 30, 93 and 120 carbon atoms."""

from _a2_03 import C13, FULL, STRUT, figure, mass, math, page


@figure("a2-03-carbon-slider", size=(FULL, 2.35), aspect="auto", kind="spectrum",
        alt="Four groups of bars. One carbon atom gives one tall bar with a neighbour of 1 percent. Thirty atoms give 100, 32 "
            "and 5. Ninety-three atoms give 99, 100, 50, 16 and 4. A hundred and twenty atoms give a hill: 77, 100, 64, 27, 9 "
            "and 2.")
def carbon_slider(c):
    page(c, FULL, 2.35)
    for k, n in enumerate((1, 30, 93, 120)):
        x0 = 0.15 + 3.38 * k
        p = [math.comb(n, j) * (1 - C13) ** (n - j) * C13 ** j for j in range(min(n, 5) + 1)]
        hs = [100 * x / max(p) for x in p]
        s = mass(c, (x0, x0 + 2.95, 1.35, 4.5), [(j, h) for j, h in enumerate(hs) if h > 0.4], -0.7, 5.7, range(6), width=6, mark=False, axis="")
        for j, h in enumerate(hs):
            if h > 0.95:
                c.text((s.x(j), s.y(h / 100) + 0.24), STRUT + f"{h:.0f}", size="footnotesize")
        c.text((x0 + 1.47, 5.45), STRUT + ("1 carbon atom" if n == 1 else f"{n} carbon atoms"))
    c.text((6.73, 0.38), STRUT + "units above the lightest ion")
