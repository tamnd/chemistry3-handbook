"""A3, Chapter 14: five numbers."""

from _a3_14 import ANALYTE, page, table
from chb.figlib import FULL, figure


@figure("a3-14-five-numbers", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="A table with five rows, one for each of the five questions, and a column for each of the tea, the coin and the tonic "
            "water.")
def five_numbers(c):
    page(c, FULL, 2.35)
    table(c, 0.2, 5.6, (2.3, 3.5, 3.6, 3.65), [
        ["", "the tea", "the coin", "the tonic water"],
        ["What?", ["caffeine", "in this cup"], ["nickel or steel,", "in this coin"], ["quinine", "in this bottle"]],
        ["How much?", "55 to 140 mg/L", "the whole skin", "about 65 mg/L"],
        ["How sure?", "± 10 %", "which of two", "± 1.7 mg/L"],
        ["How many?", "one cup", ["one coin,", "it stays whole"], ["one bottle,", "four groups"]],
        ["How soon?", "this afternoon", "this afternoon", "this afternoon"]], row=0.68,
        colours={(k, 0): ANALYTE for k in range(1, 6)})
