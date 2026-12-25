"""P6, Chapter 12, fig:ups-crowded. Windows with grains that keep apart, that do not care, and that stick together."""

from _p6_12 import FACTOR, FULL, MANY, WAY, cos, grain, page, places, radians, random, rect, sin, words

from chb.figlib import figure


@figure("p6-12-crowded-grains-wobble-less", size=(FULL, 3.3), kind="particles",
        alt="Three columns of three windows, each with a mean of six grains. Grains that keep apart: 6, 6 and 6. Grains that ignore "
        "each other: 4, 9 and 5. Clumps of three: 3, 12 and 3. The wobble grows from left to right.")
def f(c):
    page(c, FULL, 3.3)
    a = 2.05
    for i, (s, col) in enumerate((("keep apart", (6, 6, 6)), ("do not care", (4, 9, 5)), ("in clumps", (3, 12, 3)))):
        assert sum(col) == 18
        x0 = 1.0 + 4.35 * i
        words(c, x0 + a / 2 + 0.3, 8.0, s)
        for j, n in enumerate(col):
            y0 = 5.4 - 2.4 * j
            rect(c, x0, y0, x0 + a, y0 + a, width=1.3)
            if i == 0:
                rnd = random.Random(20 + j)
                spots = [(0.4 + 0.63 * u + rnd.uniform(-0.09, 0.09), 0.55 + 0.95 * v + rnd.uniform(-0.12, 0.12)) for u in range(3) for v in range(2)]
            elif i == 1:
                spots = places(30 + j, n, 0.2, 0.2, a - 0.2, a - 0.2, 0.28)
            else:
                mid = places(41 + j, n // 3, 0.4, 0.4, a - 0.4, a - 0.4, 0.75)
                spots = [(x + 0.15 * cos(radians(t)), y + 0.15 * sin(radians(t))) for x, y in mid for t in (90, 210, 330)]
            assert len(spots) == n
            for x, y in spots:
                grain(c, x0 + x, y0 + y, 0.12, color=(FACTOR, WAY, MANY)[i])
            words(c, x0 + a + 0.45, y0 + a / 2, f"{n}")
