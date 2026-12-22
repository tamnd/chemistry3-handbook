"""F3, Chapter 4, fig:tru-order-mixed. Eight measurements in three orders while the zero climbs."""

from _f3_04 import LATER, MEAN, READ

from chb.figlib import FULL, figure, tint

ORDERS = (("AAAABBBB", "0.8 mg"), ("ABABABAB", "0.2 mg"), ("ABBABAAB", "0 mg"))
STEP = 0.2
for _order, _words in ORDERS:
    _place = {k: [i for i, q in enumerate(_order, 1) if q == k] for k in "AB"}
    _gap = STEP * (sum(_place["B"]) - sum(_place["A"])) / 4
    assert abs(_gap - float(_words.split()[0])) < 1e-9


@figure("f3-04-order-mixed", size=(FULL, 2.0), kind="drawing",
        alt="Three staircases of eight steps, each step marked A or B. In the order AAAABBBB all B stand on the high steps, and B "
            "seems 0.8 milligrams heavier. In the order ABABABAB it is 0.2. In the order ABBABAAB both letters have the same mean "
            "height, and the false difference is zero.")
def order_mixed(c):
    for i, (order, gap) in enumerate(ORDERS):
        x0 = 7.0 * i
        for k, kind in enumerate(order):
            colour = READ if kind == "A" else LATER
            x, h = x0 + 0.72 * k, 0.38 * (k + 1)
            c.path([(x, 0), (x + 0.66, 0), (x + 0.66, h), (x, h)], closed=True, color=colour, fill=tint(colour, 0.72), width=0.7)
            c.text((x + 0.33, -0.26), kind, pos="center", color=colour)
        for kind, colour in (("A", READ), ("B", LATER)):
            m = 0.38 * sum(k for k, q in enumerate(order, 1) if q == kind) / 4
            off = 0.06 if i == 2 and kind == "B" else 0
            c.segment((x0 - 0.15, m - off), (x0 + 5.85, m - off), color=colour, width=1.1, dash="dashed")
        c.text((x0 + 2.85, -0.85), "B seems heavier by" if i < 2 else "false difference", pos="center")
        c.text((x0 + 2.85, -1.35), gap, pos="center", color=MEAN)
    c.text((-0.15, 3.75), "error of each measurement; the dashed lines are the means of A and of B", pos="right", gap=0)
