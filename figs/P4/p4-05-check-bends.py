"""P4, Chapter 5, fig:war-check-bends. Four lines of ln k against 1/T: one that turns round, one steeper in the warm, one that falls, one flatter in the warm."""

from _p4_05 import COLD, FULL, LINE, WARM, card, frame, math, page, text

from chb.figlib import figure

H = 1.75
# u runs from 0 (warm, left) to 1 (cold, right); each curve is a sum of exponentials like those of the section
CURVES = (lambda u: -2.2 * u - math.log(1 + math.exp(-16 * (u - 0.3))),
          lambda u: math.log(math.exp(-1.2 * u) + math.exp(-9 * u + 3)),
          lambda u: 2.0 * u,
          lambda u: -math.log(math.exp(1.0 * u) + math.exp(9 * u - 4.5)))


@figure("p4-05-check-bends", size=(FULL, H), kind="graph",
        alt="Four small graphs with warm at the left. Graph 1: it rises toward the warm end, has a top, and falls. Graph 2: it rises, and steeper in the warm. Graph 3: it falls toward "
            "the warm end. Graph 4: it rises, and flatter in the warm.")
def bends(c):
    page(c, FULL, H)
    for i, g in enumerate(CURVES):
        x = 0.1 + 3.36 * i
        card(c, x, 0.1, x + 3.18, 4.3, fill="white")
        text(c, x + 0.35, 3.95, str(i + 1), "muted")
        v = [g(j / 40) for j in range(41)]
        f = frame(c, (0, 1), (min(v), max(v)), (x + 0.75, 1.1, x + 2.75, 3.1))
        c.arrow((x + 0.55, 0.85), (x + 3.0, 0.85), width=0.7)
        c.arrow((x + 0.55, 0.85), (x + 0.55, 3.5), width=0.7)
        f.curve(g, 0, 1, color=LINE, width=1.8)
        text(c, x + 0.7, 3.45, r"$\ln k$", "ink", "right", gap=3, size="footnotesize")
        text(c, x + 0.6, 0.47, "warm", WARM, "right", gap=0, size="footnotesize")
        text(c, x + 2.95, 0.47, "cold", COLD, "left", gap=0, size="footnotesize")
