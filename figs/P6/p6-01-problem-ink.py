"""P6, Chapter 1, fig:thr-problem-ink. Three hundred specks after random steps; the order of the pictures is mixed."""

from _p6_01 import FULL, MARK, WAY, box, page, random, sqrt, words

from chb.figlib import figure


@figure("p6-01-problem-ink", size=(FULL, 2.75), kind="particles",
        alt="Three long dishes A, B and C with 300 specks each. In C the specks are in a narrow cloud in the "
            "middle, in A the cloud is wider, and in B it reaches far to both sides.")
def f(c):
    page(c, FULL, 2.75)
    rnd = random.Random(17)
    for i, (name, steps) in enumerate((("A", 100), ("B", 400), ("C", 25))):
        y0 = 4.75 - 2.0 * i
        box(c, 0.9, y0, 13.1, y0 + 1.6, fill=WAY)
        words(c, 0.4, y0 + 0.8, name)
        away = [2 * sum(rnd.random() < 0.5 for _ in range(steps)) - steps for _ in range(300)]
        width = sqrt(sum(a * a for a in away) / 300)
        assert 0.9 < width / sqrt(steps) < 1.1, width
        for a in away:
            x = 7.0 + 0.095 * (a + rnd.uniform(-0.9, 0.9))
            c.circle((max(1.0, min(13.0, x)), y0 + rnd.uniform(0.1, 1.5)), 0.045, color=None, fill="#111827", layer=MARK)
    c.segment((7.0, 0.35), (7.0 + 0.095 * 20, 0.35), width=1.4)
    c.tick((7.0, 0.35), (0, 1))
    c.tick((7.0 + 0.095 * 20, 0.35), (0, 1))
    words(c, 9.1, 0.35, "20 steps", pos="right")
