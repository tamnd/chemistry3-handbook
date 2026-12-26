"""T2, Chapter 8, fig:eqs-side-streams-pile-up. What stays in the six pots."""

from _t2_08 import CHAIN, page, rect, shade, words

from chb.figlib import FULL, figure


@figure("t2-08-side-streams-pile-up", size=(FULL, 2.6), kind="drawing",
        alt="Six bars from bottom to top. Each is half as wide as the one before: 50, 25, 12.5, 6.3, 3.1 and 1.6 mol. The colour goes "
            "from ochre to green, and the shares of A are 39, 51, 63, 74, 83 and 89 percent.")
def views(c):
    page(c, FULL, 2.6)
    words(c, 1.4, 6.1, "pot")
    words(c, 2.3, 6.1, "what stays in it", pos="right")
    words(c, 11.7, 6.1, "share of A")
    for i, (x, _, m) in enumerate(CHAIN):
        y = 0.55 + 0.85 * i
        words(c, 1.4, y + 0.28, str(i + 1))
        rect(c, 2.3, y, 2.3 + 0.12 * m, y + 0.56, colour="ink", fill=shade(x), k=0, width=0.9)
        words(c, 2.5 + 0.12 * m, y + 0.28, f"{m + 1e-9:.3g} mol", pos="right")
        words(c, 11.7, y + 0.28, f"{100 * x:.0f} \\%")
