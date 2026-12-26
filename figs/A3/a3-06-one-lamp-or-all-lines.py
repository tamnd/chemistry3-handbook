"""A3, Chapter 6, fig:flm-which. Flame, furnace and plasma beside each other: needs, speed and elements at a time."""

from _a3 import page
from _a3_06 import GLOW, STEEL, grid

from chb.figlib import FULL, figure

H = 1.65


@figure("a3-06-one-lamp-or-all-lines", size=(FULL, H), kind="drawing",
        alt="A table with the columns flame, furnace and plasma. Each run asks one metal in the flame and in the furnace, and many in the plasma. The flame and the plasma need millilitres of the sample, the furnace a drop. "
            "The flame gives 250 to 350 readings in an hour, the furnace 20 to 30, the plasma up to 3,000 with many detectors.")
def which(c):
    page(c, FULL, H)
    rows = [("", "flame and lamp", "furnace and lamp", "plasma"),
            ("metals in one run", "one", "one", "many"),
            ("sample for a run", "millilitres", "a drop", "millilitres"),
            ("readings in an hour", "250 to 350", "20 to 30", "up to 3,000")]
    grid(c, 0.2, 4.0, (3.8, 3.05, 3.15, 3.0), rows, h=0.92, inks={1: GLOW, 2: STEEL, 3: "#86198F"})
