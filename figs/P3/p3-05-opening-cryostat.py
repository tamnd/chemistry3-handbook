"""P3, Chapter 5, fig:low-opening. The calorimeter that William Giauque drew in his Nobel lecture, simplified: a thimble in three vessels."""

from _p3_05 import COPPER, HEAT, HYDROGEN, WORK, note, page, rect, thimble, tint

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p3-05-opening-cryostat", size=(FULL, 3.5), aspect="auto", kind="apparatus",
        alt="A vessel cut open. In the middle a thimble of copper full of white crystals hangs on two threads inside a hollow block of copper. The block "
            "hangs in a container with a vacuum, and around the container stands liquid hydrogen. Two wires leave the thimble at the top, one for the heat and one "
            "for the temperature.")
def opening(c):
    page(c, FULL, 3.5)
    x = 6.7
    c.path([(x - 2.6, 8.1), (x - 2.6, 0.35), (x + 2.6, 0.35), (x + 2.6, 8.1)], color="ink", width=1.6, fill="white")
    c.path([(x - 2.48, 7.3), (x - 2.48, 0.47), (x + 2.48, 0.47), (x + 2.48, 7.3)], closed=True, fill=HYDROGEN, color=None)
    c.segment((x - 2.48, 7.3), (x + 2.48, 7.3), color="#7DA7CF", width=1.0)
    c.path([(x - 1.7, 1.0), (x + 1.7, 1.0), (x + 1.7, 6.6), (x + 0.45, 6.6), (x + 0.45, 8.5), (x - 0.45, 8.5), (x - 0.45, 6.6), (x - 1.7, 6.6)],
           closed=True, fill="white", color="ink", width=1.4)
    rect(c, x - 1.35, 1.4, x + 1.35, 6.1, COPPER, "ink", 1.0)
    rect(c, x - 1.0, 1.75, x + 1.0, 5.5, "white", "ink", 0.8)
    rect(c, x - 0.35, 5.5, x + 0.35, 6.1, "white", None)
    for d in (-0.5, 0.5):
        c.segment((x + d, 4.55), (x + d, 5.5), color="muted", width=0.8)
        c.segment((x + 2.0 * d, 6.1), (x + 2.0 * d, 6.6), color="muted", width=0.8)
    p = thimble(c, x, 2.4, 1.0)
    for d, col in ((-0.16, HEAT), (0.16, WORK)):
        c.segment((x + d, 4.55), (x + d, 8.75), color=col, width=1.8)
    note(c, (x - 2.1, 5.2), (x - 3.0, 5.6), "liquid hydrogen", pos="left")
    note(c, (x - 1.52, 3.6), (x - 3.0, 3.9), "vacuum", pos="left")
    note(c, (x - 1.18, 2.0), (x - 3.0, 2.2), "block of copper", pos="left")
    note(c, (x - 0.16, 8.3), (x - 3.0, 7.9), "wire for the heat", pos="left", colour=HEAT)
    note(c, (x + 0.16, 8.3), (x + 3.0, 7.9), "wire for the temperature", pos="right", colour=WORK)
    note(c, p["lid"], (x + 3.0, 4.9), "thimble", pos="right")
    note(c, p["powder"], (x + 3.0, 3.0), "white crystals", pos="right")
    assert tint(COPPER, 0.35)
