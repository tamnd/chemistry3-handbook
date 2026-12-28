"""T4, Chapter 13: an invented town, and the ammonia plant rests"""

from _t4_13 import arrow, cross, ENERGY, figure, firm, FULL, GREY, MASS, page, tint, WATER, words, works, WRONG

H = 3.05


@figure("t4-13-break-one-link", size=(FULL, H), kind="drawing",
        alt="An invented town of eight firms. The ammonia plant rests. The urea works and the drinks works are crossed out, because they get ammonia and carbon dioxide from nobody else. The steam net is fed by the acid plant and the power station, so the paper mill goes on. The greenhouses get warm water from the acid plant, and the board works gets gypsum from the power station.")
def f(c):
    page(c, FULL, H)
    stop, lose = ("urea works", "drinks works"), ("ammonia plant",)
    at = {"ammonia plant": (2.0, 6.6), "acid plant": (2.0, 4.65), "greenhouses": (2.0, 2.75), "power station": (2.0, 0.95),
          "drinks works": (11.5, 7.0), "urea works": (11.5, 5.35), "paper mill": (11.5, 3.3), "board works": (11.5, 0.95)}
    for name, (x, y) in at.items():
        firm(c, x, y, name, WRONG if name in stop else GREY if name == "ammonia plant" else MASS, 2.9, 0.85, 0.94 if name == "ammonia plant" else 0.86)
    words(c, 2.0, 7.35, "rests for a month", colour=GREY)
    for name in stop:
        cross(c, at[name][0] + 1.2, at[name][1] + 0.42)

    def link(points, text, x, y, on=True, ink=MASS):
        c.path(points, color=ink if on else GREY, width=1.8 if on else 1.1, arrow="->", dash="solid" if on else "dashed")
        words(c, x, y, text, colour=ink if on else GREY)

    c.segment((6.6, 1.2), (6.6, 5.5), color=tint(ENERGY, 0.45), width=9)
    words(c, 6.85, 2.3, ["steam", "net"], pos="right", colour=ENERGY)
    link([(3.45, 6.85), (10.05, 6.85)], "carbon dioxide", 6.7, 7.15, False)
    link([(3.45, 6.35), (8.3, 6.35), (8.3, 5.6), (10.05, 5.6)], "ammonia, carbon dioxide", 5.9, 6.05, False)
    link([(3.45, 4.65), (6.45, 4.65)], "steam", 4.9, 4.95, ink=ENERGY)
    link([(3.45, 1.25), (6.45, 1.25)], "steam", 4.9, 1.55, ink=ENERGY)
    link([(6.75, 5.1), (10.05, 5.1)], "steam", 8.4, 4.8, False)
    link([(6.75, 3.3), (10.05, 3.3)], "steam", 8.4, 3.6, ink=ENERGY)
    link([(2.0, 4.22), (2.0, 3.18)], "warm water", 3.1, 3.7, ink=WATER)
    link([(3.45, 0.7), (10.05, 0.7)], "gypsum", 6.7, 0.35)
