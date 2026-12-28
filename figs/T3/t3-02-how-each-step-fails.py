"""T3, Chapter 2, fig:hzx-how-each-step-fails. A table of the five steps, how each fails and who notices."""

from _t3 import BACK, GREY, MASS, WRONG, page, words
from _t3_02 import rect
from chb.figlib import FULL, figure


@figure("t3-02-how-each-step-fails", size=(FULL, 3.3), kind="drawing",
        alt="A table with three columns: the step, how it fails, who notices it. Leave it out: somebody brings the can back, the "
            "buyer. Another: the new one has a harm of its own, whoever asks. Close it in: the fan stops, whoever hears the "
            "silence. Make a rule: somebody is in a hurry, nobody. Wear something: a beard, a full filter, a warm day, nobody.")
def views(c):
    page(c, FULL, 3.3)
    R = [("leave it out", "somebody brings the can back", "whoever pays for it"), ("another, or less", "it has a harm of its own", "whoever asks for it"), ("close it in", "the fan stops", "whoever hears the silence"),
         ("make a rule", "somebody is in a hurry", "nobody"), ("wear something", "a beard, a full filter, a warm day", "nobody")]
    for x, t in ((0.5, "the step"), (3.6, "how it fails"), (9.3, "who notices")):
        words(c, x, 7.75, t, pos="right", colour=GREY)
    c.segment((0.4, 7.35), (13.1, 7.35), color="ink", width=1.2)
    for i, (a, b, d) in enumerate(R):
        y = 6.7 - 1.3 * i
        if d == "nobody":
            rect(c, 9.1, y - 0.5, 13.1, y + 0.5, None, WRONG, 0.85, 0, layer=BACK)
        words(c, 0.5, y, a, pos="right", colour=MASS)
        words(c, 3.6, y, b, pos="right")
        words(c, 9.3, y, d, pos="right", colour=WRONG if d == "nobody" else "ink")
        if i < 4:
            c.segment((0.4, y - 0.65), (13.1, y - 0.65), color="light", width=0.8)
