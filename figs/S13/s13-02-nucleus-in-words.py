"""S13, Chapter 2, fig:foi-nucleus. The atom after 1911, with words at its two parts."""

from _s13 import ELECTRON, PROTON, page
from _s13_02 import cloud
from _s13_tags import part

from chb.figlib import BACK, WIDE, figure, tint


@figure("s13-02-nucleus-in-words", size=(WIDE, 1.75), kind="drawing",
        alt="An atom as a round pale cloud of blue dots with a red spot with a plus in the middle. Words at the spot: nucleus, all "
            "the plus and almost all the mass. Words at the cloud: the electrons, all the minus and almost no mass.")
def nucleus_in_words(c):
    page(c, WIDE, 1.75)
    x, y = 2.5, 2.22
    c.circle((x, y), 2.0, fill=tint(ELECTRON, 0.93), color=None, layer=BACK)
    cloud(c, x, y, 1.95, 170, 6)
    c.circle((x, y), 0.17, fill=PROTON, color="white", width=0.8)
    c.segment((x - 0.09, y), (x + 0.09, y), color="white", width=1.0)
    c.segment((x, y - 0.09), (x, y + 0.09), color="white", width=1.0)
    part(c, (x, y), "nucleus: all the plus,", (5.0, 2.95), colour=PROTON)
    c.text((5.0, 2.95), "almost all the mass", pos="below right", gap=5, color=PROTON)
    part(c, (x + 1.3, y - 0.9), "electrons: all the minus,", (5.0, 1.35), colour=ELECTRON, gap=0.1)
    c.text((5.0, 1.35), "almost no mass", pos="below right", gap=5, color=ELECTRON)
