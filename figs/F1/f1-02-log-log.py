"""F1, Chapter 2, fig:lgs-log-log. Surface and volume of a cube against its edge, on logarithmic paper in both directions."""

from _f1_02 import BLUE, RED, VIOLET, lg, log_lines

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def surface(a):
    return 6 * a ** 2


def volume(a):
    return a ** 3


@figure("f1-02-log-log", size=(FULL, 3.2), kind="graph",
        alt="A graph with powers of ten on both axes. The edge of a cube goes from 0.01 to 10 centimetres. Two straight lines rise. The line of the "
            "surface climbs two steps for one step to the right, and the line of the volume climbs three. At the right side a lump of 1 "
            "centimetre has 6 square centimetres, and a grain of 0.01 centimetres has 0.0006.")
def log_log(c):
    f = ph.Frame(c, (-2.15, 1.1), (-6.4, 3.2), box=(0, 0, 13.0, 10.0))
    log_lines(c, f, -2, 1, axis="x")
    f.axes("", "", "", "", xticks=(-2, -1, 0, 1), xticklabels=("0.01", "0.1", "1", "10"), yticks=(-6, -4, -2, 0, 2),
           yticklabels=("10^{-6}", "10^{-4}", "10^{-2}", "1", "100"), over=0.25)
    c.text((13.5, 0), "edge, cm", pos="right", gap=2)
    c.path([f(-2, lg(surface(0.01))), f(1, lg(surface(10)))], color=BLUE, width=1.9)
    c.path([f(-2, lg(volume(0.01))), f(1, lg(volume(10)))], color=VIOLET, width=1.9)
    c.text(f(1, 2.25), "surface, cm²", pos="right", gap=5, color=BLUE)
    c.text(f(1, lg(volume(10))), "volume, cm³", pos="right", gap=5, color=VIOLET)
    for fn, a, up, colour in ((surface, -1.7, 2, BLUE), (volume, -1.15, 3, VIOLET)):
        y0, y1 = lg(fn(10 ** a)), lg(fn(10 ** (a + 1)))
        assert abs(y1 - y0 - up) < 1e-9
        if fn is surface:
            c.path([f(a, y0), f(a, y1), f(a + 1, y1)], color=RED, width=0.9)
            c.label(f(a, (y0 + y1) / 2), str(up), pos="left", gap=3, color=RED)
            c.label(f(a + 0.5, y1), "1", pos="above", gap=2, color=RED)
        else:
            c.path([f(a, y0), f(a + 1, y0), f(a + 1, y1)], color=RED, width=0.9)
            c.label(f(a + 1, (y0 + y1) / 2), str(up), pos="right", gap=3, color=RED)
            c.label(f(a + 0.5, y0), "1", pos="below", gap=2, color=RED)
    c.points([f(0, lg(6)), f(-2, lg(6e-4))], color=BLUE, r=3)
    assert round(1e6 * surface(0.01), 6) == 600 and 21.0 * 29.7 > 600 and round((1 / 0.01) ** 3) == 1000000
    c.text((15.2, 4.6), "one lump of 1 cm:", pos="right", gap=0)
    c.text((15.2, 3.7), "6 cm²", pos="right", gap=0, color=BLUE)
    c.text((15.2, 2.5), "a million grains of it:", pos="right", gap=0)
    c.text((15.2, 1.6), "600 cm²", pos="right", gap=0, color=BLUE)
