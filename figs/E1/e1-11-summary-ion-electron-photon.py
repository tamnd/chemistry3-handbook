"""E1, Chapter 11, fig:led-summary. Three travellers: the ion to and fro, the electron round, the photon out."""

from _e1 import page
from _e1_11 import LIGHT, LIQUID, WIRE, box, carbon, electron, lithium, oxide, photon, words

from chb.figlib import FULL, figure, tint


@figure("e1-11-summary-ion-electron-photon", size=(FULL, 2.6), kind="drawing",
        alt="A battery at the left with a wire that goes to a small crystal at the right and back. Inside the battery ions with a plus go to and fro through the liquid. In the "
            "wire electrons go round in one direction. From the crystal a wave of light goes out to the right and does not come back.")
def summary(c):
    page(c, FULL, 2.6)
    y0, y1 = 1.3, 4.1
    box(c, 2.0, y0, 4.0, y1, fill=LIQUID, color=None)
    carbon(c, 0.6, y0, 2.0, y1, 4)
    oxide(c, 4.0, y0, 5.4, y1, 4)
    c.arrow((2.2, 3.05), (3.8, 3.05), color="#7E22CE", width=1.3)
    c.arrow((3.8, 2.35), (2.2, 2.35), color="#7E22CE", width=1.3)
    lithium(c, (3.0, 3.05), 0.2)
    lithium(c, (3.0, 2.35), 0.2)
    words(c, 3.0, 0.75, "ion: to and fro")
    top, right = 5.35, 9.6
    c.path([(1.3, y1), (1.3, top), (right, top), (right, 3.35)], color=WIRE, width=2.0)
    c.path([(right, 2.35), (right, 0.9), (6.1, 0.9), (6.1, 4.7), (4.7, 4.7), (4.7, y1)], color=WIRE, width=2.0)
    for x in (2.6, 4.7, 6.8, 8.7):
        electron(c, (x, top), 0.16)
    for x in (8.6, 7.2):
        electron(c, (x, 0.9), 0.16)
    c.arrow((5.4, top + 0.35), (6.5, top + 0.35), color=LIGHT["blue"], width=1.3)
    c.arrow((8.3, 1.25), (7.5, 1.25), color=LIGHT["blue"], width=1.3)
    words(c, 4.4, top + 0.72, "electron: round, through the wire", pos="right")
    box(c, right - 0.6, 2.35, right + 0.6, 3.35, fill=tint(LIGHT["blue"], 0.55), color=LIGHT["blue"], width=1.0)
    words(c, right, 2.85, "crystal", size="footnotesize")
    photon(c, (right + 0.8, 2.85), (13.1, 2.85), LIGHT["blue"], waves=5)
    words(c, 11.85, 3.5, "photon: out")
