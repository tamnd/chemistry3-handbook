"""A1, Chapter 3, fig:std-weather. The mass of four powders after a week, against the humidity of the room. The slopes are invented."""

from _a1_03 import SALT, STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

START, END, LIMIT, SPEED = 5.00, 2.17, 69.0, 0.00992      # g, g, percent, g per day and percent
DRINK = 0.012                                             # g per day and percent above the limit of a salt or of sugar


def soda(h, days=7):
    return max(END, START - SPEED * days * max(LIMIT - h, 0))


def other(h, limit, days=7):
    return START + DRINK * days * max(h - limit, 0)


assert round(START * (105.99 + 18.015) / 286.14, 2) == END and round(soda(45), 2) == 3.33
FLOOR = LIMIT - (START - END) / (7 * SPEED)


@figure("a1-03-weather-slider", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Mass after a week against the humidity from 20 to 95 percent. Washing soda has 2.17 g up to 28 percent, 3.33 g at 45 percent and 5.00 g from 69 percent on. Baking "
            "soda stays at 5.00 g. Table salt gains above 75 percent and sugar above 85 percent.")
def weather(c):
    page(c, FULL, 2.45)
    f = ph.Frame(c, (20, 96), (1.5, 7), box=(1.1, 1.1, 11.0, 5.75))
    f.axes("", "", "", "", xticks=(20, 30, 40, 50, 60, 70, 80, 90), yticks=(2, 3, 4, 5, 6, 7), grid=True)
    c.curve(f.pts([20, 95], [START, START]), color="muted", width=1.3)
    c.curve(f.pts([20, FLOOR, LIMIT, 95], [END, END, START, START]), color="#B45309", width=2.2)
    c.curve(f.pts([75, 95], [START, other(95, 75)]), color=SALT, width=2.0)
    c.curve(f.pts([85, 95], [START, other(95, 85)]), color="#86198F", width=2.0, dash="dashed")
    for h, ink in ((69, "#B45309"), (75, SALT), (85, "#86198F")):
        c.circle(f(h, START), 0.09, n=24, fill="white", color=ink, width=1.6)
    c.text(f(95.5, other(95, 75)) + (0.05, 0), STRUT + "table salt", pos="right", color=SALT)
    c.text(f(95.5, other(95, 85)) + (0.05, 0), STRUT + "sugar", pos="right", color="#86198F")
    c.text(f(95.5, START) + (0.05, -0.05), STRUT + "baking soda", pos="right", color="mutedtext")
    c.text(f(50, 3.3), STRUT + "washing soda", pos="right", color="#B45309")
    c.text((1.25, 6.02), STRUT + "mass after a week, g", pos="right", color="mutedtext")
    c.text((11.0, 0.3), STRUT + "humidity of the room, \\%", pos="left", color="mutedtext")
