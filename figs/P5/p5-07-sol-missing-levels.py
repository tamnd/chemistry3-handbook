"""P5, Chapter 7, fig:ram-sol-comb. Turning levels and comb of carbon dioxide with two equal ends and with one heavy end."""

from _p5 import GREY, STRUT, TURN, page, says
from _p5_07 import comb

from chb.figlib import figure

EVEN, ALL = 0.3903, 0.3683


@figure("p5-07-sol-missing-levels", size=(5.3, 3.2), kind="drawing",
        alt="Left, two equal ends: levels only for J 0, 2, 4 and 6, with arrows of two steps, and the missing odd levels dotted. Its comb begins three quarters of a step from the lamp, with five lines up to 15. Right, one end is oxygen-18: all levels from 0 to 6, and a comb with twice as many lines, which begins one and a half steps from the lamp.")
def levels(c):
    page(c, 5.3, 3.2)
    for left, b, weights, name in ((0.7, EVEN, (1, 0), "$^{16}$O, C, $^{16}$O"), (7.4, ALL, (1, 1), "$^{16}$O, C, $^{18}$O")):
        fy = lambda j: 3.5 + 0.088 * j * (j + 1) * b / EVEN
        c.text((left + 2.6, 7.75), STRUT + name)
        for j in range(7):
            there = weights[j % 2]
            c.segment((left, fy(j)), (left + 4.6, fy(j)), color="ink" if there else GREY, width=1.3 if there else 0.7, dash="solid" if there else "dotted")
            if j >= 2:
                c.text((left + 4.7, fy(j)), str(j), pos="right", size="small", gap=0, color="ink" if there else "mutedtext")
        c.text((left + 5.1, fy(3)), "$J$", pos="right", size="small", gap=0)
        n = 0
        for j in range(5):
            if weights[j % 2]:
                x = left + 0.6 + (1.3 if weights[1] == 0 else 0.8) * n
                c.arrow((x, fy(j)), (x, fy(j + 2)), color=TURN, width=1.3)
                n += 1
        fx = lambda s: left + s / 16 * 5.0
        c.segment((left, 1.25), (left + 5.1, 1.25), width=0.8)
        c.segment((left, 1.25), (left, 2.75), color=GREY, width=3.4)
        for _, s, h in comb(b, *weights, nm=532):
            if 0 < s < 16:
                c.segment((fx(s), 1.25), (fx(s), 1.25 + 0.55 + 0.9 * h), color=TURN, width=1.6)
        for t in (0, 5, 10, 15):
            c.segment((fx(t), 1.25), (fx(t), 1.15), width=0.8)
            c.text((fx(t), 1.13), STRUT + str(t), pos="below", size="small", gap=0)
    c.text((6.7, 0.72), STRUT + "Raman shift in cm$^{-1}$", pos="below", size="small", gap=0)
    says(c, 13.2, 0.3, "computed")
