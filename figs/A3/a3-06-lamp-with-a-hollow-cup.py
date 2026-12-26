"""A3, Chapter 6, fig:flm-lamp. A hollow cathode lamp, and the three things that happen in its cup."""

from _a3 import ANALYTE, BLANK, page, tint
from _a3_06 import GLASS, GLOW, STEEL, atom, ion, wave, words

from chb.figlib import FULL, figure

H = 2.5


@figure("a3-06-lamp-with-a-hollow-cup", size=(FULL, H), kind="apparatus",
        alt="On the left a glass bulb with a window. In it stand a small cup of metal, marked with a minus, and a rod marked with a plus. Light leaves through the window. On the right the cup is drawn larger in three moments: "
            "an ion of the noble gas flies to the wall, an atom of the metal leaves the wall, and this atom shines.")
def lamp(c):
    page(c, FULL, H)
    c.rounded_rect(0.4, 2.2, 5.0, 5.0, 0.7, fill=tint(GLASS, 0.5), color=STEEL, width=1.3)
    c.path([(2.0, 4.15), (2.95, 4.15), (2.95, 3.95), (2.2, 3.95), (2.2, 3.25), (2.95, 3.25), (2.95, 3.05), (2.0, 3.05)], closed=True, fill=ANALYTE, color=ANALYTE, width=0.6)
    c.segment((0.1, 3.6), (2.0, 3.6), color="ink", width=1.4)
    c.path([(0.1, 2.6), (3.6, 2.6)], color="ink", width=1.4)
    c.circle((3.6, 2.6), 0.1, n=20, fill="ink", color="ink")
    wave(c, 2.5, 3.6, 5.9, 3.6, color=GLOW, turns=9, width=1.4)
    words(c, 2.45, 4.5, "cup of the metal", color=ANALYTE)
    words(c, 1.0, 3.9, "minus")
    words(c, 1.0, 2.9, "plus")
    words(c, 2.7, 1.75, "glass bulb with a window", color="mutedtext")
    words(c, 2.7, 5.4, "a noble gas is in it", color="mutedtext")
    for k, (x, name) in enumerate(((7.6, "1  an ion hits"), (9.85, "2  an atom flies"), (12.1, "3  it shines"))):
        c.path([(x - 0.95, 5.0), (x - 0.95, 2.4), (x + 0.95, 2.4), (x + 0.95, 5.0), (x + 0.6, 5.0), (x + 0.6, 2.75), (x - 0.6, 2.75), (x - 0.6, 5.0)], closed=True, fill=tint(ANALYTE, 0.6), color=ANALYTE, width=0.9)
        words(c, x, 1.75, name)
        if k == 0:
            ion(c, x + 0.05, 4.3, 0.17, BLANK)
            c.arrow((x + 0.02, 4.05), (x - 0.12, 2.85), color=BLANK, width=1.2)
        if k == 1:
            atom(c, x - 0.1, 3.7, 0.14)
            c.arrow((x - 0.25, 2.8), (x - 0.13, 3.5), color=ANALYTE, width=1.2)
            ion(c, x + 0.32, 3.1, 0.17, BLANK)
        if k == 2:
            atom(c, x - 0.05, 3.5, 0.14, bright=True)
            wave(c, x, 3.95, x + 0.1, 5.6, color=GLOW)
    ion(c, 6.8, 0.75, 0.15, BLANK)
    words(c, 7.1, 0.75, "ion of the noble gas", pos="right")
    atom(c, 10.8, 0.75, 0.12)
    words(c, 11.05, 0.75, "metal atom", pos="right")
