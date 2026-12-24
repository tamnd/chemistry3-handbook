"""I2, Chapter 1, fig:wer-check-inner. Five formulas and two empty columns."""

from _i2_01 import f, page

from chb.figlib import FULL, figure
from chb.figlib import table as tb

FIVE = ("[Co(NH3)6]Cl3", "[CoCl2(NH3)4]Cl", "[Co(NO2)3(NH3)3]", "K2[PtCl4]", "[Co(en)3]Cl3")


@figure("i2-01-check-inner-or-outer", size=(FULL, 1.95), aspect="auto", kind="story",
        alt="A table with five formulas: cobalt with six ammonia and three chloride outside; cobalt with two chloride and four ammonia inside and "
            "one chloride outside; cobalt with three nitrite and three ammonia; potassium with platinum and four chloride; cobalt with three en "
            "and three chloride outside. The columns inside, outside and coordination number are empty.")
def check_inner_or_outer(c):
    page(c, FULL, 1.95)
    tb.Table(c, [[f(a), "?", "?", "?"] for a in FIVE], head=["formula", "inside, on the metal", "outside", "coordination number"], height=0.78,
             widths=[4.0, 3.6, 2.2, 3.3], at=(0.2, 4.85), align=["left", "center", "center", "center"])
