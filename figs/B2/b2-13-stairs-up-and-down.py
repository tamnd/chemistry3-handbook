"""B2, Chapter 13, stairs up and down."""

from _b2_13 import DOWN, GREY, UP, WAY_DOWN, WAY_UP, page, words

from chb.figlib import FULL, figure

H = 3.1


@figure("b2-13-stairs-up-and-down", size=(FULL, H), kind="energy-profile",
        alt="Two stairs side by side on one scale in kilojoules per mole. Left, from glucose to pyruvate: down by 29.5, by 19.8, a nearly level part of 5.3, and down by 59.0, to -113.7. Right, from pyruvate to glucose: down by 34.8, up by 5.3, down by 27.6 and by 17.8, to -74.9.")
def f(c):
    page(c, FULL, H)
    low, high = -125, 10
    y0, y1 = 0.55, 6.9

    def y(g):
        return y0 + (g - low) / (high - low) * (y1 - y0)

    c.segment((1.15, y0), (1.15, y1), color="ink", width=1.0)
    for g in range(-120, 1, 20):
        c.segment((1.05, y(g)), (13.2, y(g)), color="#E3E6EA", width=0.6)
        words(c, 0.95, y(g), str(g).replace("-", "−"), pos="left")
    words(c, 0.2, 7.35, "Gibbs energy, kJ/mol for one glucose", pos="right")
    for x, ink, head, way, order in ((1.4, DOWN, "glucose to pyruvate", WAY_DOWN, ("top", "middle", "shared", "bottom")),
                                     (7.5, UP, "pyruvate to glucose", WAY_UP, ("bottom", "shared", "middle", "top"))):
        w, g = 1.13, 0.0
        words(c, x + 2.8, y(5), head, ink)
        for k, part in enumerate(order):
            c.segment((x + k * w, y(g)), (x + (k + 1) * w, y(g)), color=ink, width=2.2)
            n = g + way[part]
            if part == "shared":
                c.segment((x + (k + 1) * w, y(g)), (x + (k + 1) * w, y(n)), color=GREY, width=1.6)
                words(c, x + (k + 1) * w + 0.12, y(max(g, n)) + 0.24, f"{way[part]:+.1f}".replace("-", "−"), GREY, pos="right")
            else:
                c.arrow((x + (k + 1) * w, y(g)), (x + (k + 1) * w, y(n)), color=ink, width=1.6)
                words(c, x + (k + 1) * w + 0.12, y((g + n) / 2), f"{way[part]:.1f}".replace("-", "−"), ink, pos="right")
            g = n
        assert abs(g - way["all"]) < 0.15
        c.segment((x + 4 * w, y(g)), (x + 5 * w, y(g)), color=ink, width=2.2)
        words(c, x + 4.5 * w, y(g) - 0.28, f"{way['all']:.1f}".replace("-", "−"), ink)
