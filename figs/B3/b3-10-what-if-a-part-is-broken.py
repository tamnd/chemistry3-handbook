"""B3, Chapter 10, fig:swi-broken-parts. Six cases of the operon and the enzyme that one finds."""

from _b3 import page
from _b3_10 import BRAKE, GREY
from _b3 import table
from chb.figlib import FULL, figure

ROWS = [["", "What is broken?", "no milk sugar", "with milk sugar"], ["1", "nothing", "hardly any", "much"], ["2", "the repressor", "much", "much"], ["3", "the place of the repressor", "much", "much"],
        ["4", "the pocket of the repressor", "hardly any", "hardly any"], ["5", "the promoter", "hardly any", "hardly any"], ["6", "the door", "hardly any", "hardly any"]]


@figure("b3-10-what-if-a-part-is-broken", size=(FULL, 2.15), aspect="auto", kind="drawing",
        alt="A table with six cases. With all parts whole there is much enzyme only with milk sugar. With a broken repressor or a broken place there is always much. With a broken pocket, promoter or door there is hardly any in both cases.")
def broken(c):
    page(c, FULL, 2.15)
    table(c, 0.2, 5.3, [0.7, 5.0, 3.7, 3.7], ROWS, 0.7, True, {2: BRAKE, 3: BRAKE})
