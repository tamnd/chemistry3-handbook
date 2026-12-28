"""T4, Chapter 8: light that comes back from two paints against the thickness of the coat"""

from _t4_08 import dot, graph, GREY, page, SALT_INK, says, TITAN_INK, words

from chb.figlib import FULL, figure

H = 2.7


@figure("t4-08-problem-two-whites", size=(FULL, H), aspect="auto", kind="graph",
        alt="Thickness of the coat from 0 to 400 micrometres to the right, share of the light that comes back upwards from 0 to 100 percent. The curve of paint A climbs fast: 83 percent at 50 micrometres, 90 at 90. That of paint B climbs slowly: 58 percent at 50, 90 at 320. A dashed line stands at 90 percent.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 400), (0, 100), (1.5, 1.5, 11.6, 5.9), (0, 50, 100, 150, 200, 250, 300, 350, 400), (0, 20, 40, 60, 80, 100), "thickness of the coat, micrometres", "light that comes back, percent", down=0.75)
    c.segment(f(0, 90), f(400, 90), color=GREY, width=1.1, dash="dashed")
    for name, k, ink, checks in (("paint A", 0.1, TITAN_INK, ((50, 83), (90, 90))), ("paint B", 0.0281, SALT_INK, ((50, 58), (320, 90)))):
        share = lambda x, k=k: 100 * k * x / (1 + k * x)
        c.path([f(x, share(x)) for x in range(0, 401, 5)], color=ink, width=1.9)
        for x, y in checks:
            assert round(share(x)) == y
            dot(c, *f(x, share(x)), "invented", ink, 3.2)
        end = f(400, share(400))
        words(c, end[0] + 0.12, end[1] + (0.25 if k == 0.1 else -0.2), name, pos="right", colour=ink)
    says(c, 13.3, 0.35, "model, with invented numbers")
