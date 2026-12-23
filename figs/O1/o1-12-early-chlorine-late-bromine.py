"""O1, Chapter 12, fig:rad-early-late. The first step on propane with chlorine and with bromine: two pairs of hills."""

from _o1_12 import KIND, KJ, words

from chb.figlib import FULL, figure, reactions

H = 2.9
HX = {"chlorine": 431.6, "bromine": 366.3}
PASS = {"chlorine": (14, 10), "bromine": (64, 55)}              # primary, secondary; the differences 4 and 9 are from malik2026, the heights are drawn


@figure("o1-12-early-chlorine-late-bromine", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Two panels with one energy scale. Chlorine: both curves go over a low pass near the start and end below it, at minus 9 and minus 19; the "
            "passes differ by 4. Bromine: both curves climb to a high pass near the end and stay high, at plus 57 and plus 47; the passes differ by 9.")
def early_and_late(c):
    c.view(0, 2.54 * FULL, -2.6, 2.54 * H - 2.6)               # the zero of the energy is the height 0
    for side, (name, xs) in enumerate((("chlorine", (1.6, 2.75, 5.1)), ("bromine", (8.2, 10.7, 11.9)))):
        for k, kind in enumerate(("primary", "secondary")):
            end = KJ[kind + "-H"] - HX[name]
            f = reactions.profile(c, [0, PASS[name][k], end], height=5.0, low=-32, high=76, xs=xs, half=0.35, color=KIND[kind], axes=k == 0,
                                  dash="solid" if k == 0 else "dashed")
            p = f.at(2)
            t = "$%+.0f$" % end
            words(c, p[0] + 0.45, p[1], t, KIND[kind], pos="right")
            if side == 0:
                y = 3.05 - 0.5 * k
                c.path([(2.3, y), (3.0, y)], color=KIND[kind], width=1.2, dash="solid" if k == 0 else "dashed")
                words(c, 3.15, y, kind, KIND[kind], pos="right")
        words(c, (xs[0] + xs[2]) / 2, 4.35, name)
