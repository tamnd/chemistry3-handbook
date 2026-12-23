"""P4, Chapter 15, fig:clo-two-stories. Five recipes of 2019 and a line of order two; beside it the peroxide, where the stories part."""

from _p4_15 import FULL, HIDDEN, KERR, NEW, OLD, PER, dots, frame, math, page

from chb.figlib import figure


@figure("p4-15-two-stories-one-line",
        size=(FULL, 2.6),
        aspect="auto",
        kind="graph",
        alt="Two graphs with logarithmic axes. Left, the vitamin C over the wait, a rate, against the iodine atoms: five dots of "
        "2019 lie near a line with the slope 2, from 3.5 to 13.3 millimoles per litre. Right, the same rate against the "
        "peroxide, with no points: the fork at its second end gives a flat line, and the door a line with the slope 1.")
def two_stories_one_line(c):
    page(c, FULL, 2.6)
    lg = math.log10
    f = frame(c, (lg(3), lg(20)), (0.5, 2.5), (1.5, 1.25, 6.2, 5.6))
    f.axes(
        "[\\mathrm{I}]",
        "\\text{rate}",
        "",
        "",
        xticks=[lg(v) for v in (3, 5, 10, 20)],
        yticks=(1, 2),
        xticklabels=["3", "5", "10", "20"],
        yticklabels=["10", "100"],
    )
    g19 = [(r[2], 1e3 * r[1] / r[3]) for r in KERR if r[0] == 2]
    f.curve(lambda u: lg(0.57 * 10 ** (2 * u)), lg(3.2), lg(18), color=OLD, width=1.6)
    dots(c, f, [lg(a) for a, _ in g19], [lg(b) for _, b in g19], color=OLD, r=2.4)
    c.text(f(lg(3.2), 2.25), "slope 2", pos="right", gap=0, color=OLD)
    c.text((3.85, 0.25), "iodine atoms in mmol/L, rate in µmol/(L s)", pos="center", color="muted")
    h = frame(c, (-1, 1), (-1, 1), (8.2, 1.25, 12.4, 5.6))
    h.axes(
        "[" + PER + "]",
        "\\text{rate}",
        "",
        "",
        xticks=(-1, 0, 1),
        yticks=(-1, 0, 1),
        xticklabels=["0.1", "1", "10"],
        yticklabels=["0.1", "1", "10"],
    )
    h.curve(lambda u: 0.0, -1, 1, color=HIDDEN, width=1.6)
    h.curve(lambda u: u, -1, 1, color=NEW, width=1.6)
    c.text(h(-0.95, 0.3), "fork, second end", pos="right", gap=0, color=HIDDEN)
    c.text(h(0.98, -0.55), "door", pos="left", gap=0, color=NEW)
    c.text((10.3, 0.25), "as a multiple; no point", pos="center", color="muted")
