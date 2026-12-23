"""P3, Chapter 11, fig:osm-plants. The work for a cubic metre of drinking water: from a river, the least from the sea, and real plants."""

from _p3_11 import BRINE, ICE, WATER, page, rect, tint, words

from chb.figlib import WIDE, figure

ROWS = [("river or ground water", 0.29, WATER), ("sea: the least for half", 0.99, ICE), ("sea: new designs", 2.5, BRINE), ("sea: Mediterranean", 3.0, BRINE), ("sea: the Gulf", 4.0, BRINE)]


@figure("p3-11-real-plants", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="Bars for the work in kilowatt hours for a cubic metre of drinking water. River or ground water 0.29, the least work from the sea for half of the water 0.99, new designs 2.5, plants at the Mediterranean 3, plants at the Gulf 4.")
def plants(c):
    page(c, WIDE, 2.4)
    x0, one = 4.5, 1.32
    for v in range(5):
        c.segment((x0 + one * v, 1.15), (x0 + one * v, 5.85), color="light", width=0.7)
        words(c, x0 + one * v, 0.85, str(v), "mutedtext", size="footnotesize")
    words(c, x0 + 2 * one, 0.35, "kWh for a cubic metre", "mutedtext")
    for k, (name, v, col) in enumerate(ROWS):
        y = 5.45 - 0.95 * k
        rect(c, x0, y - 0.27, x0 + one * v, y + 0.27, tint(col, 0.45), col, 1.0)
        words(c, x0 - 0.15, y, name, pos="left")
        words(c, x0 + one * v + 0.12, y, f"{v:g}", col, pos="right")
    c.segment((x0, 1.15), (x0, 5.85), color="ink", width=1.0)
