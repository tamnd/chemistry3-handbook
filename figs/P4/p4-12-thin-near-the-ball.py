"""P4, Chapter 12, fig:cro-thin. The concentration of B round a perfect partner, c(r) = c (1 - d/r)."""

from _p4_12 import B_COL, FILL, WIDE, frame, page, tint

from chb.figlib import figure


def share(x):
    return 1 - 1 / x


@figure("p4-12-thin-near-the-ball", size=(WIDE, 2.4), kind="graph",
        alt="A curve of the concentration of B against the distance from A. It is zero at the touching distance d, one half of the far value at 2 d, "
            "nine tenths at 10 d, and comes near the dashed line of the far value. The room from zero to d is shaded for A and B in touch.")
def thin(c):
    page(c, WIDE, 2.4)
    f = frame(c, (0, 12), (0, 1), (1.6, 1.0, 10.1, 5.3))
    c.polygon([f(0, 0), f(1, 0), f(1, 1), f(0, 1)], color=None, fill=tint("#64748B", 0.8), layer=FILL)
    f.axes("r/d", "c(r)/c", "", "", xticks=(0, 1, 2, 4, 6, 8, 10, 12), yticks=(0, 0.5, 1), yticklabels=["0", "0.5", "1"])
    f.curve(((1, 12), (1, 1)), color="muted", width=0.9, dash="dashed")
    f.curve(share, 1, 12, color=B_COL, width=2.0)
    assert share(2) == 0.5 and abs(share(3) - 2 / 3) < 1e-12
    for x, words in ((2, "half of the B is missing"), (10, "one tenth is missing")):
        f.point(x, share(x), color=B_COL, r=2.4)
        c.text(tuple(f(x, share(x)) + ((0.15, -0.35) if x == 2 else (0, -0.4))), words, pos="right" if x == 2 else "below", gap=0)
