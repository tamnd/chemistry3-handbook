"""F2, Chapter 2, fig:lbl-flame-at-home. One picture on a spray can, a bottle and a gas bottle."""

from _f2_label import GLASS, LIQUID, SAY, bottle, can, card, cylinder, tint
from _f2_ghs import pictogram

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-02-flame-at-home", size=(FULL, 2.35), panels=3, kind="drawing",
        alt="Three things with the flame diamond. A: a spray can, Extremely flammable aerosol. B: a bottle of propan-2-ol, Highly flammable "
            "liquid and vapour. C: a small gas bottle with propane, Extremely flammable gas.")
def flame_at_home(a, b, d):
    for c, cap in zip((a, b, d), ("a spray can", "propan-2-ol, for rubbing", "propane, for camping"), strict=True):
        c.view(-2.15, 2.15, -1.0, 4.9)
        c.caption = cap
    can(a, 0, 0, 2.0, 3.9)
    pictogram(a, 0, 2.2, 0.85, "GHS02")
    bottle(b, 0, 0, 2.5, 4.2, colour=GLASS, k=0.85)
    b.path([(-1.25, 0.1), (-1.15, 0), (1.15, 0), (1.25, 0.1), (1.25, 2.9), (-1.25, 2.9)], closed=True, fill=tint(LIQUID, 0.8), color=None)
    card(b, -1.05, 0.5, 1.05, 2.6)
    pictogram(b, 0, 1.55, 0.85, "GHS02")
    cylinder(d, 0, 0, 2.7, 3.4)
    pictogram(d, 0, 1.6, 0.85, "GHS02")
    for c, code in ((a, "H222"), (b, "H225"), (d, "H220")):
        w = SAY[code].split(" ")
        k = 1 if code == "H220" else 2
        c.text((0, -0.35), " ".join(w[:k]), gap=0)
        c.text((0, -0.76), " ".join(w[k:]), gap=0)
