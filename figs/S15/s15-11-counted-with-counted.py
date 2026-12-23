"""S15, Chapter 11, fig:bur-counted-with-counted. Six H+ are counted with OH-."""

from _s15 import page
from _s15_11 import MARK, ion, over, words

from chb.figlib import FULL, figure


@figure("s15-11-counted-with-counted", size=(FULL, 1.9), kind="particles",
        alt="A row of six hydrogen ions with the sign plus. Under each of them stands an OH ion with the sign minus, and a line joins the two. A seventh OH ion at the end of the lower row has no partner. It stands in a dashed frame with the words left over.")
def f(c):
    page(c, FULL, 1.9)
    c.text((0.2, 3.55), r"H$^+$ in the glass", pos="right", gap=0)
    c.text((0.2, 1.35), r"OH$^-$ from the tube", pos="right", gap=0)
    for i in range(7):
        x = 4.3 + 1.3 * i + (0.35 if i == 6 else 0)                 # the last one stands apart
        if i < 6:
            c.segment((x, 1.75), (x, 3.2), color=MARK, width=1.0)
            ion(c, x, 3.55, "H+", 0.36)
        ion(c, x, 1.35, "OH-", 0.33)
        c.text((x, 0.45), f"{i + 1}")
    over(c, 12.5, 1.38, 1.4, 1.2)
    words(c, 12.45, 2.35, "left over", color=MARK)
