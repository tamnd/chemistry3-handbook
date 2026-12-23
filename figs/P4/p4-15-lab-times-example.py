"""P4, Chapter 15, fig:clo-lab-times. The invented record of eight glasses, with a line for each pair."""

from _p4_15 import FULL, NEW, OLD, PAIRS, frame, lines, math, page

from chb.figlib import figure


@figure("p4-15-lab-times-example",
        size=(FULL, 2.6),
        aspect="auto",
        kind="graph",
        alt="A graph with two places on the horizontal axis, strong and thin, and the wait on a logarithmic axis. Four rings at "
        "strong lie between 154 and 163 seconds, and four rings at thin between 773 and 947 seconds. A line joins the two "
        "glasses of each pair. A dashed flat line starts at the mean of the strong glasses: the law of 2019.")
def lab_times_example(c):
    page(c, FULL, 2.6)
    lg = math.log10
    f = frame(c, (0, 3), (lg(100), lg(1500)), (1.7, 1.2, 8.7, 5.8))
    yt = (100, 200, 500, 1000)
    f.axes("", "t_\\mathrm{s}", "", "s", xticks=(), yticks=[lg(v) for v in yt], yticklabels=[str(v) for v in yt])
    m = math.exp(sum(math.log(a) for a, _ in PAIRS) / 4)
    c.segment(f(0.75, lg(m)), f(2.6, lg(m)), color=OLD, width=1.2)
    for i, (a, b) in enumerate(PAIRS):
        p, q = f(0.7 + 0.06 * i, lg(a)), f(2.1 + 0.06 * i, lg(b))
        c.segment(p, q, color=NEW, width=0.9)
        for z in (p, q):
            c.point(z, color=NEW, hollow=True, r=2.5)
    c.text(f(0.8, lg(100)) - (0, 0.4), "strong", pos="center")
    c.text(f(2.2, lg(100)) - (0, 0.4), "thin", pos="center")
    c.text((5.2, 0.25), "peroxide of the glass", pos="center", color="muted")
    lines(c, 9.3, 5.0, "each line: one pair", "(invented)", color=NEW, step=0.5)
    lines(c, 9.3, 3.5, "mean ratio 5.3", "from 4.5 to 6.2", step=0.5)
    lines(c, 9.3, 2.05, "law of 2019:", "the line is flat", color=OLD, step=0.5)
