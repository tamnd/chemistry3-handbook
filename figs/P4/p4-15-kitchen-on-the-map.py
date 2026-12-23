"""P4, Chapter 15, fig:clo-kitchen-map. The ratio of two waits for five times less peroxide, against x of the strong glass."""

from _p4_15 import FULL, GREY, HIDDEN, NEW, OLD, UNDER, frame, lines, math, page, ratio, tint

from chb.figlib import figure


@figure("p4-15-kitchen-on-the-map",
        size=(FULL, 2.5),
        aspect="auto",
        kind="graph",
        alt="A curve that falls from 5 on the left to 1 on the right. It shows the ratio of two waits against x from 0.01 to 100 on"
        " a logarithmic axis. At x = 0.25 the ratio is 4.2, and at x = 1 it is 3. Near the ends the curve is flat.")
def kitchen_on_the_map(c):
    page(c, FULL, 2.5)
    f = frame(c, (-2, 2), (0, 6), (1.3, 1.2, 9.3, 5.6))
    for a, b in ((-2, -1), (1.3, 2)):
        c.path([f(a, 0), f(b, 0), f(b, 6), f(a, 6)], closed=True, color=None, fill=tint(GREY, 0.88), layer=UNDER)
    f.axes("x", "R", "", "", xticks=range(-2, 3), yticks=range(0, 7), xticklabels=["0.01", "0.1", "1", "10", "100"])
    f.curve(lambda u: ratio(10**u), -2, 2, color=HIDDEN, width=2.0)
    for x, words in ((0.25, "$R$ = 4.2 gives $x$ = 0.25"), (1.0, "$R$ = 3 gives $x$ = 1")):
        u = math.log10(x)
        c.segment(f(u, 0), f(u, ratio(x)), color=HIDDEN, width=0.8)
        c.point(f(u, ratio(x)), color=HIDDEN, r=2.2)
        c.text(f(u + 0.06, ratio(x) + 0.3), words, pos="right", gap=2, color=HIDDEN)
    c.text(f(-1.95, 5.45), "2025: 5", pos="right", gap=0, color=NEW)
    c.text(f(1.95, 1.45), "2019: 1", pos="left", gap=0, color=OLD)
    lines(c, 10.2, 4.7, "Grey: flat.", "Here a ratio", "gives only a", "limit for $x$.", color="muted", step=0.5)
    lines(c, 10.2, 2.4, "White: steep.", "Here it gives", "a number.", step=0.5)
