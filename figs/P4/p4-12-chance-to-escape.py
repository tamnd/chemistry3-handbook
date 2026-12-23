"""P4, Chapter 12, fig:cro-escape. The chance to part for ever, p = 1 - d/r0, against the start r0 in units of d."""

from _p4_12 import WAY, WIDE, frame, page

from chb.figlib import figure


def p(x):
    return 1 - 1 / x


@figure("p4-12-chance-to-escape", size=(WIDE, 2.4), kind="graph",
        alt="A curve that starts at zero where the distance is one touching distance, rises steeply, passes 0.5 at two and 0.9 at ten, and gets flat below "
            "the dashed line at 1.")
def escape(c):
    page(c, WIDE, 2.4)
    f = frame(c, (0, 12), (0, 1), (1.6, 1.0, 10.1, 5.3))
    f.axes("r_0/d", "p", "", "", xticks=(0, 1, 2, 4, 6, 8, 10, 12), yticks=(0, 0.5, 1), yticklabels=["0", "0.5", "1"])
    f.curve(((0, 12), (1, 1)), color="muted", width=0.9, dash="dashed")
    f.curve(p, 1, 12, color=WAY, width=2.0)
    assert p(2) == 0.5 and abs(p(10) - 0.9) < 1e-12 and abs(p(3) - 0.67) < 0.004
    for x, words in ((2, "half of the pairs part"), (10, "nine of ten part")):
        f.point(x, p(x), color=WAY, r=2.4)
        c.text(tuple(f(x, p(x)) + (0.15, -0.35)) if x == 2 else tuple(f(x, p(x)) + (0, -0.4)), words, pos="right" if x == 2 else "below", gap=0)
    c.text(tuple(f(1, 0) + (0.2, 0.28)), "touch", pos="right", gap=0, color="muted")
