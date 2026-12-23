"""E1, Chapter 14, fig:day-stranger. A page that an invented reader has filled: calcium in the water of one day."""

from statistics import mean, stdev

from _e1 import page
from _e1_14 import CLEAR, box, cup, drop, say

from chb.figlib import WIDE, figure

COLOURS = "real"
MGL = (95, 88, 101)
A = 2 * mean(MGL)
assert round(A, -1) == 190 and round(2 * stdev(MGL)) == 13


@figure("e1-14-page-of-a-stranger", size=(WIDE, 3.35), kind="drawing",
        alt="A filled page with eight fields. Thing: the water of our tap. Question: how many mg of calcium are in the 2.0 litres that I drink in a day? Danger: none of the six signs, paper only. "
            "Method: three reports, times 2.0 L. Table: March 95, April 88, May 101 mg in a litre. Sentence: in this spring they had 190 plus or minus 13 mg. Source: the report, with its day.")
def stranger(c):
    page(c, WIDE, 3.35)
    box(c, 0.25, 0.1, 10.55, 8.4, width=1.2)
    fields = (("Thing", "the water of our kitchen tap", 7.55, 8.25), ("Question", "How many mg of calcium are in the", 6.35, 7.45), ("Danger", "none of the six signs: paper only", 5.55, 6.25),
              ("Method", "Three reports of the water company.", 4.35, 5.45), ("Table", "", 2.45, 4.25), ("Sentence", "In this spring my 2.0 L a day", 1.0, 2.35), ("Sources", "", 0.25, 0.9))
    for name, words, y0, y1 in fields:
        box(c, 0.4, y0, 10.4, y1, fill="#F8FAFC", colour="muted", width=0.7)
        say(c, 0.55, y1 - 0.35, name, "#1D4ED8", "right")
        say(c, 2.55, y1 - 0.35, words, pos="right")
    say(c, 2.55, 6.67, "2.0 L that I drink in a day?", pos="right")
    say(c, 2.55, 4.67, "Mean, times 2.0 L.", pos="right")
    for k, (m, v) in enumerate(zip(("March", "April", "May"), MGL)):
        say(c, 2.55, 3.9 - 0.5 * k, m, pos="right")
        say(c, 5.9, 3.9 - 0.5 * k, f"{v} mg in 1 L", pos="left")
    say(c, 6.5, 3.9, "Picture", "#1D4ED8", "right")
    c.segment((6.3, 2.45), (6.3, 4.25), color="muted", width=0.7)
    c.path([(7.9, 3.55), (8.5, 3.55), (8.5, 3.35)], color="ink", width=2.6)
    drop(c, 8.5, 3.17, 0.05, "#0284C7")
    cup(c, 8.5, 2.52, 0.6, 0.55, 0.5, CLEAR)
    cup(c, 9.4, 2.52, 0.6, 0.55, 0.5, CLEAR)
    say(c, 2.55, 1.42, "had 190 ± 13 mg of calcium.", pos="right")
    say(c, 2.55, 0.56, "Reports, read on 3 June.", pos="right")
