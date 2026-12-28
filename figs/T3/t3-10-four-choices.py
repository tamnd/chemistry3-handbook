"""T3, Chapter 10, fig:lca-four-choices. Four doors that a person opens before the first number."""

from _t3 import GREY, page, tint, words

from chb.figlib import figure


@figure("t3-10-four-choices", size=(5.3, 3.5), kind="drawing",
        alt="Four doors side by side. Over them: for what service, where is the line, which data, which factor. Under each door two answers that are both possible: one shirt or a hundred days; to the shop or to the bin; this mill or an average mill; this year or the year before last.")
def fig(c):
    page(c, 5.3, 3.5)
    rows = (("For what", "service?", "one shirt", "100 days"), ("Where is", "the line?", "to the shop", "to the bin"), ("Which", "data?", "this mill", "a mean mill"), ("Which", "factor?", "of this year", "of 2023"))
    for k, (a, b, p, q) in enumerate(rows):
        x = 1.75 + 3.32 * k
        words(c, x, 8.2, [a, b])
        c.polygon([(x - 0.95, 3.3), (x + 0.95, 3.3), (x + 0.95, 7.3), (x - 0.95, 7.3)], fill="light", color="ink", width=1.3)
        c.polygon([(x - 0.95, 3.3), (x + 0.45, 2.95), (x + 0.45, 7.0), (x - 0.95, 7.3)], fill=tint(GREY, 0.75), color=GREY, width=1.0)
        c.circle((x + 0.25, 5.0), 0.08, fill="ink", color="ink", width=0.5)
        words(c, x - 0.2, 5.9, str(k + 1), size="large")
        c.segment((x, 2.85), (x - 0.75, 2.35), color=GREY, width=0.8)
        c.segment((x, 2.85), (x + 0.75, 1.55), color=GREY, width=0.8)
        words(c, x - 0.55, 2.05, p)
        words(c, x + 0.55, 1.25, q)
    words(c, 6.73, 0.4, "Nobody finds these answers with a scale. Somebody chooses them.")
