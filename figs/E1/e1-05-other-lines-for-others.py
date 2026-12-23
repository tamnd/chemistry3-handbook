"""E1, Chapter 5, fig:tea-others. The lines of the EFSA opinion of May 2015 for three groups of people."""

from _e1_05 import page, say

from chb.figlib import FULL, figure

ROWS = (("healthy adults, not pregnant", "up to 400 mg", "up to 200 mg"), ("pregnant or breast-feeding women", "up to 200 mg", ""), ("children and teenagers", "3 mg for each kg of body weight", ""))


@figure("e1-05-other-lines-for-others", size=(FULL, 1.75), kind="graph",
        alt="A table. Healthy adults who are not pregnant: up to 400 mg on one day and up to 200 mg at one time. Pregnant or breast-feeding women: up to 200 mg on one day. "
            "Children and teenagers: 3 mg for each kilogram of body weight on one day.")
def other_lines(c):
    page(c, FULL, 1.75)
    say(c, 5.9, 3.95, "on one day", pos="right")
    say(c, 11.2, 3.95, "at one time", pos="right")
    for i, (who, a, b) in enumerate(ROWS):
        y = 3.05 - 0.8 * i
        c.segment((0, y + 0.45), (13.4, y + 0.45), color="light", width=0.8)
        say(c, 0.1, y, who, pos="right")
        say(c, 5.9, y, a, pos="right")
        if b:
            say(c, 11.2, y, b, pos="right")
    c.segment((0, 1.02), (13.4, 1.02), color="light", width=0.8)
    say(c, 0.1, 0.6, "EFSA found no safety concern up to these lines. They are not goals.", "mutedtext", "right")
