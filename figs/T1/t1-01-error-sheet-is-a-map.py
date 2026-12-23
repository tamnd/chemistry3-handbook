"""T1, Chapter 1, a wrong idea. One flow sheet and two plants that belong to it, seen from above."""

from _t1 import BACK, GREY, MASS, SUGAR, WATER, arrow, page, tint, words
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 3.55
STEPS = ("press", "clean", "boil", "store")


@figure("t1-01-error-sheet-is-a-map", size=(FULL, H), kind="drawing",
        alt="At the top a flow sheet with four boxes in a row: press, clean, boil, store. Under it two plants, seen from above. In the first the four houses stand in one long row along a road, and the store is at the left end. In the second they stand round a yard, and the store is beside the press. In both plants a pipe joins press to clean, clean to boil and boil to store.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    y = 7.75
    words(c, 0.1, 8.7, "the flow sheet", pos="right", colour="mutedtext")
    for k, t in enumerate(STEPS):
        s.unit(t, 2.6 + 2.75 * k, y, t, w=1.5, h=0.75)
    s.go(None, (0.6, y), "press")
    for a, b in zip(STEPS, STEPS[1:]):
        s.go(None, a, b)
    s.go(None, "store", (12.9, y))
    plans = (("plant 1", 0.1, {"store": (0.95, 3.9, 1.5, 2.2), "press": (5.6, 3.9, 1.3, 1.5), "clean": (4.0, 3.9, 1.3, 1.0), "boil": (2.55, 3.9, 1.0, 1.9)},
              [[(5.6, 3.15), (5.6, 2.6), (4.0, 2.6), (4.0, 3.4)], [(3.35, 3.9), (3.05, 3.9)], [(2.55, 2.95), (2.55, 2.4), (0.95, 2.4), (0.95, 2.8)]]),
             ("plant 2", 7.0, {"press": (1.0, 5.1, 1.6, 1.1), "store": (1.1, 2.0, 1.8, 1.5), "clean": (5.1, 5.1, 1.7, 1.2), "boil": (5.2, 2.0, 1.4, 1.7)},
              [[(1.8, 5.1), (4.25, 5.1)], [(5.1, 4.5), (5.1, 2.85)], [(4.5, 2.0), (2.0, 2.0)]]))
    for name, x0, houses, pipes in plans:
        c.path([(x0, 0.75), (x0 + 6.35, 0.75), (x0 + 6.35, 6.05), (x0, 6.05)], closed=True, color=GREY, width=0.8, fill="#F1F5EC", layer=BACK)
        words(c, x0 + 3.2, 0.4, f"{name}, seen from above", colour="mutedtext")
        for key, (x, yy, w, h) in houses.items():
            x += x0
            colour = {"store": SUGAR, "boil": MASS, "clean": WATER, "press": GREY}[key]
            c.path([(x - w / 2, yy - h / 2), (x + w / 2, yy - h / 2), (x + w / 2, yy + h / 2), (x - w / 2, yy + h / 2)], closed=True,
                   color="ink", width=1.0, fill=tint(colour, 0.7))
            c.segment((x - w / 2, yy), (x - 0.42, yy), color=GREY, width=0.5)
            c.segment((x + 0.42, yy), (x + w / 2, yy), color=GREY, width=0.5)
            words(c, x, yy, key)
        for pts in pipes:
            arrow(c, [(x0 + a, b) for a, b in pts], width=1.4)
        if name == "plant 1":
            c.path([(x0, 1.2), (x0 + 6.35, 1.2), (x0 + 6.35, 1.75), (x0, 1.75)], closed=True, color=None, fill=tint(GREY, 0.7), layer=BACK)
            words(c, x0 + 3.2, 1.475, "road")
        else:
            words(c, x0 + 3.1, 3.5, "yard", colour="mutedtext")
