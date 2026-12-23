"""P4, Chapter 15, fig:clo-pairs. The number of pairs that a gap needs, for three scatters."""

from _p4_15 import FORMED, FULL, NEW, OLD, UNDER, frame, math, page, tint

from chb.figlib import figure


@figure("p4-15-one-pair-or-many",
        size=(FULL, 2.6),
        aspect="auto",
        kind="graph",
        alt="A graph with a logarithmic scale for the number of pairs, from 0.01 to 1000, against the factor between two stories, "
        "from 1.1 to 5. Three falling curves for a scatter of 5, 10 and 20 percent. For a factor of 1.1 they start at 9, 35 and"
        " 141 pairs. For a factor of 5 all of them lie at or below about one pair.")
def one_pair_or_many(c):
    page(c, FULL, 2.6)
    lg = math.log10
    f = frame(c, (lg(1.05), lg(6)), (-2, 3), (1.6, 1.2, 9.6, 5.8))
    xt = (1.1, 1.5, 2, 3, 5)
    c.path([f(lg(1.05), -2), f(lg(6), -2), f(lg(6), 0), f(lg(1.05), 0)], closed=True, color=None, fill=tint(NEW, 0.9), layer=UNDER)
    f.axes(
        "F",
        "N",
        "",
        "",
        xticks=[lg(v) for v in xt],
        yticks=(-2, -1, 0, 1, 2, 3),
        xticklabels=[f"{v:g}" for v in xt],
        yticklabels=["0.01", "0.1", "1", "10", "100", "1000"],
    )

    def need(s, F):
        return 2 * (4 * s / math.log(F)) ** 2

    assert [round(need(s, 1.1), 1) for s in (0.05, 0.1, 0.2)] == [8.8, 35.2, 140.9]
    for s, col, words in ((0.2, OLD, "20 percent"), (0.1, FORMED, "10 percent"), (0.05, NEW, "5 percent")):
        a = max(1.075, math.exp(4 * s * math.sqrt(2 / 1000)))
        b = min(5.5, math.exp(4 * s * math.sqrt(2 / 0.01)))
        p = f.curve(lambda u, s=s: lg(need(s, 10**u)), lg(a), lg(b), color=col, width=1.8)
        c.text(p[-1], words, pos="right", gap=4, color=col)
    c.text(f(lg(1.08), -1.5), "one pair is enough", pos="right", gap=0, color="muted")
    c.text((5.6, 0.25), "factor between the two stories", pos="center", color="muted")
    c.text((5.2, 6.15), "pairs for $g$ = 4", pos="right", gap=0, color="muted")
