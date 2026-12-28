"""I3, Chapter 7, the opening, in the colour of the solution: fig:oxa-opening."""

from _i3 import bold, page, say
from chb.figlib import FULL, figure, tint

COLOURS = "real"
YELLOW, ORANGE = "#EAB308", "#EA580C"


def flask(c, x, y, hue):
    """A closed flask with a solution, its floor at (x, y)."""
    side = lambda h: 1.45 - 1.0 * h / 3.1                                # half the width at the height h
    c.polygon([(x - side(0), y), (x + side(0), y), (x + side(1.25), y + 1.25), (x - side(1.25), y + 1.25)], fill=tint(hue, 0.45), color=None, width=0)
    c.segment((x - side(1.25), y + 1.25), (x + side(1.25), y + 1.25), color=hue, width=1.2)
    c.path([(x - 0.45, y + 4.1), (x - 0.45, y + 3.1), (x - 1.45, y), (x + 1.45, y), (x + 0.45, y + 3.1), (x + 0.45, y + 4.1)], color="#334155", width=1.4)
    c.polygon([(x - 0.4, y + 3.75), (x + 0.4, y + 3.75), (x + 0.52, y + 4.4), (x - 0.52, y + 4.4)], fill="#CBD5E1", color="#64748B", width=1.0)


@figure("i3-07-opening-yellow-comes-back", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Three closed flasks in a row. A yellow solution, an arrow with the word oxygen, an orange solution, an arrow with the words an inert gas, and a "
            "yellow solution again.")
def opening(c):
    page(c, FULL, 2.35)
    for x, hue, word in ((2.0, YELLOW, "yellow"), (6.73, ORANGE, "orange"), (11.46, YELLOW, "yellow again")):
        flask(c, x, 1.2, hue)
        say(c, x, 0.72, bold(word))
    for x, word, more in ((4.37, "oxygen", "comes in"), (9.1, "an inert gas", "sweeps it out")):
        c.arrow((x - 0.65, 3.55), (x + 0.65, 3.55), color="ink", width=1.6)
        say(c, x, 4.05, word)
        say(c, x, 3.05, more, color="mutedtext")
    say(c, 6.73, 0.2, "a drawing, not a photograph", color="mutedtext", size="small")
