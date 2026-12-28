"""T4, Chapter 12, opening. The same molecule in a jar of vinegar and in a plant at a harbour."""

from _t4_12 import FULL, GREY, MARK, METAL, WATER, figure, mol, page, panel, rect, tint, words

H = 2.5


@figure("t4-12-opening-two-vinegars", size=(FULL, H), kind="drawing",
        alt="Left a jar of vinegar on a kitchen table beside a bunch of grapes. Right a plant with towers and round tanks at a harbour with a ship. Between them one molecule of acetic acid, with a line to each side.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.5, 6.2, "from wine", "#8E3B6B", 0.93)                                # the jar
    c.segment((0.4, 1.35), (4.2, 1.35), color="#8A5A2B", width=2.4)
    c.path([(1.25, 1.4), (2.75, 1.4), (2.75, 3.5), (2.3, 4.0), (2.3, 4.6), (1.7, 4.6), (1.7, 4.0), (1.25, 3.5)], closed=True, color="ink", width=1.4, fill="#ffffff")
    c.path([(1.3, 1.45), (2.7, 1.45), (2.7, 3.2), (1.3, 3.2)], closed=True, color=None, width=0, fill=tint("#B7791F", 0.45))
    rect(c, 1.62, 4.6, 2.38, 4.85, colour="#8A5A2B", fill=tint("#8A5A2B", 0.3))
    for x, y in ((3.35, 1.65), (3.7, 1.65), (3.52, 1.95), (3.2, 1.95), (3.86, 1.95), (3.36, 2.25), (3.7, 2.25), (3.53, 2.55)):
        c.circle((x, y), 0.17, color="#6D1F4F", width=0.8, fill=tint("#8E3B6B", 0.25))
    c.segment((3.53, 2.7), (3.6, 3.1), color="#4D7C0F", width=1.6)
    words(c, 2.3, 0.7, "a jar in a kitchen")

    panel(c, 8.95, 0.1, 13.35, 6.2, "from gas", GREY, 0.93)                                  # the plant
    c.path([(9.1, 1.0), (13.2, 1.0), (13.2, 1.4), (9.1, 1.4)], closed=True, color=None, width=0, fill=tint(WATER, 0.6))
    c.segment((9.1, 1.4), (11.7, 1.4), color="ink", width=1.6)
    for x, y in ((9.45, 4.6), (9.95, 3.9)):
        rect(c, x - 0.17, 1.4, x + 0.17, y, width=1.1, fill=tint(METAL, 0.45))
    for x in (10.6, 11.3):
        c.path([(x - 0.3, 1.4), (x - 0.3, 2.2), (x - 0.15, 2.4), (x + 0.15, 2.4), (x + 0.3, 2.2), (x + 0.3, 1.4)], closed=True, color="ink", width=1.1, fill=tint(METAL, 0.65))
    c.path([(9.62, 3.2), (9.78, 3.2)], width=1.2)
    c.path([(10.12, 2.9), (10.6, 2.9), (10.6, 2.4)], width=1.2)
    c.path([(11.9, 1.6), (13.1, 1.6), (12.95, 1.15), (12.05, 1.15)], closed=True, color="ink", width=1.2, fill=tint("#B91C1C", 0.45))
    rect(c, 12.7, 1.6, 12.95, 2.15, width=1.0, fill="#ffffff")
    words(c, 11.15, 0.55, "a plant at a harbour")

    mol(c, 6.72, 3.5, "CH3COOH", 0.42)
    words(c, 6.72, 2.1, ["acetic acid,", "the same molecule"])
    c.segment((4.6, 3.5), (5.1, 3.5), color=GREY, width=1.2, dash="dashed", layer=MARK)
    c.segment((8.1, 3.5), (8.85, 3.5), color=GREY, width=1.2, dash="dashed", layer=MARK)
