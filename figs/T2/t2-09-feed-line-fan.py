"""T2, Chapter 9, fig:dst-feed-line-fan. Five feed lines through one feed on the diagonal, for five states."""

from _t2_09 import FEED, FULL, GREY, STATES, X_F, dot, page, square, words

from chb.figlib import figure


def end(q):
    """The point where the feed line leaves the square on its upper side."""
    if q == 1:
        return X_F, 0.92
    k = q / (q - 1)
    if k > 0 and q > 1:
        return X_F + (0.92 - X_F) / k, 0.92
    x = 0.05
    y = X_F + k * (x - X_F)
    return (x, y) if y <= 0.92 else (X_F + (0.92 - X_F) / k, 0.92)


@figure("t2-09-feed-line-fan", size=(FULL, 3.45), kind="graph",
        alt="The square with the curve and the diagonal. Five lines start at 0.50 on the diagonal. The line for cold liquid leans to the "
            "right, the one for boiling liquid is upright, half vapour goes up to the left, vapour is level, and hot vapour goes down "
            "to the left.")
def views(c):
    page(c, FULL, 3.45)
    g = square(c, 1.4, 1.4, 6.4)
    dashes = {1.2: "dotted", 1.0: "solid", 0.5: "dashed", 0.0: "solid", -0.2: "dotted"}
    for k, (q, name) in enumerate(STATES):
        e = end(q)
        c.path([g(X_F, X_F), g(*e)], color=FEED if q in (1.0, 0.0) else "ink", width=1.6, dash=dashes[q])
        n = g(*e)
        v = 7.1 - 0.95 * k
        words(c, n[0] + (0.12 if q >= 1 else -0.05), n[1] + (0.05 if q > 0.4 else 0.24), str(k + 1), pos="right" if q >= 1 else "center")
        c.circle((8.75, v), 0.24, fill="#FFFFFF", color=GREY, width=0.9)
        words(c, 8.75, v, str(k + 1))
        words(c, 9.2, v, name, pos="right")
        words(c, 12.0, v, f"$q = {q:g}$", pos="right")
    dot(c, g(X_F, X_F))
    words(c, *g(0.53, 0.44), "feed", pos="right")
