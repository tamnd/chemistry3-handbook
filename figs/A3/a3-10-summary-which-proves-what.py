"""A3, Chapter 10: summary which proves what."""

from _a3_10 import page, table
from chb.figlib import FULL, figure


@figure("a3-10-summary-which-proves-what", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="A table with four lines. A time agrees with many substances that come at the same time. A whole mass agrees with all "
            "formulas near it. An exact mass gives a formula, and many substances share it. A pair of masses with the time leaves "
            "few others, and still an isomer or the last sample.")
def summary_which_proves_what(c):
    page(c, FULL, 2.5)
    table(c, 0.25, 5.9, [3.3, 4.6, 5.05], [["you have", "it can say", "what could still be behind it"], ["the time", "it comes like caffeine", "all that comes at this time"],
          ["the mass, 195", "one of many formulas", "all with this whole number"], ["the exact mass, 195.0877", ["one formula,", "in good conditions"], "all with the same atoms"],
          [["the pair 195 and 138,", "at the right time"], "a strong hint", ["a near relative,", "or the sample before"]]], row=0.78)
