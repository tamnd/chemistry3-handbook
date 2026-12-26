"""Q1, Chapter 14, fig:mis-error-orbital-photographed. A camera in front of an orbital is crossed out; beside it two states with an electron between them."""

from _q1_14 import GREY, INK, KINETIC, MINUS, MOST, PLUS, SQUARE, cloud, cross, electron, math, np, nucleus, page, text, tint

from chb.figlib import figure

H = 2.2


@figure("q1-14-error-orbital-photographed", size=(MOST, H), kind="drawing",
        alt="Left a camera in front of an orbital with two lobes, crossed out. Right a molecule before and after, with an arrow between them and an electron that leaves.")
def photo(c):
    page(c, MOST, H)
    y = 3.1
    c.rounded_rect(0.6, y - 0.7, 2.3, y + 0.6, 0.12, color=INK, fill=tint(GREY, 0.7), width=1.0)
    c.path([(1.1, y + 0.6), (1.25, y + 0.9), (1.75, y + 0.9), (1.9, y + 0.6)], closed=True, color=INK, fill=tint(GREY, 0.7), width=1.0)
    c.path([(2.3, y - 0.35), (2.75, y - 0.45), (2.75, y + 0.4), (2.3, y + 0.3)], closed=True, color=INK, fill=tint(GREY, 0.45), width=1.0)
    for s, col, words in ((1, PLUS, "+"), (-1, MINUS, r"$-$")):
        t = np.linspace(-math.pi / 2, math.pi / 2, 50)
        c.path([(4.2 + 0.62 * math.sin(2 * a) * 0.75, y + s * 1.35 * math.cos(a) ** 1.4) for a in t], closed=True, color=col, fill=tint(col, 0.75), width=0.9)
        text(c, 4.2, y + 0.75 * s, words, INK)
    cross(c, 0.6, y - 1.45, 4.9, y + 1.45)
    text(c, 2.75, 0.6, "a photograph of an orbital", INK, size="small")
    for x in (7.0, 11.0):
        cloud(c, x, y, 0.95, SQUARE)
        nucleus(c, x, y, 0.12, words="")
    text(c, 7.0, y - 1.35, "before", INK)
    text(c, 11.0, y - 1.35, "after", INK)
    c.arrow((8.1, y), (9.9, y), color=INK, width=1.5)
    c.arrow((9.0, y + 0.12), (9.0, y + 0.95), color=KINETIC, width=1.2)
    electron(c, 9.0, y + 1.17, 0.17, INK)
    text(c, 9.0, 0.6, "two states, compared", INK, size="small")
