"""P5, Chapter 6, fig:nmd-fermi. One line expected and two found for the dance in step of carbon dioxide."""

from _p5 import GREY, SHAKE, page
from _p5_06 import Axis

from chb.figlib import figure

PAIR, TWICE = (1285.40, 1388.15), 2 * 667.4
MIDDLE = sum(PAIR) / 2
assert round(MIDDLE, 1) == 1336.8 and round(TWICE, 1) == 1334.8


@figure("p5-06-fermi-pair-of-co2", size=(5.3, 2.35), kind="graph",
        alt="Two pictures on the same scale from 1420 on the left to 1250 on the right. Left, the expectation: a single line at 1337. Right, the finding: two lines at 1388 and 1285. A grey line marks their middle at 1336.8, and a dashed line marks twice the bend at 1334.8.")
def fermi(c):
    page(c, 5.3, 2.35)
    c.segment((6.73, 0.4), (6.73, 5.6), color="light", width=0.7)
    for left, words in ((0.7, "expected"), (7.4, "measured")):
        a = Axis(c, left, left + 5.4, 1420, 1250, 1.35)
        a.draw((1400, 1350, 1300))
        c.text((left + 2.7, 5.55), r"\strut " + words)
        if words == "expected":
            c.segment((a(MIDDLE), 1.35), (a(MIDDLE), 4.4), color=SHAKE, width=2.4)
            c.text((a(MIDDLE), 4.4), r"\strut one line", pos="above", size="small", gap=0)
        else:
            for p in PAIR:
                c.segment((a(p), 1.35), (a(p), 4.0), color="ink", width=2.4)
                c.text((a(p), 4.0), rf"\strut {p:.2f}", pos="above", size="small", gap=0)
            c.segment((a(MIDDLE), 1.35), (a(MIDDLE), 3.3), color=GREY, width=1.2)
            c.segment((a(TWICE), 1.35), (a(TWICE), 2.6), color=SHAKE, width=1.4, dash="dashed")
            c.text((a(MIDDLE) - 0.1, 3.05), r"\strut middle", pos="left", size="small", color="mutedtext", gap=0)
            c.text((a(TWICE) + 0.1, 2.35), r"\strut 2 bends", pos="right", size="small", color=SHAKE, gap=0)
            c.arrow((a(MIDDLE), 4.9), (a(PAIR[1]) - 0.0, 4.9), color=SHAKE, width=1.2)
            c.arrow((a(MIDDLE), 4.9), (a(PAIR[0]) + 0.0, 4.9), color=SHAKE, width=1.2)
