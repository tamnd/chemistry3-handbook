"""Two ways down from the layered solid: a gentle one that stops in a high valley, and a hot one over the next hill."""

from _m2_making import *


@figure("m2-12-a-solid-that-heat-destroys", size=(FULL, 2.6), aspect="auto", kind="energy-profile",
        alt="A line of the Gibbs energy with three valleys, each lower than the one before. On the left the layers with their guests. Over a small hill there is a high valley, TiO2 (B). Over a larger hill there is a low valley, anatase. The gentle way ends in the high valley. The hot way goes on to the low one.")
def heat(c):
    page(c, FULL, 2.6)
    pts = smooth([(0.6, 4.1), (2.9, 4.75), (5.6, 2.75), (8.4, 4.5), (11.8, 1.3), (12.9, 1.55)])
    c.path(pts, color=EDGE, width=2.0)
    c.circle((0.75, 4.35), 0.18, fill=TEAL, color=TEAL)
    c.circle((5.6, 2.97), 0.18, fill=TEAL, color=TEAL)
    c.circle((11.8, 1.52), 0.18, fill=ROSE, color=ROSE)
    arrow(c, (1.1, 4.75), (5.35, 3.45), TEAL, bend=0.22, width=1.7)
    arrow(c, (5.95, 3.4), (11.5, 2.05), ROSE, bend=0.42, width=1.7)
    words(c, 0.4, 3.55, "the layers", "right")
    c.text((5.6, 2.3), r"$\mathrm{TiO_2(B)}$, the wanted one", color=TEAL)
    words(c, 11.7, 0.85, "anatase", colour=ROSE)
    words(c, 3.4, 5.85, "gentle", colour=TEAL)
    words(c, 9.9, 5.35, "hot", colour=ROSE)
    words(c, 0.4, 6.3, "Gibbs energy", "right", "mutedtext")
    note(c, 0.4, 0.4, "no scale", "right")
