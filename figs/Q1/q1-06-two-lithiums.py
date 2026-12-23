"""Q1, Chapter 6, fig:spi-two-lithiums. Three electrons in 1s against the real atom: the price of the first electron and the clouds, to one scale."""

from _q1_06 import BACK, FULL, GREY, INK, KINETIC, SQUARE, bar, crowd, first_price, hill, math, np, nucleus, page, prices, text, tint

from chb.figlib import figure

H = 2.8
THOUGHT, REAL = first_price(3), prices()["Li"][0]
assert round(THOUGHT, 1) == 33.7 and round(REAL, 2) == 5.39 and round(hill(3, 3)) == 22 and round(crowd(3, 2)[0], 4) == 2.6875
# the outer cloud: a function r exp(-zeta r / 2 a0) with the zeta that gives the measured price for n = 2, and 90 % of its charge
OUT = 2 * math.sqrt(REAL / 13.6057)
R = np.linspace(0, 60, 60001)


def ninety(density):
    """The radius (pm) of the ball that holds nine tenths of a cloud."""
    p = density * R ** 2
    s = np.cumsum(p) / p.sum()
    return 52.918 * float(R[np.searchsorted(s, 0.9)])


SMALL_LI, CORE, OUTER = ninety(np.exp(-2 * crowd(3, 3)[0] * R)), ninety(np.exp(-2 * crowd(3, 2)[0] * R)), ninety(R ** 2 * np.exp(-OUT * R))


@figure("q1-06-two-lithiums", size=(FULL, H), kind="drawing",
        alt="Left two bars for the price of the first electron: 33.7 electronvolts computed for the lithium that could be, 5.39 measured for the real one. Right the clouds to one scale: a small dark ball, and a small dark ball inside a wide pale one.")
def two(c):
    page(c, FULL, H)
    y0, k = 1.25, 4.4 / 34
    c.segment((0.3, y0), (4.3, y0), color=INK, width=0.8)
    for x, v, w, d, n in ((1.3, THOUGHT, "could be", "dashed", "33.7"), (3.3, REAL, "real", "solid", "5.39")):
        bar(c, x, y0, 1.0, k * v, KINETIC, 0.45, d)
        text(c, x, y0 + k * v, n, INK, "above", gap=3)
        text(c, x, y0, w, INK, "below", gap=4)
    text(c, 2.3, 0.35, "first electron, eV", INK, size="small")
    cm = 2.55 / OUTER
    y = 3.9
    x1, x2 = 6.5, 10.65
    for r, a, b, x in ((OUTER, 0.95, 0.68, x2), (CORE, 0.6, 0.15, x2), (SMALL_LI, 0.6, 0.15, x1)):
        for j in range(8):
            c.circle((x, y), cm * r * (1 - j / 8), n=80, color=None, fill=tint(SQUARE, a - (a - b) * j / 7), layer=BACK)
    for x in (x1, x2):
        nucleus(c, x, y, 0.05, words="")
    text(c, x1, y - 0.55, "three electrons", INK, "below", gap=2)
    text(c, x2, y - 0.55, "two electrons", INK, "below", gap=2)
    text(c, x2, y - 1.65, "one electron", INK)
    text(c, x1, 0.35, "could be", INK, size="small")
    text(c, x2, 0.35, "real", INK, size="small")
    c.segment((x1 - 0.5 * cm * 200, 1.35), (x1 + 0.5 * cm * 200, 1.35), color=GREY, width=1.6)
    text(c, x1, 1.35, "200 pm", GREY, "above", gap=3)
