"""O1, Chapter 11, fig:cjg-problem-build. The scent of the female house fly, for a problem on paper."""

import math
from dataclasses import replace

from _o1_11 import centred, mol, page, words

from chb.figlib import FULL, figure

H = 1.85


@figure("o1-11-problem-build-on-paper", size=(FULL, H), aspect="auto", kind="structure",
        alt="The skeleton of (Z)-tricos-9-ene, a chain of 23 carbon atoms with one double bond after the ninth of them, both parts of the chain on one side.")
def scent(c):
    page(c, FULL, H)
    m = mol("9z-tricos-9-ene")
    a = math.radians(-30)                 # both parts of the chain then rise from the double bond at 30 degrees
    tilted = replace(m, xy=[(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for x, y in m.xy])
    d = centred(c, tilted, 6.73, 2.75, bond=0.45)
    words(c, 6.73, 0.45, "(Z)-tricos-9-ene")
    assert d.box[0] > 0.1
