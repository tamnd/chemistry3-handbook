"""M1, Chapter 10: raft 2018."""

from _m1_10 import dot, graph, lines, page, samples, says, words

from chb.figlib import FULL, figure


H = 2.75


@figure("m1-10-raft-2018", size=(FULL, H), aspect="auto", kind="graph",
        alt="Measured against expected mass in thousands of g/mol, from 0 to 30, with a thin line of equality. The points at 5.1, 7.4 and 9.3 lie a little above the line, the one at 10.2 a little "
            "below, 19.6 against 17.7 and 29.4 against 24.3 further below.")
def raft(c):
    page(c, FULL, H)
    f = graph(c, (0, 30), (0, 30), (1.5, 1.2, 9.2, 6.0), (0, 5, 10, 15, 20, 25, 30), (0, 10, 20, 30), "expected, in thousands of g/mol", "measured, in thousands of g/mol")
    f.curve(lambda x: x, 0, 30, color="muted", width=1.1, n=2)
    for m, s, x, mass, want in samples():
        dot(c, f(want / 1000, mass / 1000), "circle" if abs(s / m - 0.004) < 1e-6 else "open")
    says(c, 13.2, 6.3, "measured")
    dot(c, (9.75, 4.6))
    lines(c, 10.0, 4.6, ("always the same", "amount of starter"), pos="right")
    dot(c, (9.75, 3.3), "open")
    words(c, 10.0, 3.3, "less starter", pos="right")
    words(c, *f(20, 24.5), "equal", "mutedtext", "left")
