"""T6, Chapter 6, fig:rwy-same-hole. The three reports side by side, six layers in rows and three places in columns."""

from _t6 import MADE, page, rect, words
from _t6_06 import LAYERS, PALE, REPORTS, SAYS, state

from chb.figlib import FULL, figure


@figure("t6-06-same-hole", size=(FULL, 2.9), kind="drawing",
        alt="A table of six layers and three places. A hook means there, half a disc too small, a cross missing, and a question "
            "mark that the report does not say. Know the danger: cross at T2 Laboratories, half a disc at Seveso, cross at "
            "Flixborough. This row is framed. Small amount: question mark, question mark, cross. Cooling: half, half, question "
            "mark. Alarm and watch: question mark, cross, question mark. Way out for the pressure: half, hook, question mark. "
            "People outside: question mark, cross, question mark.")
def views(c):
    page(c, FULL, 2.9)
    for k, name in enumerate(REPORTS):
        words(c, 7.3 + 2.45 * k, 6.75, name)
    for j, layer in enumerate(LAYERS):
        y = 6.0 - 0.8 * j
        if j % 2 == 0:
            rect(c, 0.2, y - 0.4, 13.25, y + 0.4, colour=None, width=0, fill=PALE)
        words(c, 0.4, y, layer, pos="right", gap=0)
        for k, name in enumerate(REPORTS):
            state(c, 7.3 + 2.45 * k, y, REPORTS[name][j])
    rect(c, 0.2, 5.6, 13.25, 6.4, colour=MADE, width=1.8)
    assert all(REPORTS[name][0] != "there" for name in REPORTS)
    for x, what in ((0.6, "there"), (2.9, "small"), (6.0, "missing"), (8.8, "silent")):
        state(c, x, 0.75, what)
        words(c, x + 0.35, 0.75, SAYS[what], pos="right", gap=0, colour="mutedtext")
