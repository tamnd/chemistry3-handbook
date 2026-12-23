"""Q1, Chapter 14, fig:mis-lengths-on-trial. The computed length of five bonds minus the measured one."""

from _q1_14 import BETTER, INK, MOST, ONE, WALL, bonds, frame, name, number, page, text

from chb.figlib import figure

H = 2.7


@figure("q1-14-lengths-on-trial", size=(MOST, H), kind="graph",
        alt="For five molecules the error of the computed length in picometres. One determinant is always too short: hydrogen by 0.7, nitrogen by 3, carbon monoxide by 2.4, hydrogen fluoride by 1.9, fluorine by 8. Coupled clusters lie within half a picometre of the zero line.")
def lengths(c):
    page(c, MOST, H)
    f = frame(c, (0, 5), (-9.5, 1.5), (1.3, 0.35, 11.7, 5.9))
    f.axes("", "", xticks=(), yticks=(-8, -6, -4, -2, 0), yticklabels=["$-8$", "$-6$", "$-4$", "$-2$", "0"], xat=0, over=(0.1, 0.15))
    b = bonds()
    for i, m in enumerate(("H2", "HF", "CO", "N2", "F2")):
        one, cc, true = b[m]["length"]
        assert -9 < one - true < 0 and abs(cc - true) < 0.6
        p, q, z = f(i + 0.42, one - true), f(i + 0.62, cc - true), f(i + 0.42, 0)
        c.segment(z, p, color=ONE, width=1.4, dash="dashed")
        c.path([(p[0] - 0.13, p[1] - 0.13), (p[0] + 0.13, p[1] - 0.13), (p[0] + 0.13, p[1] + 0.13), (p[0] - 0.13, p[1] + 0.13)], closed=True, color=ONE, fill="white", width=1.4)
        c.circle(q, 0.13, n=40, color=BETTER, fill=BETTER)
        text(c, *p, number(one - true), INK, "below", gap=6)
        text(c, *f(i + 0.52, 0.85), name(m), INK, size="small")
    c.path([(1.9, 1.85), (2.16, 1.85), (2.16, 2.11), (1.9, 2.11)], closed=True, color=ONE, fill="white", width=1.4)
    text(c, 2.3, 1.98, "one determinant", INK, "right", gap=0)
    c.circle((2.03, 1.35), 0.13, n=40, color=BETTER, fill=BETTER)
    text(c, 2.3, 1.35, "coupled clusters", INK, "right", gap=0)
    text(c, 0.15, 6.5, "computed length minus measured length, in pm", INK, "right", gap=0)
