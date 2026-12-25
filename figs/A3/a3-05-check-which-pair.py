"""A3, Chapter 5, fig:glw-check-pair. For the check question: a map of two substances and four pairs of wavelengths."""

from _a3_05 import BACK, DISTURB, GLOW, GREY, NARROW, ball, bell, cos, graph, log, page, pi, sin, sqrt, tint, words

from chb.figlib import figure


@figure("a3-05-check-which-pair", size=(NARROW, 3.0), kind="graph",
        alt="A map with the light that comes out from 300 to 520 nanometres on the flat axis and the light that goes in from "
            "260 to 420 on the upright axis. Substance 1 has a hill at 400 out and 310 in, substance 2 one at 450 out and 370 "
            "in. Point A lies on the broken line where both wavelengths are the same. Point B lies between the two hills, "
            "inside both. Point C lies on the left side of hill 1, outside of hill 2. Point D lies on the right side of hill "
            "2.")
def fig(c):
    page(c, NARROW, 3.0)
    f = graph(c, (1.5, 1.4, 8.6, 6.6), (300, 520), (260, 420), (300, 350, 400, 450, 500), (300, 350, 400), "light out / nm", "light in / nm", grid=False)
    for name, u, v, su, sv, ink in (("1", 400, 310, 24, 16, GLOW), ("2", 450, 370, 24, 18, DISTURB)):
        for k, level in enumerate((0.05, 0.3, 0.6, 0.85)):
            r = sqrt(-2 * log(level))
            c.path([f(u + su * r * cos(i * pi / 40), v + sv * r * sin(i * pi / 40)) for i in range(80)], closed=True, color=ink, width=1.0, dash="solid" if name == "1" else "dashed",
                   fill=tint(ink, 0.93 - 0.14 * k), layer=BACK if name == "1" else BACK)
        words(c, *f(u, v), name, color=ink)
    for name, u, v in (("A", 350, 350), ("B", 425, 341), ("C", 377, 304), ("D", 482, 382)):
        p = f(u, v)
        ball(c, *p, 0.1, color="ink")
        words(c, p[0] - 0.28 if name != "D" else p[0] + 0.28, p[1] + (0.22 if name != "C" else -0.26), name)
    one, two = (lambda u, v: bell(u, 400, 24) * bell(v, 310, 16)), (lambda u, v: bell(u, 450, 24) * bell(v, 370, 18))
    assert one(425, 341) > 0.05 and two(425, 341) > 0.05 and one(377, 304) > 0.5 and two(377, 304) < 0.001 and two(482, 382) > 0.3 and one(482, 382) < 0.001
    c.path([f(300, 300), f(420, 420)], color=GREY, width=1.0, dash="dotted")
    words(c, 8.9, 5.4, "dotted: light in", "and light out have", "one wavelength", pos="right", color="mutedtext")
    words(c, 8.9, 2.0, "a model", pos="right", color="mutedtext")
