"""P4, Chapter 3, fig:hon-last-points-shout. What is left over after two lines through ln c of run 26."""

from _p4_03 import C26, FORWARD, FULL, K1, NOTE1, T26, USED, WLINE, frame, math, page, zero

from chb.figlib import figure

assert round(NOTE1.r[-1], 3) == 0.031 and f"{K1:.4f}" == "0.0900"
W = (C26 / C26[0]) ** 2


@figure("p4-03-last-points-shout", size=(FULL, 2.2), kind="graph",
        alt="Two plots of residuals of ln c against the time, with one scale. Left, all dots have the same size; they form a bow, and the last one "
            "lies at plus 0.03. Right, the dots shrink with their weight; the early ones lie at zero, and the last, a tiny one in a ring, lies "
            "at plus 0.07.")
def shout(c):
    page(c, FULL, 2.2)
    for x0, res, sizes, name, colour in ((1.25, NOTE1.r, [2.6] * 16, "equal votes, k = 0.0900", USED),
                                         (8.05, WLINE.r, [max(0.75, 3.6 * math.sqrt(w)) for w in W], "earned votes, k = 0.0914", FORWARD)):
        f = frame(c, (0, 40), (-0.04, 0.1), (x0, 0.95, x0 + 4.6, 4.6))
        f.axes("t", "", "", xticks=(0, 10, 20, 30, 40), yticks=(-0.04, 0, 0.04, 0.08), over=0.2,
               yticklabels=("-0.04", "0", "0.04", "0.08"))
        zero(c, f)
        for t, r, s in zip(T26, res, sizes, strict=True):
            c.segment(f(t, 0), f(t, r), color="muted", width=0.5)
            c.point(f(t, r), color=colour, r=s)
        c.circle(f(38, res[-1]), 0.17, width=0.8)
        c.text(f(20, 0.088), "t in minutes", pos="center", color="muted") if x0 > 5 else None
        c.text((x0 - 0.3, 5.3), name, pos="right", gap=0, color=colour)
    c.text((1.45, 4.75), "residual of the logarithm", pos="right", gap=0, color="muted")
