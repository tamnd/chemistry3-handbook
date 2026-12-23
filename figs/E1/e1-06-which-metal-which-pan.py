"""E1, Chapter 6, fig:pan-table. Four metals of pans: how they lead heat, how heavy they are, and what the food touches."""

import math

from _e1 import page

from chb.figlib import FULL, figure
from chb.figlib.table import Table

FLOOR = math.pi * 12**2 * 0.3                                                         # cubic centimetres: 24 cm wide, 3 mm thick
METALS = (("aluminium", 240, 2.70, "its own oxide, or a coating"), ("stainless steel", 16, 7.9, "its own oxide, with chromium"),
          ("iron", 69, 7.87, "a coat of old oil"), ("copper", 392, 8.96, "a lining of tin or steel"))


@figure("e1-06-which-metal-which-pan", size=(FULL, 1.65), kind="drawing",
        alt="A table with four metals. Aluminium conducts 240 watts for each metre and degree, its floor has 366 g, and the food touches its oxide "
            "or a coating. Stainless steel: 16, 1072 g, its oxide with chromium. Iron: 69, 1068 g, a coat of old oil. Copper: 392, 1216 g, a "
            "lining of tin or steel.")
def which(c):
    page(c, FULL, 1.65)
    rows = [[name, str(k), f"{round(FLOOR * d)} g", touch] for name, k, d, touch in METALS]
    Table(c, rows, head=["metal", "conducts, W/(m K)", "mass of the floor", "what the food touches"], widths=[2.8, 3.1, 2.9, 4.5], height=0.62, at=(0.08, 3.9))
