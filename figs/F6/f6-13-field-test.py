"""F6, Chapter 13, fig:nmt-field. The strip of the fourteen chapters with "test" in colour, and its three questions."""

from _f6_13 import FULL, SOURCE, W, figure, page, say, strip


@figure("f6-13-field-test", size=(FULL, 1.45), aspect="auto", kind="story",
        alt="Fourteen fields in two rows of seven, each with a year and one word. The thirteenth field, 1920, test, is in blue. Under the strip stand three questions: what does my idea forbid, how could I see it, when would I give up.")
def test(c):
    page(c, FULL, 1.45)
    at = strip(c, 0.0, W, 3.6, 13)
    x, y = at[13]
    c.segment((x, y - 0.55), (x, 0.82), color=SOURCE, width=1.4)
    c.segment((2.2, 0.82), (11.3, 0.82), color=SOURCE, width=1.4)
    for u, words in ((2.2, "what does my idea forbid?"), (6.75, "how could I see it?"), (11.3, "when would I give up?")):
        c.segment((u, 0.82), (u, 0.62), color=SOURCE, width=1.4)
        say(c, u, 0.36, words, color=SOURCE, size="small")
