"""E1, Chapter 14, fig:day-line. Fourteen stops of an invented day: hour, thing, the small thing that works, a number."""

from _e1 import page
from _e1_14 import box, say

from chb.figlib import FULL, figure, tint

DARK = "#1E3A5F"
STOPS = (("7:00", "soap", "a surfactant", "0.01 g covers 4 square metres", 1), ("7:05", "conditioner", "an ion with a long tail", "6 mg cover a head of hair", 2),
         ("7:10", "toothpaste", "the fluoride ion", "0.36 mg on the brush", 3), ("7:30", "filter coffee", "caffeine", "90 mg in 200 mL", 5),
         ("12:00", "sunscreen", "an ultraviolet filter", "SPF 30 lets 1/30 through", 4), ("12:30", "steel pan", "its skin of chromium oxide", "5 nm thick", 6),
         ("15:00", "cake", "carbon dioxide", "1.5 L from 5 g of baking soda", 7), ("16:00", "laundry", "the calcium ion", "2.65 g of washing soda for 10 L", 8),
         ("17:00", "kettle", "calcium carbonate", "0.11 g of crust in a day", 9), ("18:00", "painted wall", "long chains, white grains", "0.040 mm of dry paint", 10),
         ("20:00", "lamp", "an electron in a crystal", "2.76 eV for blue light", 11), ("21:00", "headache tablet", "one kind of molecule", r"300 mg are $1.0\times10^{21}$ of them", 12),
         ("21:30", "a pack", "the names on its list", "1 percent, below the line", 13), ("22:00", "orange", "vitamin C", "46 mg in 100 mL of juice", 14))


@figure("e1-14-day-on-one-line", size=(FULL, 3.55), kind="graph",
        alt="A line from 7 in the morning to 10 at night with fourteen stops. Each has a thing, the small thing that does the work, a number and a chapter. For example at "
            "7:30 filter coffee, caffeine, 90 mg in 200 mL, Chapter 5, and at 17:00 the kettle, calcium carbonate, 0.11 g of crust in a day, Chapter 9.")
def day(c):
    page(c, FULL, 3.55)
    top, step = 8.0, 0.583
    say(c, 2.0, 8.65, "thing", "muted", "right")
    say(c, 4.6, 8.65, "what does the work", "muted", "right")
    say(c, 8.5, 8.65, "a number", "muted", "right")
    say(c, 13.3, 8.65, "ch.", "muted", "left")
    c.segment((1.55, top + 0.25), (1.55, top - 13 * step - 0.3), color=DARK, width=2.4)
    for k, (hour, thing, small, number, ch) in enumerate(STOPS):
        y = top - k * step
        if k % 2 == 0:
            box(c, 1.85, y - 0.29, 13.35, y + 0.29, fill=tint(DARK, 0.93), colour="white", width=0.1)
        c.circle((1.55, y), 0.12, color="white", width=1.0, fill="#E8862E")
        say(c, 1.3, y, hour, pos="left")
        say(c, 2.0, y, thing, pos="right")
        say(c, 4.6, y, small, pos="right")
        say(c, 8.5, y, number, pos="right")
        say(c, 13.2, y, str(ch), "muted", "left")
