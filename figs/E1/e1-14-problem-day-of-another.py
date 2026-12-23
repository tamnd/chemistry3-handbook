"""E1, Chapter 14, the figure of exr:day-of-another. The days of a fisherman, a nurse and a student."""

from _e1 import page
from _e1_14 import box, say

from chb.figlib import FULL, figure

DAYS = (("A fisherman", "#0F6868", (("4:00", "black tea"), ("5:00", "lamp on the boat"), ("9:00", "net of nylon"), ("13:00", "bread"), ("16:00", "soap, hard water"), ("18:00", "paint on the hull"))),
        ("A nurse at night", "#1D4ED8", (("21:00", "soap, many times"), ("23:00", "plastic gloves"), ("1:00", "tablets for others"), ("3:00", "filter coffee"), ("5:00", "list on a pack"), ("8:00", "toothpaste"))),
        ("A student", "#B45309", (("7:30", "shampoo"), ("8:00", "phone on its cable"), ("12:00", "egg in a pan"), ("15:00", "cola"), ("19:00", "T-shirt in the wash"), ("22:00", "orange"))))


@figure("e1-14-problem-day-of-another", size=(FULL, 1.95), kind="drawing",
        alt="Three days with six stops each. A fisherman: black tea, lamp on the boat, net of nylon, bread, soap, hard water, paint on the hull. A nurse at night: soap, plastic gloves, tablets for others, filter "
            "coffee, list on a pack, toothpaste. A student: shampoo, phone on its cable, egg in a pan, cola, T-shirt in the wash, orange.")
def days(c):
    page(c, FULL, 1.95)
    for k, (name, colour, stops) in enumerate(DAYS):
        x = 0.1 + 4.48 * k
        box(c, x, 0.05, x + 4.3, 4.85, fill="#F8FAFC", colour=colour, width=0.9)
        box(c, x, 4.2, x + 4.3, 4.85, fill=colour, colour=colour, width=0.9)
        say(c, x + 2.15, 4.52, name, "white")
        c.segment((x + 1.25, 0.35), (x + 1.25, 3.9), color=colour, width=1.6)
        for n, (hour, thing) in enumerate(stops):
            y = 3.7 - 0.64 * n
            c.circle((x + 1.25, y), 0.09, color="white", width=0.8, fill=colour)
            say(c, x + 1.05, y, hour, "muted", "left")
            say(c, x + 1.45, y, thing, pos="right")
