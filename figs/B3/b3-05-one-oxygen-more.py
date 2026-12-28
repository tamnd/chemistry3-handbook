"""B3, Chapter 5, fig:dmg-one-oxygen. G and 8-oxoguanine in the same position."""

from _b3 import page, tint
from _b3_05 import frame, letter, words
from _b3_strand import FILL
from chb.figlib import FULL, figure


@figure("b3-05-one-oxygen-more", size=(FULL, 2.0), aspect="auto", kind="structure",
        alt="Two flat rings on their sugars. On the left G, whose nitrogen 7 bears no hydrogen. On the right 8-oxoguanine: carbon 8 has a red C=O group, and nitrogen 7 has a hydrogen. The edge with O, NH and NH2 is the same in both and is marked with a blue line.")
def one_oxygen_more(c):
    page(c, FULL, 2.0)
    for x, n, name in ((4.4, "G", "G"), (11.1, "O", "8-oxoguanine, oG")):
        m = letter(n, frame((x, 3.1), 0.55))
        m.draw(c, fill=tint(FILL["G"], 0.75), sugar=True, hot={"O8", "N7", ("C8", "O8")} if n == "O" else ())
        for a, d in (("C8", (0.0, 0.32) if n == "G" else (-0.3, -0.26)), ("N7", (0.05, 0.36))):
            words(c, m.at[a][0] + d[0], m.at[a][1] + d[1], a[1], colour="mutedtext")
        c.segment((x + 0.75, 1.35), (x + 0.75, 4.15), color="#2563EB", width=2.2)
        words(c, x + 0.9, 2.8, "C sits", "right", "#1D4ED8")
        words(c, x + 0.9, 2.35, "at this", "right", "#1D4ED8")
        words(c, x + 0.9, 1.9, "edge", "right", "#1D4ED8")
        words(c, x - 1.6, 0.4, name)
