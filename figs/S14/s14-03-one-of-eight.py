"""S14, Chapter 3, fig:brg-one-of-eight. One ball between eight boxes, between four, and between two."""

from _s14_03 import STRUT, View, cube, ion, page, tint

from chb.figlib import FULL, figure

GREY = "#6B7280"


@figure("s14-03-one-of-eight", size=(FULL, 2.35), kind="crystal",
        alt="Three groups of boxes around one ball. Around a ball on a corner there are eight boxes, around a ball on an edge four, and around a ball on a face two. In each group one box is tinted, and the shares are 1/8, 1/4 and 1/2.")
def one_of_eight(c):
    page(c, FULL, 2.35)
    # the middle of each group is the ball; the boxes reach from -1 to 1 where the ball is shared
    groups = (((-1, 1), (-1, 1), (-1, 1), False, "corner", r"\frac{1}{8}"), ((-1, 1), (-0.5, 0.5), (-1, 1), True, "edge", r"\frac{1}{4}"),
              ((-1, 1), (-0.5, 0.5), (-0.5, 0.5), False, "face", r"\frac{1}{2}"))
    for k, (xs, ys, zs, plus, words, share) in enumerate(groups):
        v = View(2.3 + 4.45 * k, 3.45, 1.02, az=24, el=20)
        cuts = [[lo, 0, hi] if hi == 1 else [lo, hi] for lo, hi in (xs, ys, zs)]
        lit = ((cuts[0][-2], cuts[1][0], cuts[2][-2]), (cuts[0][-1], cuts[1][1], cuts[2][-1]))
        cube(c, v, *lit, colour="#B45309", width=0.8, fill=tint("#B45309", 0.8), hidden=False)
        for u in cuts[1]:
            for w in cuts[2]:
                c.segment(v((xs[0], u, w)), v((xs[1], u, w)), color=GREY, width=0.7)
        for t in cuts[0]:
            for w in cuts[2]:
                c.segment(v((t, ys[0], w)), v((t, ys[1], w)), color=GREY, width=0.7)
            for u in cuts[1]:
                c.segment(v((t, u, zs[0])), v((t, u, zs[1])), color=GREY, width=0.7)
        ion(c, *v((0, 0, 0)), plus, 0.24 if plus else 0.34, sign=True)
        c.text((v.x - 0.35, 0.65), STRUT + "on a " + words + ":", pos="center") if words != "edge" else c.text((v.x - 0.35, 0.65), STRUT + "on an edge:", pos="center")
        c.label((v.x + 0.95, 0.65), share, pos="center", size="large")
