"""F2, Chapter 12, fig:nbk-problem-repair. A page with a yield that cannot be true. The cause stands on the page."""

from datetime import date

from _f2_12 import hand, page

from chb.figlib import figure

DISH1, DISH2, SALT, BOTH = 41.2, 35.6, 5.0, 45.9
assert date(2026, 6, 10).strftime("%a") == "Wed" and date(2026, 6, 12).strftime("%a") == "Fri" and date(2026, 6, 13).strftime("%a") == "Sat"
WRONG, RIGHT = round(BOTH - DISH2, 1), round(BOTH - DISH1, 1)
assert (WRONG, RIGHT, round(100 * WRONG / SALT), round(100 * RIGHT / SALT)) == (10.3, 4.7, 206, 94)
LINES = ["Wed 10 June 2026", "Aim: get salt back from water. How much is lost?", "14:02 dish 1, empty 41.2 g; dish 2, empty 35.6 g", "14:05 5.0 g salt into 45.0 g tap water, stirred",
         "14:12 clear, no grain left. All of it into dish 1", "Fri 12 June: dry. Dish with salt: 45.9 g", "Sat 13 June: dish with salt: 45.9 g",
         f"salt: {BOTH} - {DISH2} = {WRONG} g", f"{WRONG} g of 5.0 g is 206 %. Why??"]


@figure("f2-12-problem-repair", size=(4.25, 4.75 / 2.54), kind="drawing", alt="Page 44 by hand with nine lines. " + ". ".join(LINES).replace("%.", "percent.") + ".")
def problem_repair(c):
    c.view(0, 10.8, 0, 4.75)
    line = page(c, 0.05, 0.1, 10.7, 4.7, step=0.47)
    hand(c, 10.5, line(0), "44", pos="left")
    for i, s in enumerate(LINES):
        hand(c, 0.35, line(i), s)
