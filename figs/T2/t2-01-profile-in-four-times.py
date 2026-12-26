"""T2, Chapter 1, fig:stw-profile-in-four-times. The profile of sugar in a closed cup of 8 cm after 1, 7, 20 and 71 days,
when all sugar lay at the bottom."""

from _t2 import GREY, MOLECULES, SUGAR, WATER, says, words
from _t2_01 import DAY, closed, graph, page

from chb.figlib import FULL, figure


@figure("t2-01-profile-in-four-times", size=(FULL, 3.3), kind="graph",
        alt="Four curves of concentration against the height in a cup. After 1 day the sugar is in the lowest 3 centimetres. After 7 "
            "days it reaches the top with a trace. After 20 days the top has half of the final value. After 71 days the line is "
            "almost upright at 1.")
def views(c):
    page(c, FULL, 3.3)
    g = graph(c, (1.3, 1.5, 9.7, 7.1), (0, 7), (0, 8), [0, 1, 2, 3, 4, 5, 6, 7], [0, 2, 4, 6, 8], "concentration, as a share of that at the end",
            "height in the cup in cm")
    c.segment(g(1, 0), g(1, 8), color=GREY, width=1.0, dash="dashed")
    KINDS = ((1, SUGAR, "solid"), (7, WATER, "solid"), (20, MOLECULES, "dashed"), (71, "ink", "solid"))
    for i, (d, ink, dash) in enumerate(KINDS):
        c.path([g(closed(z / 1000, d * DAY), z / 10) for z in range(0, 81)], color=ink, width=1.9, dash=dash)
        y = 6.3 - 0.95 * i
        c.segment((10.1, y), (10.7, y), color=ink, width=1.9, dash=dash)
        top = 100 * closed(0.08, d * DAY)
        words(c, 10.85, y, ["1 day" if d == 1 else f"{d} days", "top: 0 \\%" if top < 0.1 else f"top: {top:.0f} \\%"], pos="right", colour=ink, line=0.38)
    says(c, 13.2, 0.3, "computed")
