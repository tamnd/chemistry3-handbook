"""O1, Chapter 13, fig:oxy-shelf-rules. Five rules for ethers on a shelf, and what each of them stops."""

from _o1_13 import WRONG, arrow, lines, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

COLOURS = "real"
H = 3.2
BROWN = "#7A4A1E"
RULES = (("Close the bottle after each use.", "new oxygen that comes in"),
         ("Keep it in dark glass, away from heat.", "light and heat that start a chain"),
         ("Write the dates on the label.", "a bottle of unknown age"),
         ("Test it or throw it away in time.", "peroxide that gathers for years"),
         ("Never boil it down to dryness.", "a last spoonful of peroxide"))


def icon(c, k, x, y):
    if k == 0:                                           # a cap on a neck
        c.rounded_rect(x - 0.2, y + 0.02, x + 0.2, y + 0.34, 0.05, fill="#1F2937", color="ink", width=0.6)
        c.path([(x - 0.14, y), (x - 0.14, y - 0.14), (x - 0.36, y - 0.36), (x + 0.36, y - 0.36), (x + 0.14, y - 0.14), (x + 0.14, y)], color="ink", width=0.8, closed=True, fill=BROWN)
    elif k == 1:                                         # a brown bottle with light that stays out
        c.rounded_rect(x - 0.02, y - 0.38, x + 0.36, y + 0.18, 0.06, fill=BROWN, color="ink", width=0.7)
        c.rounded_rect(x + 0.08, y + 0.18, x + 0.26, y + 0.36, 0.03, fill="#1F2937", color="ink", width=0.6)
        for s in (-0.16, 0.0, 0.16):
            c.segment((x - 0.4, y - 0.1 + s), (x - 0.1, y - 0.1 + s), color="#D97706", width=1.1)
    elif k == 2:                                         # a label with three lines
        c.rounded_rect(x - 0.34, y - 0.34, x + 0.34, y + 0.34, 0.04, fill="white", color="ink", width=0.8)
        for s, ink in ((0.17, "muted"), (0.0, "muted"), (-0.17, WRONG)):
            c.segment((x - 0.22, y + s), (x + 0.22, y + s), color=ink, width=1.2)
    elif k == 3:                                         # a page of a calendar
        c.rounded_rect(x - 0.32, y - 0.34, x + 0.32, y + 0.3, 0.04, fill="white", color="ink", width=0.8)
        c.polygon([(x - 0.32, y + 0.1), (x + 0.32, y + 0.1), (x + 0.32, y + 0.3), (x - 0.32, y + 0.3)], fill=WRONG, color="ink", width=0.6)
        words(c, x, y - 0.13, "12")
    else:                                                # a round flask with a rest that stays
        c.circle((x, y - 0.08), 0.3, fill="white", color="ink", width=0.8)
        c.path([(x - 0.27, y - 0.2), (x + 0.27, y - 0.2), (x + 0.15, y - 0.34), (x - 0.15, y - 0.34)], color=None, closed=True, fill="#93C5FD")
        c.path([(x - 0.08, y + 0.2), (x - 0.08, y + 0.4)], color="ink", width=0.8)
        c.path([(x + 0.08, y + 0.2), (x + 0.08, y + 0.4)], color="ink", width=0.8)


@figure("o1-13-what-the-shelf-rules-say", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with five rules and what each stops. Close the bottle: new oxygen. Dark glass, away from heat: light and heat that start a chain. Dates on the label: a bottle of "
            "unknown age. Test it or throw it away in time: peroxide that gathers for years. Never boil it down to dryness: a last spoonful of peroxide.")
def shelf_rules(c):
    page(c, FULL, H)
    words(c, 1.45, 7.8, "the rule", "accent", "right")
    words(c, 8.55, 7.8, "what it stops", "accent", "right")
    for k, (rule, stops) in enumerate(RULES):
        y = 6.8 - 1.45 * k
        c.rounded_rect(0.15, y - 0.6, 13.3, y + 0.6, 0.1, fill=tint("accent", 0.94), color=None, layer=FILL)
        icon(c, k, 0.75, y)
        words(c, 1.45, y, rule, pos="right")
        c.segment((7.65, y), (8.25, y), color=WRONG, width=1.2)
        c.segment((8.25, y - 0.2), (8.25, y + 0.2), color=WRONG, width=2.0)
        words(c, 8.55, y, stops, pos="right")
    assert arrow and lines
