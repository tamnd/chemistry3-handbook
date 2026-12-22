"""F2, Chapter 12, fig:nbk-two-names. The foot of a page: who wrote it, and who read it."""

from _f2_12 import ASK, INK, OK, hand, page, said

from chb.figlib import WIDE, figure

HIGH = 4.0


@figure("f2-12-two-names-below", size=(WIDE, HIGH / 2.54), kind="drawing",
        alt="The foot of a page. After the last line the empty space is crossed out with one line. Below stand two entries: written by L., 17 April 2026; read by M., 20 April 2026, with the question: "
            "why was the first filter not weighed?")
def two_names(c):
    c.view(0, 10.8, 0, HIGH)
    line = page(c, 0.05, 0.12, 10.7, HIGH - 0.05, step=0.52, first=0.4)
    hand(c, 0.35, line(0), "I think the 0.6 g is in the first filter and the first dish.")
    c.segment((0.5, line(2) - 0.12), (10.2, line(1) + 0.02), color=INK, width=0.9)
    said(c, 5.4, line(2.6), "the empty rest is crossed out: nothing comes in later", pos="center", color="mutedtext")
    said(c, 0.35, line(4), "written:", color=OK)
    hand(c, 1.95, line(4), "L., 17 April 2026")
    said(c, 0.35, line(5), "read:", color=ASK)
    hand(c, 1.95, line(5), "M., 20 April 2026.  Why was filter 1 not weighed?", color=ASK)
