"""E1, Chapter 8, fig:lau-exr-list. An invented list with nine names, for a problem."""

from _e1 import page
from _e1_label import pack

from chb.figlib import FULL, figure

LINES = ("15 to 30 \\%: zeolites", "5 to 15 \\%: anionic surfactants, oxygen-based bleaching agents", "less than 5 \\%: non-ionic surfactants, soap, polycarboxylates",
         "Enzymes (protease, amylase), perfume")
assert sum(len([w for w in t.split(": ")[-1].split(", ") if w]) for t in LINES) == 9


@figure("e1-08-prob-list", size=(FULL, 1.55), kind="drawing",
        alt="An invented pack with nine names: zeolites; anionic surfactants, oxygen-based bleaching agents; non-ionic surfactants, soap, polycarboxylates; protease, "
            "amylase; perfume.")
def problem(c):
    page(c, FULL, 1.55)
    pack(c, 1.6, 0.1, 10.3, 3.7, "PRODUCT X", LINES, colour="#475569")
