"""T3, Chapter 10, fig:lca-cradle-gate. One chain of processes with three lines round it."""

from _t3 import GREY, LINE, dotted_box, link, box, page, says, words
from _t3_10 import SHIRT

from chb.figlib import figure


@figure("t3-10-cradle-gate-grave", size=(5.3, 3.4), kind="drawing",
        alt="A chain of six boxes: field, mill, sewing, shop, use, end. A first dotted line goes round the sewing only, from gate to gate. A second one goes from the field to the shop, cradle to gate. A third one goes round all six, cradle to grave. The numbers for the shirt stand beside the second and the third: 3.35 and 4.26 kilograms.")
def fig(c):
    page(c, 5.3, 3.4)
    b = [box(c, 1.35 + 2.15 * k, 5.0, 1.6, 0.95, t) for k, t in enumerate(("field", "mill", "sewing", "shop", "use", "end"))]
    for p, q in zip(b, b[1:]):
        link(c, p, q)
    dotted_box(c, 4.72, 4.25, 6.58, 5.75)
    dotted_box(c, 0.38, 3.35, 8.75, 6.65)
    dotted_box(c, 0.13, 2.3, 13.2, 7.7)
    words(c, 5.65, 6.15, "gate to gate", colour=LINE)
    words(c, 0.6, 3.72, "cradle to gate", pos="right", colour=LINE)
    words(c, 0.4, 7.35, "cradle to grave", pos="right", colour=LINE)
    words(c, 8.55, 3.72, f"{SHIRT[0]:.2f} kg CO$_2$e", pos="left")
    words(c, 13.0, 7.35, f"{sum(SHIRT):.2f} kg CO$_2$e", pos="left")
    words(c, 6.73, 1.55, "The factor for clothing stops at the shop. The rest is our sum.")
    says(c, 13.2, 0.5, "computed for one shirt, 50 washes and 50 turns")
