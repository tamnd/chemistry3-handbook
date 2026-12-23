"""E1, Chapter 12, fig:pil-jobs. Eight jobs of the parts of a tablet, and a substance for each."""

from _e1_12 import STRUT

from chb.figlib import FULL, figure
from chb.figlib.table import Table

ROWS = [("active ingredient", "acts on the body", "named on the pack"),
        ("filler", "gives it its size", "lactose, cellulose"),
        ("binder", "holds the grains together", "starch paste, povidone"),
        ("lubricant", "stops it sticking to the steel", "magnesium stearate"),
        ("disintegrant", "bursts the tablet in water", "croscarmellose sodium"),
        ("glidant", "lets the powder run evenly", "fine silica"),
        ("coat", "hides a taste, or lets go slowly", "hypromellose"),
        ("colour, flavour", "helps the eye and the tongue", "iron oxide, mint")]
assert len(ROWS) == 8


@figure("e1-12-jobs-in-a-tablet", size=(FULL, 2.7), kind="drawing",
        alt="A table with eight rows: active ingredient, filler, binder, lubricant, disintegrant, glidant, coat, and colour or flavour. Each row has the job in a few "
            "words and a substance that does it.")
def jobs(c):
    t = Table(c, [[STRUT + x for x in r] for r in ROWS], head=[STRUT + x for x in ("part", "its job", "for example")], align="left", height=0.62, pad=0.2)
    t.tint(row=0)
