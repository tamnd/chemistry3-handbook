"""F6, Chapter 12, fig:brd-field. The strip of the fourteen chapters with "decision" in colour, and its three questions."""

from _f6_12 import FULL, SOURCE, W, figure, page, say, strip


@figure("f6-12-field-decision", size=(FULL, 1.45), aspect="auto", kind="story",
        alt="Fourteen fields in two rows of seven, each with a year and one word. The twelfth field, 1915, decision, is in blue. Under the strip stand three questions: who decided, on which day, what could this person know.")
def decision(c):
    page(c, FULL, 1.45)
    at = strip(c, 0.0, W, 3.6, 12)
    x, y = at[12]
    c.segment((x, y - 0.55), (x, 0.82), color=SOURCE, width=1.4)
    c.segment((1.9, 0.82), (10.9, 0.82), color=SOURCE, width=1.4)
    for u, words in ((1.9, "who decided?"), (6.0, "on which day?"), (10.9, "what could this person know?")):
        c.segment((u, 0.82), (u, 0.62), color=SOURCE, width=1.4)
        say(c, u, 0.36, words, color=SOURCE, size="small")
