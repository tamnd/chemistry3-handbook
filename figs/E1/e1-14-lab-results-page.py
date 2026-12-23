"""E1, Chapter 14, fig:day-results. The table for the 13 cups, with the computed counts of three kinds of cup."""

from _e1 import page
from _e1_14 import box, say

from chb.figlib import FULL, figure

CUPS = ("B", "S", "1", "2", "3", "1", "S", "2", "3", "1", "2", "3", "S")
FILLS = {"B": "#E5E7EB", "S": "#D9E3F7", "1": "#FCEBC5", "2": "#FCEBC5", "3": "#FCEBC5"}

standard = 1 + 2.0 / 176.12 * 1000 / (0.05 * 7.88)      # a drop of 0.05 mL from a stock of 7.88 mmol/L; 2.0 mg of vitamin C, 176.12 g/mol, and a blank of one drop
juice = 1 + 2.3 / 176.12 * 1000 / (0.05 * 7.88)         # 5.0 mL with 46 mg in 100 mL
COMPUTED = {"B": "1", "S": f"{standard:.0f}", "2": f"{juice:.0f}"}
assert (COMPUTED["S"], COMPUTED["2"]) == ("30", "34") and CUPS.count("S") == 3 and all(CUPS.count(n) == 3 for n in "123")


@figure("e1-14-lab-results-page", size=(FULL, 1.75), kind="graph",
        alt="A table with 13 columns, one for each cup. The order is blank, standard, juice 1, 2, 3, 1, standard, juice 2, 3, 1, 2, 3, standard. The computed counts are 1 for "
            "the blank, 30 for a standard and 34 for juice 2. The row for your own counts is empty.")
def results(c):
    page(c, FULL, 1.75)
    x0, w = 2.2, 0.862
    for y, words in ((4.0, "cup"), (3.2, "what is in it"), (2.4, "computed"), (1.45, "you counted")):
        say(c, 0.05, y, words, pos="right")
    for k, what in enumerate(CUPS):
        x = x0 + w * k
        say(c, x + w / 2, 4.0, str(k + 1), "muted")
        for y0, y1, words, fill in ((2.8, 3.6, what, FILLS[what]), (2.0, 2.8, COMPUTED.get(what, ""), "white"), (0.9, 2.0, "", "white")):
            box(c, x, y0, x + w, y1, fill=fill, width=0.7)
            if words:
                say(c, x + w / 2, (y0 + y1) / 2, words)
    for x, words in ((0.05, "B: blank"), (1.75, "S: standard"), (3.95, "1: open for three days"), (7.7, "2: pressed today"), (10.6, "3: from the carton")):
        say(c, x, 0.35, words, "muted", pos="right")
