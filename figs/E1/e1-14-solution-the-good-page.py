"""E1, Chapter 14, the figure of the solution of exr:day-bad-page. The same page without the six faults."""

from _e1 import page
from _e1_14b import filled

from chb.figlib import WIDE, figure

ROWS = (("Thing", ["one orange of a bag of six, bought on Monday"]), ("Question", ["How many mg of vitamin C are in 100 mL of", "its juice, pressed today?"]),
        ("Danger", ["iodine: an adult, glasses, gloves; no drink"]), ("Method", ["5.0 mL of juice, 15 mL of water, starch, drops", "until the blue stays 20 s; three runs of each"]),
        ("Table", ["33, 34, 32; standard of 2.0 mg: 29, 28, 30"]), ("Picture", ["cup, syringe and drop, with their names"]),
        ("Sentence", ["The juice of this orange, pressed on 5 May, had", "46 ± 2 mg of vitamin C in 100 mL."]), ("Sources", ["2.0 mg: from the label of the tablet, 1000 mg"]))
CHANGED = ("Question", "Danger", "Method", "Table", "Sentence", "Sources")


@figure("e1-14-solution-the-good-page", size=(WIDE, 3.32), kind="drawing",
        alt="The page repaired. The question names vitamin C, mg, 100 mL and today. Danger: iodine, an adult, glasses, gloves, no drink. The method has amounts and an end. All counts stand in the table. "
            "Sentence: the juice of this orange, pressed on 5 May, had 46 plus or minus 2 mg in 100 mL. Source: the label of the tablet.")
def good(c):
    page(c, WIDE, 3.32)
    filled(c, ROWS, top=8.25, marks=CHANGED)
