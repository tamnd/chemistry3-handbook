"""S13, Chapter 3, fig:zed-isotopes-in-a-lamp. A neon lamp and the three kinds of atoms in it."""

from _s13 import PROTON, page
from _s13_03 import spread

from chb.figlib import FULL, figure, tint


@figure("s13-03-misconception-isotope-danger", size=(FULL, 1.9), kind="drawing",
        alt=("On the left a glowing red lamp in the form of a bent tube. A lens shows eleven atoms in it: ten are marked 20 and one "
             "is marked 22. On the right stands: neon-20, neon-21 and neon-22, each of them stable."))
def lamp(c):
    page(c, FULL, 1.9)
    tube = [(0.7, 1.0), (0.7, 3.6), (1.5, 1.6), (2.3, 3.6), (2.3, 1.0)]
    c.path(tube, color=tint("#DC2626", 0.6), width=7.0)
    c.path(tube, color="#DC2626", width=2.6)
    c.text((1.5, 0.45), "a neon lamp", pos="center", size="footnotesize")
    c.circle((6.0, 2.5), 1.95, color="ink", width=1.0, fill=tint("#DC2626", 0.95))
    c.segment((2.35, 3.0), (4.6, 3.85), color="muted", width=0.6)
    c.segment((2.35, 2.9), (4.4, 1.4), color="muted", width=0.6)
    for k, (x, y) in enumerate(spread(11, 6.0, 2.5, 0.0, 1.55)):
        odd = k == 7
        c.circle((x, y), 0.29, color=PROTON if odd else "muted", width=1.5 if odd else 0.7, fill="white")
        c.label((x, y), "22" if odd else "20", pos="center", size="scriptsize")
    for y, words in ((3.8, "neon-20: stable"), (2.7, "neon-21: stable, and rare"), (1.6, "neon-22: stable")):
        c.text((8.7, y), words, pos="right", gap=0)
