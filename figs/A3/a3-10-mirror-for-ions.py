"""A3, Chapter 10: mirror for ions."""

from _a3_10 import ANALYTE, INK, LIGHT, METAL, PART, page, tint, words
from chb.figlib import FULL, figure


@figure("a3-10-mirror-for-ions", size=(FULL, 2.4), aspect="auto", kind="apparatus",
        alt="A tube with a source and a detector at the left and a mirror of seven plates at the right. Two ions fly to the right, "
            "turn round between the plates and come back. The faster one turns deeper in the mirror. Both reach the detector "
            "together.")
def mirror_for_ions(c):
    page(c, FULL, 2.4)
    c.rounded_rect(0.2, 0.75, 13.25, 5.75, 0.2, color=METAL, width=1.0)
    for k in range(7):
        x = 9.4 + 0.55 * k
        for a, b in ((1.05, 1.75), (4.75, 5.45)):
            c.segment((x, a), (x, b), color=INK, width=2.0)
    words(c, 11.05, 0.35, "mirror: a field that pushes back")
    for deep, ink, dash in ((10.7, ANALYTE, "solid"), (12.1, LIGHT, "dashed")):
        a, b = (1.6, 4.55), (1.6, 1.95)
        y = [4.0, 2.5]
        turn = [(9.4 + (deep - 9.4) * (1 - (2 * j / 24 - 1) ** 2), y[0] + (y[1] - y[0]) * j / 24) for j in range(25)]
        c.path([a, *turn, b], color=ink, width=1.6, dash=dash)
        c.arrow((4.2 if dash == "solid" else 5.2, 4.55 - 0.55 * ((4.2 if dash == "solid" else 5.2) - 1.6) / 7.8), (4.9 if dash == "solid" else 5.9, 4.55 - 0.55 * ((4.9 if dash == "solid" else 5.9) - 1.6) / 7.8), color=ink, width=1.6)
    c.arrow((3.0, 2.05), (2.0, 1.97), color=INK, width=1.4)
    c.polygon([(0.9, 4.1), (1.5, 4.1), (1.5, 5.0), (0.9, 5.0)], fill=tint(PART["source"], 0.7), color=PART["source"], width=1.0)
    c.polygon([(1.2, 1.4), (1.5, 1.4), (1.5, 2.5), (1.2, 2.5)], fill=tint(PART["detector"], 0.4), color=PART["detector"], width=1.0)
    words(c, 1.2, 5.35, "source", PART["source"])
    words(c, 1.4, 1.08, "detector", PART["detector"])
    words(c, 5.6, 5.0, "a little more energy: deeper, and a longer way", LIGHT)
    words(c, 5.4, 3.2, "a little less energy: a shorter way", ANALYTE)
