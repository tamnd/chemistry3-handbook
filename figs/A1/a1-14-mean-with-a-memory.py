"""A1, Chapter 14, fig:qua-memory. The votes of the newest results in the mean with a memory."""

from _a1_14 import ANALYTE, TITRANT, page, tint, words

from chb.figlib import FULL, figure

VOTES = [0.2 * 0.8 ** k for k in range(14)]
assert round(sum(VOTES), 2) == 0.96


@figure("a1-14-mean-with-a-memory", size=(FULL, 2.2), aspect="auto", kind="diagram",
        alt="Fourteen bars in the order of the days, today on the right. Today has 0.20 of the vote, yesterday 0.16, then 0.13, 0.10, 0.08 and so on, down to 0.01 thirteen days ago. An arrow says that all older days together have "
            "0.04.")
def votes(c):
    page(c, FULL, 2.2)
    for k, v in enumerate(VOTES):
        x, ink = 12.75 - 0.83 * k, TITRANT if k == 0 else ANALYTE
        c.polygon([(x - 0.32, 1.05), (x + 0.32, 1.05), (x + 0.32, 1.05 + 18 * v), (x - 0.32, 1.05 + 18 * v)], fill=tint(ink, 0.6 if k == 0 else min(0.9, 0.6 + 0.03 * k)), color=ink, width=1.0)
        if k < 7:
            words(c, (x, 1.05 + 18 * v + 0.25), f"{v:.2f}")
        if k in (0, 5, 10):
            words(c, (x, 0.72), "today" if k == 0 else f"{k} days ago")
    c.segment((0.9, 1.05), (13.2, 1.05), color="ink", width=0.8)
    c.arrow((1.45, 1.25), (0.7, 1.25), color="muted", width=1.0)
    words(c, (0.55, 2.5), "all older days", pos="right", colour="mutedtext")
    words(c, (0.55, 2.05), "together: 0.04", pos="right", colour="mutedtext")
    words(c, (4.6, 4.7), "$z_\\mathrm{new} = 0.2\\,x + 0.8\\,z_\\mathrm{old}$")
    words(c, (0.55, 0.25), "each bar is 0.8 times the one to its right", pos="right", colour="mutedtext")
