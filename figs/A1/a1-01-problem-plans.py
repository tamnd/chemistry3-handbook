"""A1, Chapter 1, fig:qst-lake. A small lake from above, and cut open from the brook to the reeds. Invented."""

from _a1_01 import lake, page

from chb.figlib import FULL, figure


@figure("a1-01-problem-plans", size=(FULL, 2.3), aspect="auto", kind="map",
        alt="Left: a lake from above. A brook comes in at the left, a beach lies at the lower shore, a deep hole is in the middle, and reeds grow at the right shore. Right: "
            "the lake cut open from the brook to the reeds. Warm water lies above, and cold water fills the deep hole below it.")
def plan(c):
    page(c, FULL, 2.3)
    lake(c)
