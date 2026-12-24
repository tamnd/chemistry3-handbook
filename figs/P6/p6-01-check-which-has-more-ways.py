"""P6, Chapter 1, fig:thr-check-more-ways. The question: four distributions of five marked things over three states."""

from _p6_01 import FULL, GREY, SMALL, named, page, words

from chb.figlib import figure


@figure("p6-01-check-which-has-more-ways", size=(FULL, 2.35), kind="drawing",
        alt="Four panels A to D, each with three trays and five things with the names a to e. A: three in the "
            "first tray and two in the second. B: all five in the first tray. C: two, two and one. D: four and "
            "one.")
def f(c):
    page(c, FULL, 2.35)
    for i, groups in enumerate((("abd", "ce", ""), ("abcde", "", ""), ("ae", "bd", "c"), ("abce", "d", ""))):
        x0 = 0.15 + 3.38 * i
        words(c, x0 + 1.5, 5.45, "ABCD"[i])
        for s, g in enumerate(groups):
            x = x0 + 1.02 * s
            c.path([(x, 4.3), (x, 1.2), (x + 0.9, 1.2), (x + 0.9, 4.3)], width=1.0)
            c.text((x + 0.45, 1.15), f"{s + 1}", pos="below", size=SMALL, tick=True)
            for k, name in enumerate(g):
                named(c, x + 0.45, 1.5 + 0.55 * k, name, r=0.22)
    words(c, 6.7, 0.3, "state 1, 2 and 3", color=GREY)
