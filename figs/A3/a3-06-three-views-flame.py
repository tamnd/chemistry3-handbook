"""A3, Chapter 6, fig:flm-three-views. Sodium in a flame: what you see, the atoms, and the step between two levels."""

from _a3 import ANALYTE, BLANK, page, tint
from _a3_06 import GLOW, HOT, atom, burner, flame, wave, words

from chb.figlib import FULL, figure

H = 2.6
SODIUM = ((6.2, 4.6), (7.7, 5.0), (6.6, 2.6))
GAS = ((5.55, 5.2), (6.9, 5.35), (5.6, 3.7), (8.1, 4.2), (5.9, 2.2), (7.6, 2.4), (8.0, 3.1), (6.6, 3.8), (7.1, 4.4), (5.6, 2.9), (7.2, 2.95), (8.2, 5.4), (8.2, 2.0), (6.3, 5.5))


@figure("a3-06-three-views-flame", size=(FULL, H), kind="three-views",
        alt="Three pictures. A yellow flame over a burner. Four sodium atoms among many grey particles of hot gas, one of the four with rays round it. Two levels of a sodium atom, "
            "with an arrow of 2.10 electronvolts from the lower to the upper one, and yellow light that leaves.")
def views(c):
    page(c, FULL, H)
    burner(c, 2.2, 1.9, 0.6, 0.55)
    flame(c, 2.2, 1.9, 1.9, 4.2, fill="#FACC15", core=False)
    c.polygon([(5.2, 1.6), (8.5, 1.6), (8.5, 5.9), (5.2, 5.9)], fill=tint(HOT, 0.65), color="muted", width=0.8)
    for p in GAS:
        atom(c, *p, 0.11, BLANK, open_=True)
    for p in SODIUM:
        atom(c, *p, 0.16)
    atom(c, 6.85, 3.25, 0.16, bright=True)
    c.segment((10.0, 2.2), (12.0, 2.2), color="ink", width=2.0)
    c.segment((10.0, 5.2), (12.0, 5.2), color="ink", width=2.0)
    atom(c, 11.0, 5.2, 0.13)
    atom(c, 11.5, 2.2, 0.13, open_=True)
    c.arrow((10.4, 2.2), (10.4, 5.15), color=ANALYTE, width=1.4)
    words(c, 10.25, 3.7, "2.10 eV", pos="left", color=ANALYTE)
    wave(c, 11.3, 3.9, 13.2, 3.9, color=GLOW)
    words(c, 12.2, 3.45, "yellow", color=GLOW)
    for x, t in ((2.2, "what you see"), (6.85, "the atoms"), (11.0, "the step")):
        words(c, x, 0.65, t)
