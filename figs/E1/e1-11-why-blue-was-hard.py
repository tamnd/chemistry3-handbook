"""E1, Chapter 11, fig:led-why-blue-was-hard. The years from the red LED to the prize for the blue one (nobelphysics2014)."""

from _e1 import page
from _e1_11 import LIGHT, words

from chb.figlib import FULL, figure

EVENTS = ((1959, "end of the 1950s", ["red LEDs"], LIGHT["red"], 1), (1986, "1986", ["a good crystal of", "gallium nitride"], "#6B7280", 1),
          (1992, "1992", ["bright blue light"], LIGHT["blue"], -1), (2014, "2014", ["Nobel Prize for", "the blue LED"], LIGHT["blue"], 1))


@figure("e1-11-why-blue-was-hard", size=(FULL, 1.75), kind="graph",
        alt="A line of time from 1955 to 2020. End of the 1950s: red LEDs. 1986: a good crystal of gallium nitride. 1992: bright blue light. 2014: Nobel Prize for "
            "the blue LED. A bracket over the time between red and blue says: more than thirty years.")
def story(c):
    page(c, FULL, 1.75)

    def at(year):
        return 0.4 + 12.4 * (year - 1955) / 65

    y = 1.7
    c.arrow((0.2, y), (13.3, y), width=1.1)
    for t in range(1960, 2021, 10):
        c.segment((at(t), y), (at(t), y - 0.12), width=0.9)
    for year, when, what, colour, side in EVENTS:
        x = at(year)
        c.segment((x, y), (x, y + 0.75 * side), color=colour, width=1.2)
        c.circle((x, y), 0.13, fill=colour, color="white", width=0.7)
        lines = [when, *what]
        words(c, x + (0.35 if year < 1960 else 0), y + side * (0.95 + 0.21 * (len(lines) - 1)) - (0 if side > 0 else 0.0), lines)
    c.path([(at(1959), y - 0.3), (at(1959), y - 0.5), (at(1990.5), y - 0.5), (at(1990.5), y - 0.3)], color="muted", width=0.9)
    words(c, at(1974), y - 0.85, "more than thirty years")
