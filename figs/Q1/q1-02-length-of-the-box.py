"""Q1, Chapter 2, fig:box-length-of-the-box, the still picture of interactive/length-of-the-box: the levels of three boxes."""

from _q1_02 import INK, KINETIC, MOST, TOTAL, frame, hard, level, page, text, upright

from chb.figlib import figure

H = 2.8
TOP = 6.4


@figure("q1-02-length-of-the-box", size=(MOST, H), kind="graph",
        alt="Three boxes of 0.8, 1.0 and 1.6 nanometres on one energy axis. The shortest box has levels at 0.59, 2.35 and 5.29 electronvolts, and the longest at 0.15, 0.59, 1.32, 2.35, 3.67 and 5.29. The "
            "levels move down and together when the box gets longer.")
def lengths(c):
    page(c, MOST, H)
    f = frame(c, (0, 10), (0, TOP), (1.2, 0.95, 11.7, 6.2))
    upright(c, f, (0, 2, 4, 6), grid=False)
    x = 2.0
    for length in (0.8, 1.0, 1.6):
        w = 2.1 * length
        hard(c, x, x + w, f(0, 0)[1], f(0, TOP)[1], w=0.2)
        for j in range(1, 9):
            e = level(j, length)
            if e < TOP:
                c.segment((x, f(0, e)[1]), (x + w, f(0, e)[1]), color=TOTAL, width=1.6)
                if j < 4:
                    text(c, x + w + 0.18, f(0, e)[1], str(j), INK, "right", gap=1)
        c.arrow((x + 0.4 * w, f(0, level(1, length))[1]), (x + 0.4 * w, f(0, level(2, length))[1]), color=KINETIC, width=1.0)
        text(c, x + w / 2, 0.5, f"{length:.1f} nm", INK)
        x += w + 1.1
