"""F2, Chapter 6, fig:bat-cold-burns-too. Skin on a hot and on a cold piece of metal: the heat goes the other way, and the skin is hurt in both cases."""

from _f2_06 import COLD, HOT, STEEL, tint

from chb.figlib import FULL, figure

SKIN = "#C98F62"


@figure("f2-06-cold-burns-too", size=(FULL * 0.92, 2.3), panels=2, kind="drawing",
        alt="A fingertip on a block of metal, twice. On the left the metal is hot and the arrows for the heat go up into the finger. On the right the metal is at −78 °C and the arrows go down out of the finger. "
            "In both drawings the skin where it touches the metal is marked as hurt.")
def burns(a, b):
    for c, colour, words, up in ((a, HOT, "150 °C", True), (b, COLD, "\u221278 °C", False)):
        c.view(-8, 8, -3.4, 7.4)
        c.path([(-5.5, -3), (5.5, -3), (5.5, 0), (-5.5, 0)], closed=True, fill=tint(colour, 0.55), color=STEEL, width=1.0)
        c.text((0, -2.2), words, gap=0, size="small")
        c.path([(-1.6, 7.2), (-2.3, 5.0), (-2.3, 1.6), (-1.7, 0.35), (-0.8, 0.02), (0.8, 0.02), (1.7, 0.35), (2.3, 1.6), (2.3, 5.0), (1.6, 7.2)], smooth=True, fill=tint(SKIN, 0.45), color=SKIN, width=1.1)
        c.path([(-1.75, 0.45), (-0.8, 0.02), (0.8, 0.02), (1.75, 0.45), (0.9, 0.95), (-0.9, 0.95)], closed=True, smooth=True, fill=tint("#7A1F1F", 0.25), color=None)
        for x in (-1.0, 0.0, 1.0):
            c.arrow(*(((x, -1.3), (x, 2.6)) if up else ((x, 2.6), (x, -1.3))), color=colour, width=2.0)
        c.segment((1.6, 0.6), (3.6, 1.6), width=0.7)
        c.text((3.7, 1.7), "hurt", pos="right", gap=0, size="small")
    a.caption, b.caption = "heat comes in", "heat goes out"
