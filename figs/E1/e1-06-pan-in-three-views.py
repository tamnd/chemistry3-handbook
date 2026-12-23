"""E1, Chapter 6, fig:pan-three-views. A steel pan: what you see, what is there, what the page says."""

import random

from _e1 import page
from _e1_06 import CHROME, IRON, OXYGEN, STEEL, atom, oxide, pan

from chb.figlib import FULL, MARK, figure


@figure("e1-06-pan-in-three-views", size=(FULL, 2.0), kind="three-views",
        alt="Three pictures side by side. What you see: a grey pan of bare metal. What is there: rows of iron and chromium atoms with a layer of "
            "oxygen and chromium ions on top. What the page says: two chromium ions with three plus charges and three oxygen ions with two minus "
            "charges give the formula of chromium oxide, and plus 6 and minus 6 make 0.")
def views(c):
    page(c, FULL, 2.0)
    for x, words in ((2.0, "what you see"), (6.7, "what is there"), (11.2, "what the page says")):
        c.text((x, 4.8), words, pos="center")
    for x in (4.35, 9.05):
        c.segment((x, 0.3), (x, 4.9), color="mutedtext", width=0.5)
    pan(c, 0.55, 1.9, 2.0, 0.75, 0.2, STEEL, 1.1)
    c.text((1.6, 1.3), "a bare metal", pos="center")
    r, rng = 0.17, random.Random(2)
    for j in range(5):
        for i in range(12):
            p = (4.8 + 2 * r * (i + 0.5 * (j % 2)), 0.75 + 1.732 * r * j)
            if p[0] < 8.7:
                atom(c, p, r, CHROME if rng.random() < 0.2 else IRON)
    oxide(c, 4.63, 8.87, 2.13, 3, 0.15, 0.85, 5)
    c.text((6.7, 3.4), "a skin of oxide", pos="center")
    c.text((6.7, 0.25), "the metal below", pos="center")
    for k in range(2):
        p = (10.65 + 1.1 * k, 3.75)
        c.circle(p, 0.36, fill=CHROME, color=CHROME, layer=MARK)
        c.label(p, r"\mathrm{Cr^{3+}}", pos="center", size="footnotesize", color="white")
    for k in range(3):
        p = (10.1 + 1.1 * k, 2.8)
        c.circle(p, 0.36, fill=OXYGEN, color=OXYGEN, layer=MARK)
        c.label(p, r"\mathrm{O^{2-}}", pos="center", size="footnotesize", color="white")
    c.label((11.2, 1.8), r"2\times(+3)+3\times(-2)=0", pos="center")
    c.label((11.2, 1.0), r"\mathrm{Cr_2O_3}", pos="center")
