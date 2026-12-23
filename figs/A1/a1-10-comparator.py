"""A1, Chapter 10, fig:bee-comparator. The colorimeter with two cups as a cut, and the two pictures in its eyepiece."""

from _a1_10 import ANALYTE, EDGE, STRUT, TEA, TITRANT, W, halves, page, seen, tint

from chb.figlib import FULL, figure

COLOURS = "real"
MM, END, TOP, LX, RX, MID = 0.05, 3.45, 5.55, 2.7, 5.9, 4.3       # rod ends stand still at END; the prisms sit on TOP
LEFT, RIGHT, SHARE = 20.0, 32.0, 0.625
assert LEFT == RIGHT * SHARE
LIGHT = "#FBE9A6"


def side(c, x, mm, share, to):
    """One cup with its rod, the light through both, and the prism that sends it to the middle. `to` is 1 or -1."""
    floor, colour = END - mm * MM, seen(TEA, mm, share)
    liquid = tint(seen(TEA, 40, share), 0.85)
    c.polygon([(x - 0.4, 1.05), (x + 0.4, 1.05), (x + 0.4, floor), (x - 0.4, floor)], fill=LIGHT, color=None)
    c.polygon([(x - 0.85, floor), (x + 0.85, floor), (x + 0.85, END + 0.45), (x - 0.85, END + 0.45)], fill=liquid, color=None)
    c.path([(x - 0.85, END + 1.0), (x - 0.85, floor), (x + 0.85, floor), (x + 0.85, END + 1.0)], color=EDGE, width=1.6)
    c.polygon([(x - 0.4, END), (x + 0.4, END), (x + 0.4, TOP), (x - 0.4, TOP)], fill=tint(colour, 0.6), color=EDGE, width=0.9)
    out = MID - to * 0.8                                                       # the outer edge of the light that leaves the prism
    c.polygon([(x - to * 0.4, TOP), (out, TOP), (MID, TOP + 0.8), (x + to * 0.4, TOP + 0.8)], fill="#E6EEF5", color=EDGE, width=0.9)
    c.polygon([(out, TOP + 0.8), (MID, TOP + 0.8), (MID, TOP + 1.25), (out, TOP + 1.25)], fill=colour, color=None)
    return floor


@figure("a1-10-comparator", size=(FULL, 3.4), aspect="auto", kind="apparatus",
        alt="An instrument as a cut. A mirror sends light up through two cups. A clear rod dips into each cup. Under the left rod the liquid is 20.0 mm thick, under the right one "
            "32.0 mm. Prisms bring both lights to one eye. Beside it two circles: with two different halves, not yet; with equal halves, equal.")
def comparator(c):
    page(c, FULL, 3.4)
    c.polygon([(1.6, 0.35), (7.0, 0.95), (7.0, 1.08), (1.6, 0.48)], fill="#C6D3DF", color=EDGE, width=0.9)
    c.text((7.2, 0.95), STRUT + "mirror", pos="right", color="mutedtext")
    for x, mm, share, to in ((LX, LEFT, 1.0, 1), (RX, RIGHT, SHARE, -1)):
        floor = side(c, x, mm, share, to)
        c.arrow((x, 1.25), (x, floor - 0.12), color="#C08A00", width=1.6)
        s = x - to * 1.12
        c.segment((x - to * 0.45, END), (s - to * 0.12, END), color="muted", width=0.7)
        c.segment((x - to * 0.9, floor), (s - to * 0.12, floor), color="muted", width=0.7)
        c.arrow((s, floor), (s, END), color=ANALYTE, width=1.0, both=True)
        c.text((s - to * 0.12, (floor + END) / 2), STRUT + f"{mm:.1f} mm", pos="left" if to > 0 else "right", color=ANALYTE)
    c.polygon([(MID - 0.95, TOP + 1.25), (MID + 0.95, TOP + 1.25), (MID + 0.95, TOP + 1.42), (MID - 0.95, TOP + 1.42)], fill="#C6D3DF", color=EDGE, width=0.9)
    y = TOP + 2.3
    c.path([(MID - 0.75, y), (MID - 0.35, y + 0.3), (MID + 0.35, y + 0.3), (MID + 0.75, y), (MID + 0.35, y - 0.3), (MID - 0.35, y - 0.3), (MID - 0.75, y)],
           color="ink", width=1.3)
    c.circle((MID, y), 0.24, fill="ink", color=None)
    c.text((MID + 0.95, y), STRUT + "one eye", pos="right", color="mutedtext")
    c.text((RX + 0.65, TOP + 0.4), STRUT + "two prisms", pos="right", color="mutedtext")
    c.text((RX + 0.65, TOP - 0.45), STRUT + "rod of clear glass", pos="right", color="mutedtext")
    knob = RX + 1.12
    c.path([(RX + 0.85, 2.05), (knob, 2.05)], color=EDGE, width=1.6)
    c.circle((knob + 0.2, 1.75), 0.32, fill="#E6EEF5", color=TITRANT, width=1.4)
    c.text((knob + 0.65, 1.75), STRUT + "knob", pos="right", color=TITRANT)
    for y, mm, words in ((5.0, 20, "not yet"), (2.1, RIGHT, "equal")):
        halves(c, 11.6, y, 1.0, seen(TEA, LEFT), seen(TEA, mm, SHARE))
        c.text((11.6, y - 1.35), STRUT + words)
