"""O2, Chapter 14, fig:ser-chain-yield. A hundred chains as dots after 50 steps of 99 percent, the still picture of interactive/chain-yield."""

from _o2_14 import CENTRE, OUT, axes, np, page, tint, words

from chb.figlib import FULL, figure

H = 2.7
YIELD, STEPS = 99.0, 50


@figure("o2-14-chain-yield", size=(FULL, H), aspect="auto", kind="graph",
        alt="Left: a square of a hundred dots, 61 of them filled in teal and 39 empty with a brown edge. Right: a curve of the share of good chains against the number of steps for a "
            "yield of 99 percent, with a dot at 50 steps and 61 percent.")
def hundred(c):
    page(c, FULL, H)
    share = (YIELD / 100) ** STEPS
    good = round(100 * share)
    assert good == 61
    for k in range(100):
        p = (0.75 + 0.5 * (k % 10), 6.2 - 0.5 * (k // 10))
        c.circle(p, 0.19, n=40, color=CENTRE if k < good else OUT, fill=tint(CENTRE, 0.25) if k < good else "white", width=1.0)
    words(c, 3.0, 1.05, "61 of 100 chains are good", CENTRE)
    words(c, 3.0, 0.5, "one dot is one chain", "muted")

    def at(n, s):
        return 7.7 + 5.0 * n / 100, 1.5 + 4.3 * s

    axes(c, 7.7, 1.5, 13.1, 6.25)
    n = np.linspace(0, 100, 120)
    c.path(np.array([at(a, (YIELD / 100) ** a) for a in n]), color=CENTRE, width=1.7)
    c.path([at(STEPS, 0), at(STEPS, share), at(0, share)], color="muted", width=0.8, dash="dashed")
    c.circle(at(STEPS, share), 0.11, n=30, color=OUT, fill=OUT)
    words(c, at(STEPS, share)[0] + 0.2, at(STEPS, share)[1] + 0.3, "61 %", OUT, "right")
    for s in (0, 50, 100):
        words(c, 7.55, at(0, s / 100)[1], f"{s} %", pos="left")
        words(c, at(s, 0)[0], 1.12, str(s))
    words(c, 10.2, 0.6, "number of steps")
    words(c, 9.6, 6.5, "99 % in each step")
