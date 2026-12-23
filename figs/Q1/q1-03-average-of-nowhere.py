"""Q1, Chapter 3, fig:ope-average-of-nowhere. Levels 1 and 2 with one average place, and the chance of the narrow band around it."""

from _q1_03 import FILL, INK, SQUARE, W90, frame, math, page, square, text, tint, under

from chb.figlib import figure

H = 2.25


def chance(j, a, b):
    g = lambda u: u - math.sin(2 * math.pi * j * u) / (2 * math.pi * j)
    return g(b) - g(a)


BAND = [chance(j, 0.45, 0.55) for j in (1, 2)]
assert [f"{100 * b:.1f}" for b in BAND] == ["19.8", "0.6"]


@figure("q1-03-average-of-nowhere", size=(W90, H), kind="graph",
        alt="Two graphs of the square of a function over a box, each with a narrow band around the middle and a mark at the middle. Level 1 has one hill, and the band lies at its top: 19.8 percent. Level 2 has two hills, "
            "and the band lies at the node between them: 0.6 percent.")
def nowhere(c):
    page(c, W90, H)
    for i, j in enumerate((1, 2)):
        x0 = 0.6 + 6.2 * i
        f = frame(c, (0, 1), (0, 2.15), (x0, 1.35, x0 + 4.7, 4.7))
        f.axes("x/L" if i else "", "", "", "", xticks=(0, 0.5, 1), yticks=(), over=0.25)
        c.path([f(0.45, 0), f(0.55, 0), f(0.55, 2.15), f(0.45, 2.15)], closed=True, color=None, fill=tint(INK, 0.9), layer=FILL)
        under(c, f, square(j), 0.45, 0.55, k=0.5)
        f.curve(square(j), 0, 1, color=SQUARE, width=1.8)
        x, y = f(0.5, 0)
        c.path([(x, y - 0.55), (x - 0.13, y - 0.8), (x + 0.13, y - 0.8)], closed=True, color=INK, fill=INK, width=0.5)
        text(c, x, 0.3, r"average $\langle x\rangle$", INK)
        text(c, x, 5.3, f"level {j}: {100 * BAND[i]:.1f} percent in the band", INK)
