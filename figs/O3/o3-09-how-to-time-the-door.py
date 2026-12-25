"""O3, Chapter 9, fig:cuh-how-to-time-the-door. Three measurements that compare the door with the exits."""

from _o3_09 import GREY, INKS, PA, PB, model, np, page, peaks, pl, ratio, say, shape, two
from _o3_ideas import box

from chb.figlib import FULL, figure


@figure("o3-09-how-to-time-the-door", size=(FULL, 2.75), kind="graph",
        alt="Three frames. Melt two peaks: three spectra over each other, two peaks in the cold, one broad hump, one sharp peak in the "
            "warm. Change the partner: the ratio of the products against the amount of the partner, flat for a wide door and falling for a "
            "narrow one. Start with one shape: shape A alone at the start, and the products from it and from the mixture are compared.")
def views(c):
    page(c, FULL, 2.75)
    (a, y0, w, h), (b, _, _, _), (d, _, _, _) = two(c, 0.1, 0.9, 13.2, 5.35, ["melt two peaks", "change the partner", "start with one shape"], between=0.35)


    def line(x, k, gap=2.0, r2=0.12):
        """The shape of the signal of two equal places at -1 and 1 with the exchange k and a width of its own."""
        p, q = 1j * (x - gap / 2) + r2, 1j * (x + gap / 2) + r2
        return (0.5 * (p + q + 4 * k) / (p * q + k * (p + q))).real


    for i, (k, words) in enumerate(((0.02, "cold"), (1.0, ""), (25, "warm"))):
        base = y0 + 0.55 + 1.5 * i
        xs = np.linspace(-3, 3, 240)
        ys = [line(x, k) for x in xs]
        c.path([(a + w / 2 + 0.6 * x, base + 1.15 * v / max(max(ys), 1.4)) for x, v in zip(xs, ys, strict=True)], color=("#1D4ED8", INKS[2], "#B45309")[i], width=1.3)
        say(c, a + 0.15, base + 0.35, words, pos="right", color="mutedtext")
    f = pl.Frame(c, (0, 5), (0, 11), box=(b + 0.45, y0 + 0.75, b + w - 0.3, y0 + h - 0.6))
    f.axes("", "", "", "", xticks=(), yticks=(), grid=False, over=0.1)
    f.curve(lambda x: 9.6, 0.4, 4.8, color="#0F6868", width=1.6)
    f.curve(lambda x: 9.2 * (1 + 0.03 * x * x) / (1 + 0.6 * x * x), 0.4, 4.8, color=INKS[1], width=1.6, dash="dash dot")
    say(c, b + w - 0.25, f(0, 8.6)[1], "wide", pos="left", color="#0F6868")
    say(c, b + w - 0.25, f(0, 2.4)[1], "narrow", pos="left", color=INKS[1])
    say(c, b + 0.2, y0 + h - 0.25, "ratio", pos="right", color="mutedtext")
    say(c, b + w / 2, y0 + 0.35, "amount of partner", color="mutedtext")
    for i, (dots, words) in enumerate((("AAAA", "pure A"), ("AAAB", "mixture"))):
        y = y0 + h - 0.6 - 1.75 * i
        for j, s in enumerate(dots):
            shape(c, d + 0.38 + 0.66 * (j % 2), y + 0.02 - 0.5 * (j // 2), s, 0.15)
        say(c, d + 0.75, y - 0.95, words, color="mutedtext")
        c.arrow((d + 1.55, y - 0.25), (d + 2.35, y - 0.25), color=GREY, width=1.1)
        say(c, d + 3.2, y - 0.25, PA + " : " + PB)
    say(c, d + w / 2, y0 + 1.05, "same ratio: wide door")
    say(c, d + w / 2, y0 + 0.5, "not the same: narrow door")
    model(c, 13.3, 0.3)
