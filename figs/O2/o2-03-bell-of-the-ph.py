"""O2, Chapter 3, fig:imi-bell. The rate of the model against the pH, for an amine whose acid has the number 6."""

from _o2_03 import FULL, IN, OUT, axes, figure, lines, np, page, rate, top, words

H = 2.6


@figure("o2-03-bell-of-the-ph", size=(FULL, H), aspect="auto", kind="graph",
        alt="A graph with the pH from 0 to 10 across and the rate up, in parts of its largest value. The curve is a bell with its top at pH 4.5. At pH "
            "3 and at pH 6, marked with dashed lines, it has about half of its height, and at pH 1.5 and 7.5 it is almost at the bottom.")
def bell(c):
    page(c, FULL, H)
    at = axes(c, (3.2, 1.25, 10.3, 5.55), (0, 10), (0, 1.12), range(0, 11), [(0, "$0$"), (0.5, "$0.5$"), (1, "$1$")], "pH", "rate, in parts of the top")
    t = top(6)
    x = np.linspace(0, 10, 241)
    y = [rate(p, 6) / rate(t, 6) for p in x]
    c.polygon([at(0, 0)] + [at(a, b) for a, b in zip(x, y, strict=True)] + [at(10, 0)], fill="#EEF2F7", color=None)
    for p, colour in ((3, OUT), (6, IN)):
        c.segment(at(p, 0), at(p, 1.1), color=colour, width=0.9, dash="dashed")
    c.path([at(a, b) for a, b in zip(x, y, strict=True)], color="ink", width=1.8)
    c.circle(at(t, 1), 0.08, color="ink", fill="ink")
    words(c, at(t, 1)[0], at(t, 1.09)[1], "top at 4.5")
    q = at(2.85, 0.9)
    lines(c, q[0], q[1], ("the slow step", "changes"), OUT, "left")
    q = at(6.15, 0.9)
    lines(c, q[0], q[1], ("half of the", "amine is free"), IN, "right")
    lines(c, 1.35, at(0, 0.42)[1], ("too sour:", "no free amine"), OUT)
    lines(c, 11.9, at(0, 0.42)[1], ("not sour enough:", "OH stays"), IN)
