"""O1, Chapter 5, fig:trn-three-valleys. The weights of the three shapes of butane at 25 °C, and their shares."""

from _o1_05 import BUTANE, CENTRE, DEAR, GAUCHE, SHARE, circle, page, tint, weights, words

from chb.figlib import WIDE, figure

COLOURS = "real"
H = 2.05
W = weights((0, GAUCHE, GAUCHE))
assert [round(float(w), 2) for w in W] == [1.0, 0.22, 0.22] and [round(100 * float(s)) for s in SHARE] == [70, 15, 15]


@figure("o1-05-three-valley-shares", size=(WIDE, H), aspect="auto", kind="drawing",
        alt="One bar in three parts: 70 percent anti, 15 percent gauche at plus 60 degrees and 15 percent gauche at minus 60 "
            "degrees. The circle of each shape stands above its part, with the weights 1.00, 0.22 and 0.22.")
def three_valleys(c):
    page(c, WIDE, H)
    x = 0.4
    for s, w, angle, name, ink in zip(SHARE, W, (180, 60, 300), ("anti", "gauche", "gauche"), (CENTRE, DEAR, DEAR), strict=True):
        wide = float(s) * 10.0
        c.polygon([(x, 0.3), (x + wide, 0.3), (x + wide, 1.15), (x, 1.15)], fill=tint(ink, 0.75), color=ink, width=0.9)
        mid = x + wide / 2
        words(c, mid, 0.72, f"{100 * s:.0f}\\%", color=ink)
        words(c, mid, 2.0, f"${w:.2f}$")
        words(c, mid, 1.5, name)
        up = mid + {180: 0, 60: -0.65, 300: 0.2}[angle]
        c.segment((up, 2.6), (mid, 2.3), color="muted", width=0.7)
        circle(c, (up, 3.85), *BUTANE, angle, r=0.33, reach=0.72)
        x += wide
