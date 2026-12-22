"""P1, Chapter 6, fig:orb-one-dot-at-a-time. The experiment of bach2013 from above, not to scale, and what the screen has
collected: 6235 simulated electrons, counted in strips, with the curve that the waves from two slits give."""

from _p1_06 import GLASS, NEG, SHADE, dots, stripes

from chb.figlib import BACK, FULL, figure, tint

RUN = dots(6235)
STEP, EDGE = 0.1, 2.6
N = round(2 * EDGE / STEP)
COUNT = [0] * N
for u, _ in RUN:
    COUNT[min(N - 1, int((u + EDGE) / STEP))] += 1
assert sum(COUNT) == 6235
_mid = [stripes(-EDGE + (i + 0.5) * STEP) for i in range(N)]
SCALE = 6235 / sum(_mid)                 # the electrons that the curve foretells for a strip in the middle
assert all(abs(k - SCALE * m) < 5 * (SCALE * m + 4) ** 0.5 for k, m in zip(COUNT, _mid, strict=True))


@figure("p1-06-one-dot-at-a-time", size=(FULL, 2.5), kind="apparatus",
        alt="On the left the experiment from above: a source, a wall with two narrow slits, and a screen, all in a chamber "
            "without air. One electron is on its way, before the wall. On the right a graph: the count of the dots in "
            "narrow strips of the screen, as bars. The bars stand in five groups with almost empty strips between them, and "
            "the curve that is computed from two waves runs along their tops.")
def one_dot(c):
    c.rounded_rect(-0.3, 0.2, 5.5, 4.0, 0.25, color="muted", width=0.8, fill=tint(GLASS, 0.6), layer=BACK)
    c.rounded_rect(0.0, 1.75, 0.8, 2.45, 0.1, color="ink", width=0.8, fill="light")
    c.text((-0.05, 1.7), "source", pos="below right", gap=2, size="footnotesize")
    c.circle((1.75, 2.1), 0.08, color=None, fill=NEG)
    c.arrow((1.9, 2.1), (2.5, 2.1), color=NEG, width=1.0)
    c.text((1.75, 2.15), "one electron", pos="above", gap=3, size="footnotesize")
    for a, b in ((0.65, 1.8), (1.95, 2.25), (2.4, 3.55)):
        c.segment((2.95, a), (2.95, b), color=SHADE, width=2.4)
    c.text((2.95, 0.63), "two slits", pos="below", gap=2, size="footnotesize")
    c.segment((5.1, 0.65), (5.1, 3.55), color="ink", width=1.4)
    c.text((5.2, 0.63), "screen", pos="below left", gap=2, size="footnotesize")
    c.text((2.6, 4.0), "no air, 1 m from end to end", pos="above", gap=3, size="footnotesize")
    x0, y0, w, h = 7.1, 0.75, 6.0, 3.0
    top = 1.12 * SCALE
    for i, k in enumerate(COUNT):
        a = x0 + w * i / N
        c.polygon([(a, y0), (a + w / N, y0), (a + w / N, y0 + h * k / top), (a, y0 + h * k / top)], color=None,
                  fill=tint(NEG, 0.55))
    pts = [(-EDGE + 2 * EDGE * j / 400) for j in range(401)]
    c.polyline([(x0 + w * (u + EDGE) / (2 * EDGE), y0 + h * SCALE * stripes(u) / top) for u in pts], color="ink", width=1.0)
    c.arrow((x0, y0), (x0, y0 + h + 0.25), color="ink", width=0.7)
    c.segment((x0, y0), (x0 + w, y0), color="ink", width=0.7)
    for k in range(-2, 3):
        c.text((x0 + w * (k + EDGE) / (2 * EDGE), y0), str(abs(k)), pos="below", gap=3, size="footnotesize")
    c.text((x0 + w / 2, 0.12), "extra way, in wavelengths", pos="center", gap=0, size="footnotesize")
    c.text((x0, y0 + h + 0.25), "dots in a narrow strip", pos="above right", gap=2, size="footnotesize")
