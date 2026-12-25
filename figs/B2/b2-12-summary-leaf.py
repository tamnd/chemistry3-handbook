"""B2, Chapter 12: the two workshops with their numbers for one CO2."""

from _b2_12 import ELECTRON, LEAF, PHOSPHATE, SUN, adp, arrow, atp, bow, lines, page, panel, photon, tray, words

from chb.figlib import FULL, figure

H = 2.7


@figure("b2-12-summary-leaf", size=(FULL, H), aspect="auto", kind="drawing",
        alt="The two workshops with numbers for one CO2. Nine photons and two water molecules go into the light workshop, and one O2 comes out. Two NADPH and three ATP go to the carbon "
            "workshop. One CO2 goes in there, and one CH2O of a sugar comes out.")
def summary(c):
    page(c, FULL, H)
    panel(c, 2.2, 1.2, 5.2, 5.6, SUN, 0.9, 1.3)
    panel(c, 8.4, 1.2, 11.4, 5.6, LEAF, 0.9, 1.3)
    lines(c, 3.7, 3.4, ["light workshop:", "4 electrons,", "8 + 1 lifts"])
    lines(c, 9.9, 3.4, ["carbon workshop:", "1 C atom", "gets 4 electrons"])
    photon(c, (0.6, 6.3), (2.35, 5.05), SUN)
    words(c, 0.35, 5.3, "9 photons", SUN, "right")
    arrow(c, (0.35, 3.4), (2.1, 3.4), width=1.6)
    words(c, 1.15, 3.75, "2 H₂O")
    arrow(c, (2.1, 2.0), (0.35, 2.0), width=1.6)
    words(c, 1.15, 2.35, "1 O₂")
    arrow(c, (13.2, 3.4), (11.5, 3.4), width=1.6)
    words(c, 12.4, 3.75, "1 CO₂")
    arrow(c, (11.5, 2.0), (13.2, 2.0), width=1.6)
    words(c, 12.4, 2.35, "1 CH₂O")
    bow(c, (5.3, 4.75), (8.3, 4.75), 0.5, ELECTRON, 1.6)
    bow(c, (8.3, 3.95), (5.3, 3.95), 0.2, ELECTRON, 1.0)
    tray(c, 6.15, 5.7, True, r=0.25, words="")
    words(c, 6.5, 5.75, "2 NADPH", ELECTRON, "right")
    bow(c, (5.3, 2.35), (8.3, 2.35), 0.3, PHOSPHATE, 1.6)
    bow(c, (8.3, 1.75), (5.3, 1.75), 0.4, PHOSPHATE, 1.0)
    atp(c, 6.2, 3.0, 0.27, "")
    words(c, 6.6, 3.0, "3 ATP", PHOSPHATE, "right")
    adp(c, 6.2, 0.85, 0.27, "")
    words(c, 6.6, 0.85, "3 ADP", PHOSPHATE, "right")
