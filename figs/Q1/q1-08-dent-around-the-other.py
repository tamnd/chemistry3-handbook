"""Q1, Chapter 8, fig:hli-dent-around-the-other. The second electron walks around the nucleus at the distance of the first one."""

from _q1_08 import B12, GREY, INK, MOST, SQUARE, electron, frame, math, page, text, under

from chb.figlib import figure

H = 2.7
AT = 0.593                                                        # bohr
MEAN = 1 + 2 * B12 * 4 * AT / 3 + B12 ** 2 * 2 * AT ** 2          # the average over all directions


def chance(turn):
    return (1 + B12 * 2 * AT * abs(math.sin(math.radians(turn / 2)))) ** 2 / MEAN


@figure("q1-08-dent-around-the-other", size=(MOST, H), kind="graph",
        alt="The chance of finding the second electron against its angle, from 0 to 360 degrees. A product is a flat dashed line at 1. The curve starts at 0.60 at 0 degrees, where the first electron stands, rises to 1.23 at 180 degrees and falls back.")
def dent(c):
    page(c, MOST, H)
    assert round(chance(0) / chance(180), 2) == 0.49 and [round(chance(t), 2) for t in (0, 180)] == [0.60, 1.23]
    f = frame(c, (0, 360), (0, 1.4), (1.15, 0.95, 10.4, 6.0))
    f.axes(r"\mathrm{angle}", r"\mathrm{chance,\ average} = 1", r"^\circ", "", xticks=(0, 90, 180, 270, 360), yticks=(0, 0.5, 1), over=0.3)
    under(c, f, chance, 0, 360)
    c.path([f(0, 1), f(360, 1)], color=GREY, width=1.4, dash="dashed")
    f.curve(chance, 0, 360, color=SQUARE, width=2.0)
    text(c, *f(40, 1), "product", INK, "above", gap=3)
    text(c, *f(180, chance(180)), f"opposite: {chance(180):.2f}", INK, "above", gap=4)
    text(c, *f(4, chance(0)), f"beside: {chance(0):.2f}", INK, "below right", gap=3)
    for t in (0, 360):
        electron(c, *f(t, 0.12), 0.17)
    text(c, *f(10, 0.12), "first electron", INK, "right", gap=4)
