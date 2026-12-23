"""E1, Chapter 12, fig:pil-list. An invented pack, and the job of each line on its list, with one job missing."""

from _e1 import page
from _e1_12 import ACTIVE, words
from _e1_label import pack

from chb.figlib import FULL, figure

LINES = ["500 mg of substance A", "maize starch", "cellulose", "povidone", "magnesium stearate"]
JOBS = ["the active ingredient, with its amount", "swells in water and bursts the tablet", "?   which job is missing", "holds the grains together",
        "keeps the powder from sticking to the steel"]


@figure("e1-12-list-of-a-tablet", size=(FULL, 1.75), kind="drawing",
        alt="An invented pack with the name Lumora. Each tablet has 500 mg of substance A. The other ingredients are maize starch, cellulose, povidone and "
            "magnesium stearate. A line goes from each to its job. The job of the cellulose is a question mark.")
def list_of_a_tablet(c):
    page(c, FULL, 1.75)
    ends = pack(c, 0.3, 0.1, 4.7, 4.1, "Lumora", LINES, colour="#1D4ED8", head="One tablet contains:", marks=(0,))
    for k, ((_, (x, y)), job) in enumerate(zip(ends, JOBS, strict=True)):
        c.segment((x + 0.1, y), (x + 0.95, y), color="muted", width=0.7)
        words(c, x + 1.1, y, job, pos="right", color=ACTIVE if k == 0 else "ink")
    words(c, 6.1, 3.72, "what it is there for", pos="right", color="mutedtext")
