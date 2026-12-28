"""O3, Chapter 14: what was known when."""

from _o3_14_draw import FULL, page, GREY, grid, figure


@figure("o3-14-what-was-known-when", size=(FULL, 3.4), aspect="auto", kind="story",
        alt="A table with four rows for the years 1950, 1966, 1970 and 2013. The columns say what was on the table and what a "
            "fair reader could say. In 1950 and 1966 both models live. In 1970 model B leads. In 2013 only B is left for this "
            "ion.")
def what_was_known_when(c):
    page(c, FULL, 3.4)
    rows_ = [["in", "on the table", "a fair reader could say"],
             ["1950", ["a factor of 350,", "one hand in, no hand out"], ["One free ion with a hand is out.", "Both A and B are left."]],
             ["1966", ["the gap explains the product,", "large groups slow the ester"], ["The rates decide nothing.", "Look into the valley!"]],
             ["1970", ["one line at $-159$ °C,", "and it stands at 121 ppm"], ["B leads. A needs a pass below", "19 kJ/mol and an odd mean."]],
             ["2013", ["one heavy hydrogen, 5 K,", "a crystal at 40 K"], ["Only B is left, for this ion,", "in strong acid and in a crystal."]]]
    grid(c, 0.1, 8.4, (1.3, 5.6, 6.35), rows_, high=1.8, head=0.7, inks={0: GREY})
