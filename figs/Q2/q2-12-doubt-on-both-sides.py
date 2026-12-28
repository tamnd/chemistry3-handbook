"""Q2, Chapter 12, fig:err-both-sides. Two ways to check a table."""
from _q2_12 import BAD, D, FULL, GOOD, STRUT, figure, frame, lines, np, page


@figure("q2-12-doubt-on-both-sides", size=(FULL, 2.9), kind="drawing",
        alt="The same cloud of points beside a line, twice. On the left, only the five points far from the line have a ring. On the right, these five and every tenth of the others have a ring.")
def chart(c):
    page(c, FULL, 2.9)
    d = D[::2]
    n = len(d)
    far = set(np.argsort(-np.abs(d))[:5].tolist())
    rest = [i for i in range(n) if i not in far]
    tenth = set(rest[4::10])
    for x0, open_, col, head, foot in ((0.3, far, BAD, "only what disagrees", "the errors that help you stay"), (7.0, far | tenth, GOOD, "what disagrees, and every tenth", "both kinds of errors are found")):
        f = frame(c, (-1, n), (-8, 8), (x0, 1.4, x0 + 6.1, 6.4))
        card = [f(-1, -8), f(n, -8), f(n, 8), f(-1, 8)]
        c.path([*card, card[0]], color="light", width=0.8)
        c.segment(f(-1, 0), f(n, 0), color="ink", width=1.2)
        for i, v in enumerate(d):
            c.point(f(i, v), color="#6B7280", r=1.7)
            if i in open_:
                c.circle(f(i, v), 0.17, color=col, width=1.6)
        lines(c, x0 + 3.05, 6.95, head, color=col)
        lines(c, x0 + 3.05, 0.85, foot, color="muted", size="footnotesize")
