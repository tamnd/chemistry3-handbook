"""F6, Chapter 11, fig:irb-field. The strip of the fourteen chapters with "doubt" in colour, and its three questions."""

from _f6_11 import FULL, SOURCE, W, figure, page, say, strip


@figure("f6-11-field-doubt", size=(FULL, 1.45), aspect="auto", kind="story",
        alt="Fourteen fields in two rows of seven, each with a year and one word. The eleventh field, 1914, doubt, is in blue. Under the strip stand three questions: what does not fit, who has seen it, which second instrument says the same.")
def doubt(c):
    page(c, FULL, 1.45)
    at = strip(c, 0.0, W, 3.6, 11)
    x, y = at[11]
    c.segment((x, y - 0.55), (x, 0.82), color=SOURCE, width=1.4)
    c.segment((2.2, 0.82), (11.0, 0.82), color=SOURCE, width=1.4)
    for u, words in ((2.2, "what does not fit?"), (6.2, "who has seen it?"), (11.0, "which second instrument?")):
        c.segment((u, 0.82), (u, 0.62), color=SOURCE, width=1.4)
        say(c, u, 0.36, words, color=SOURCE, size="small")
