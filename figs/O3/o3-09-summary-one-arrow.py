"""O3, Chapter 9, fig:cuh-summary-one-arrow. The whole chapter on one energy curve."""

from _o3_09 import GREY, both, hills, level, model, page, say, shares, two

from chb.figlib import FULL, figure


@figure("o3-09-summary-one-arrow", size=(FULL, 3.1), kind="energy-profile",
        alt="An energy curve with two valleys A and B, a low hill between them and two high passes. One strong arrow between the two tops "
            "says: this decides the products. A thin arrow between the valleys says: shares. Beside the curve stands what the shares are "
            "good for: with a narrow door they count, they tell how fast the whole is, and they turn rate constants into heights.")
def views(c):
    page(c, FULL, 3.1)
    f = hills(c, (0.4, 0.95, 8.7, 6.4), 0, 9, 36, 82, 68, -32, 88, width=1.9)
    ta, tb, va, vb = f(2, 82), f(8.4, 68), f(4, 0), f(6.4, 9)
    m = f(5.2, 0)[0]
    level(c, tuple(ta), (f(5.9, 0)[0], ta[1]))
    level(c, tuple(tb), (f(4.5, 0)[0], tb[1]))
    c.arrow((m, tb[1]), (m, ta[1]), color="accent", width=2.4, both=True)
    say(c, m, ta[1] + 0.4, "this decides", color="accent")
    level(c, (f(3.9, 0)[0], va[1]), (f(6.0, 0)[0], va[1]))
    level(c, (f(4.8, 0)[0], vb[1]), (f(6.5, 0)[0], vb[1]))
    c.arrow((m, va[1]), (m, vb[1]), color=GREY, width=0.8, both=True)
    say(c, m, va[1] - 0.3, "shares", color="mutedtext")
    say(c, m, f(0, 36)[1] + 0.3, "low hill", color="mutedtext", size="footnotesize")
    c.rounded_rect(9.2, 1.0, 13.35, 6.6, 0.12, color=GREY, width=0.9)
    say(c, 9.4, 6.15, "The shares are good for:", pos="right", color="mutedtext", size="footnotesize")
    for k, lines in enumerate((("a narrow door: there", "they count, too"), ("the speed of the whole:", "deep valley, slow"), ("turning two constants", "into two heights"))):
        for i, t in enumerate(lines):
            say(c, 9.75, 5.35 - 1.5 * k - 0.45 * i, t, pos="right")
        c.circle((9.52, 5.35 - 1.5 * k), 0.06, n=24, fill="ink", color=None)
    model(c, 13.3, 0.35)
