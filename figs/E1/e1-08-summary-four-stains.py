"""E1, Chapter 8, fig:lau-summary. The chapter in one picture: the water first, then four stains and what takes each out, then the brightener."""

from _e1 import page, tint
from _e1_08 import BLOOD, BUTTER, JOBS, SAND, STRUT, TEA, job, stain

from chb.figlib import FILL, FULL, figure

COLOURS = "real"
ROWS = (("butter", BUTTER, 1, "surfactants lift it off", "out with the water"), ("blood", BLOOD, 3, "enzymes cut it in pieces", "out with the water"),
        ("tea", TEA, 4, "bleach breaks its colour", "a rest can stay"), ("sand", SAND, None, "movement shakes it loose", "out with the water"))


def band(c, y, k, words):
    colour = JOBS[k][1]
    c.path([(0.1, y - 0.4), (13.35, y - 0.4), (13.35, y + 0.4), (0.1, y + 0.4)], closed=True, color=colour, width=1.0, fill=tint(colour, 0.88), layer=FILL)
    job(c, (0.5, y), k)
    c.text((0.9, y), STRUT + words, pos="right", gap=0)


@figure("e1-08-summary-four-stains", size=(FULL, 2.65), kind="drawing",
        alt="At the top a band: builders take calcium out of the water first. Then four rows. Butter: surfactants lift it off. Blood: enzymes cut it. Tea: bleach breaks its "
            "colour, and a rest can stay. Sand: movement shakes it loose. At the bottom a band: the brightener adds blue light and takes nothing out.")
def summary(c):
    page(c, FULL, 2.65)
    band(c, 6.25, 2, "first the water: builders take the calcium away")
    for i, (name, colour, k, does, where) in enumerate(ROWS):
        y = 5.2 - 1.03 * i
        if name == "sand":
            for u, v in ((-0.3, 0), (-0.12, 0.13), (0.02, -0.08), (0.18, 0.1), (0.3, -0.05), (-0.2, -0.16), (0.1, 0.25)):
                c.circle((0.9 + u, y + v), 0.055, color=colour, fill=colour, width=0.3)
        else:
            stain(c, (0.9, y), 0.36, colour, seed=i + 2)
        c.text((1.6, y), STRUT + name, pos="right", gap=0)
        c.arrow((3.0, y), (3.8, y), width=1.1)
        if k:
            job(c, (4.3, y), k)
        c.text((4.75, y), STRUT + does, pos="right", gap=0)
        c.arrow((8.9, y), (9.7, y), width=1.1)
        c.text((10.0, y), STRUT + where, pos="right", gap=0, color="ink" if k != 4 else "#BE123C")
    band(c, 1.1, 5, "last the look: a brightener adds blue light, and it takes nothing out")
    c.text((6.7, 0.3), STRUT + "chemistry, warmth, time and movement do it together", color="mutedtext")
