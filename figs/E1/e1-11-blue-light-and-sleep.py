"""E1, Chapter 11, fig:led-blue-light-and-sleep. What two pages of public institutes say (nhlbisleep2022, nigmscircadian2025), read on 2026-12-23."""

from chb.figlib import FULL, figure, table

ROWS = [["Bright screen in the evening?", "avoid it in the hour before bed", "can confuse the clock"],
        ["Blue light by itself?", "not said", "not said"],
        ["A filter for blue light?", "not said", "not said"]]


@figure("e1-11-blue-light-and-sleep", size=(FULL, 1.25), kind="graph",
        alt="A table with two institutes. Bright light of a screen in the evening: the heart, lung and blood institute says to avoid it in the hour before bed, and "
            "the institute of general medical sciences says that it can confuse the clock of the body. Blue light by itself, and a filter: neither page says a word.")
def sleep(c):
    t = table.Table(c, ROWS, head=["the question", "heart and lung institute, 2022", "medical institute, 2025"], widths=(4.1, 4.7, 4.6), height=0.66,
                    align="left")
    t.frame(row=0)
