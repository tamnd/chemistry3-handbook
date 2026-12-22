"""F1, Chapter 10, fig:wav-ghost. The wrong picture of an imaginary number, and the right one."""

from _f1_10 import FIRST, SECOND, SUM

from chb.figlib import FULL, figure

assert (1 + 0j) * 1j == 1j


@figure("f1-10-imaginary-is-nothing", size=(FULL, 2.2), kind="drawing",
        alt="Left, crossed out: a number line with the point 1 and above it a pale ghost with the letter i. Right: a plane with an arrow to the right "
            "marked 1 and an arrow up marked i, and a curved arrow from the first to the second marked a quarter turn.")
def ghost(c):
    c.path([(0, 0), (5.4, 0)], width=0.9, arrow="->")
    for x, w in ((1, "0"), (3, "1")):
        c.segment((x, -0.12), (x, 0.12), width=0.9)
        c.text((x, -0.1), w, pos="below", gap=4)
    body = [(1.9, 1.0), (1.9, 2.3), (2.05, 2.75), (2.5, 3.0), (2.95, 2.75), (3.1, 2.3), (3.1, 1.0), (2.8, 1.25), (2.5, 1.0), (2.2, 1.25), (1.9, 1.0)]
    c.path(body, color="muted", width=1.1, dash="dashed")
    for x in (2.3, 2.7):
        c.circle((x, 2.45), 0.09, color="muted", width=1.0)
    c.label((2.5, 1.75), r"\mathrm{i}\,?", color="muted")
    c.segment((0.4, 3.3), (4.8, -0.5), color=SECOND, width=1.2)
    c.text((2.6, 4.0), "(a) a number that is not there", pos="center", gap=0)
    c.path([(8.0, 0.5), (13.2, 0.5)], width=0.6, color="muted")
    c.path([(10.0, -0.6), (10.0, 3.2)], width=0.6, color="muted")
    c.arrow((10, 0.5), (12, 0.5), color=FIRST, width=1.8)
    c.arrow((10, 0.5), (10, 2.5), color=SECOND, width=1.8)
    c.text((12, 0.5), "1", pos="below", gap=5, color=FIRST)
    c.label((10, 2.5), r"\mathrm{i}", pos="left", gap=6, color=SECOND)
    c.path([(11.15, 0.65), (11.06, 0.98), (10.81, 1.31), (10.48, 1.56), (10.15, 1.65)], color=SUM, width=1.1, arrow="->")
    c.text((11.1, 1.5), "a quarter turn", pos="right", gap=3, color=SUM)
    c.text((10.8, 4.0), "(b) a number beside the line", pos="center", gap=0)
    c.view(-0.4, 14.6, -0.9, 4.4)
