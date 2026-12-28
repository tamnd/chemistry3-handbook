"""T2, Chapter 5, fig:cnv-cloud-around-the-line. The correlation for heat with a band of a quarter, and a newer formula."""

from _t2 import HEAT, STILL, says, words
from _t2_05 import BACK, MARK, PR, logs, newer, nusselt, page, tint

from chb.figlib import FULL, figure


@figure("t2-05-cloud-around-the-line", size=(FULL, 3.1), kind="graph",
        alt="A straight line that climbs on axes in powers of ten, with a pale band around it. A dashed line lies a little above it "
            "and leaves the band above a Reynolds number of about one hundred thousand. A dot marks the pipe of the example.")
def views(c):
    page(c, FULL, 3.1)
    g = logs(c, (1.8, 1.5, 9.6, 6.9), (4, 6), (1.6, 3.8), "Reynolds number", r"\strut Nusselt number for water of 20 °C", xs=(4, 5, 6), ys=(2, 3))
    pr = PR["water"]
    c.path([g(1e4, 0.75 * nusselt(1e4, pr)), g(1e6, 0.75 * nusselt(1e6, pr)), g(1e6, 1.25 * nusselt(1e6, pr)), g(1e4, 1.25 * nusselt(1e4, pr))], closed=True,
           color=None, fill=tint(HEAT, 0.8), layer=BACK)
    c.path([g(1e4, nusselt(1e4, pr)), g(1e6, nusselt(1e6, pr))], color=HEAT, width=2.0)
    c.path([g(10 ** (4 + k / 40), newer(10 ** (4 + k / 40), pr)) for k in range(81)], color=STILL, width=1.6, dash="dashed")
    c.circle(g(2e4, 121), 0.1, fill=HEAT, color="ink", width=0.7, layer=MARK)
    c.circle(g(2e4, newer(2e4, pr)), 0.1, fill=STILL, color="ink", width=0.7, layer=MARK)
    words(c, g(2e4, 1)[0] + 0.35, g(1, 88)[1], "our pipe: 121", pos="right", colour=HEAT)
    words(c, g(2e4, 1)[0] - 0.25, g(1, 230)[1], "147", colour=STILL)
    words(c, 9.9, 6.3, "the newer formula", pos="right", colour=STILL)
    words(c, 9.9, 5.55, "the line of", pos="right", colour=HEAT)
    words(c, 9.9, 5.15, "this section", pos="right", colour=HEAT)
    words(c, 9.9, 4.3, "pale: a quarter up", pos="right")
    words(c, 9.9, 3.9, "and a quarter down", pos="right")
    says(c, 13.2, 0.35, "computed")
