"""Q2, Chapter 6, fig:ens-check-which-wave. Check question: the 36 waves of bent butane."""

from _q2_06 import FULL, GREY, SMALL, figure, page, words
from _q2_06_runs import gas

H = 1.9
LIST = gas("butane-gauche")["waves"]
assert len(LIST) == 36


@figure("q2-06-check-which-wave-to-doubt", size=(FULL, H), kind="drawing",
        alt="ALT")
def f(c):
    page(c, H)
    c.segment((0.3, 4.5), (13.1, 4.5), width=1.1)
    for i, w in enumerate(LIST):
        words(c, 1.5 + 1.42 * (i % 9), 4.05 - 0.75 * (i // 9), f"{w:.0f}", pos="left")
    c.segment((0.3, 1.3), (13.1, 1.3), width=1.1)
    words(c, 6.73, 0.6, r"the 36 waves of bent butane in cm$^{-1}$, B3LYP-D4 and def2-SVP", size=SMALL, color=GREY)
