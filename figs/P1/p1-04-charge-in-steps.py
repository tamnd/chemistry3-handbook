"""P1, Chapter 4, fig:nuc-charge-in-steps. The charge of drop 14 of millikan1913 (Table VI) at eighteen rises, one after
the other: (1/fall time + 1/rise time) divided by the mean step of the table, 0.006844 for each second."""

from _p1_04 import CHARGE14, NEG, RISE14

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p1-04-charge-in-steps", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="A graph of the charge of one drop of oil at eighteen rises, one after the other, in units of one charge. The "
            "dots sit on the lines of whole numbers: 11, 16, 16, 11, 11, 11, 10, 10, 10, 16, 17, 17, 8, 14, 14, 10, 9 and "
            "8. No dot is between two lines. The time of the rise is written at some dots: 46.2 seconds at 11, 17.9 "
            "seconds at 16 and 730 seconds at 8.")
def charge_in_steps(c):
    f = ph.Frame(c, (0, 19), (6.5, 18))
    f.axes("", "", xticks=[1, 5, 10, 15, 18], yticks=range(8, 18, 2), grid=False, over=(0.3, 0.3))
    for y in range(7, 18):
        c.segment((0, y), (18.7, y), color="muted", width=0.25)
    c.path([(i, q) for i, q in enumerate(CHARGE14, 1)], color=NEG, width=0.5, dash="dotted")
    c.points([(i, q) for i, q in enumerate(CHARGE14, 1)], color=NEG, r=2.3)
    for i, pos in ((1, "below"), (2, "above"), (7, "below"), (13, "below"), (11, "above")):
        t = RISE14[i - 1]
        c.text((i, CHARGE14[i - 1]), f"{t:.0f} s" if t > 100 else f"{t:.1f} s", pos=pos, gap=4, size="footnotesize")
    c.text((9.3, 6.5), "rise of the drop, in order", pos="below", gap=18)
    c.text((0.1, 18.1), "charge of the drop, in units", pos="above right", gap=1)
