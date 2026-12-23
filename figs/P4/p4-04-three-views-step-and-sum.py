"""P4, Chapter 4, fig:ste-three-views. One gas: the bulb, one step among the particles, and the sum on the page."""

from _p4_04 import FORWARD, FULL, GREY, ce, mol, page, pt, tint, to

from chb.figlib import figure

COLOURS = "real"
BROWN = "#A0522D"


@figure("p4-04-three-views-step-and-sum", size=(FULL, 2.3), kind="three-views",
        alt="Three panels. In the first a round bulb stands twice, nearly colourless and then brown. In the second, in a frame with the "
            "number 1, a molecule of N2O5 breaks into NO2 and NO3. In the third stands the equation 2 N2O5 gives 4 NO2 and O2, without "
            "a frame.")
def views(c):
    page(c, FULL, 2.3)
    pt.conserved({"N2O5": 1}, {"NO2": 1, "NO3": 1})
    for x, words in ((2.0, "What you see"), (6.75, "What one step does"), (11.45, "What is written")):
        c.text((x, 5.5), words, pos="center")
    for x, k, words in ((1.0, 0.93, "early"), (3.05, 0.55, "later")):
        c.circle((x, 2.75), 0.82, width=1.0, color=GREY, fill=tint(BROWN, k))
        c.path([(x - 0.15, 3.55), (x - 0.15, 4.35), (x + 0.15, 4.35), (x + 0.15, 3.55)], width=1.0, color=GREY, fill="white")
        c.text((x, 1.45), words, pos="center", color="muted")
    c.rounded_rect(4.4, 1.0, 9.1, 4.9, 0.15, color=FORWARD, width=1.0, fill=tint(FORWARD, 0.96))
    c.circle((4.85, 4.45), 0.24, n=36, color=FORWARD, width=0.8, fill="white")
    c.text((4.85, 4.45), "1", pos="center", color=FORWARD, tick=True)
    mol(c, 5.45, 3.15, "N2O5", 0.26)
    to(c, 6.35, 7.0, 3.15)
    mol(c, 7.95, 3.85, "NO2", 0.26, 20)
    mol(c, 7.95, 2.45, "NO3", 0.26, 15)
    c.label((6.75, 1.4), ce("N2O5 -> NO2 + NO3"), pos="center")
    c.label((11.45, 3.0), ce("2N2O5 -> 4NO2 + O2"), pos="center")
    c.text((11.45, 2.3), "the sum of all steps", pos="center", color="muted")
    c.text((6.75, 0.35), "Colours of the bulb as you see them. Particles not to scale.", pos="center", color="muted")
