"""T4, Chapter 6, Section 3. From the bed to the place of the reaction."""

from _t4_06 import FULL, GREY, MASS, MELT, METAL, figure, grains, page, pt, rect, says, tint, words

H = 2.45


@figure("t4-06-melt-on-a-grain", size=(FULL, H), kind="particles",
        alt="Three pictures from large to small, joined by lines that open. First a layer of grains. Then one grain, cut open, with crooked pores. Then the wall of a pore with a thin film of melt on it. Sulfur dioxide and oxygen go into the film, where vanadium is drawn as V, and sulfur trioxide leaves.")
def way(c):
    page(c, FULL, H)
    rect(c, 0.4, 2.2, 3.4, 4.6, colour="ink", width=1.2)
    grains(c, 0.45, 2.25, 3.35, 4.55, 0.16)
    words(c, 1.9, 1.3, "a bed of grains")
    c.circle((2.31, 3.35), 0.2, color="ink", width=1.4)
    c.segment((2.35, 3.55), (5.35, 4.85), color=GREY, width=0.8, dash="dashed")
    c.segment((2.35, 3.15), (5.35, 1.95), color=GREY, width=0.8, dash="dashed")
    c.circle((5.95, 3.4), 1.45, color=MELT, width=1.4, fill=tint(MELT, 0.6))
    for pts in (((4.62, 3.9), (5.3, 3.75), (5.6, 4.2), (6.2, 4.0), (6.6, 4.4)), ((4.6, 3.0), (5.2, 3.15), (5.7, 2.7), (6.3, 2.95), (6.7, 2.5)), ((5.6, 4.2), (5.75, 3.5), (6.3, 3.4), (6.9, 3.6), (7.3, 3.4))):
        c.path(pts, color="#ffffff", width=4.5)
    words(c, 5.95, 1.3, "one grain, full of pores")
    c.circle((6.6, 3.5), 0.2, color="ink", width=1.4)
    c.segment((6.65, 3.7), (8.5, 5.55), color=GREY, width=0.8, dash="dashed")
    c.segment((6.65, 3.3), (8.5, 1.85), color=GREY, width=0.8, dash="dashed")
    rect(c, 8.5, 1.85, 13.2, 5.55, colour="ink", width=1.2)
    rect(c, 8.5, 1.85, 13.2, 2.5, colour=None, width=0, fill=tint(GREY, 0.45))
    rect(c, 8.5, 2.5, 13.2, 3.35, colour=MELT, width=1.0, fill=tint(MELT, 0.45))
    words(c, 9.2, 2.92, "melt")
    words(c, 9.2, 2.17, "wall")
    for x in (10.6, 11.7, 12.6):
        c.circle((x, 2.85), 0.19, color="#6D28D9", width=1.0, fill=tint("#6D28D9", 0.6))
        c.text((x, 2.85), "V", pos="center", gap=0)
    pt.molecule(c, (9.2, 4.85), "SO2", r=0.22, turn=10)
    pt.molecule(c, (10.2, 5.0), "O2", r=0.22, turn=40)
    c.arrow((9.8, 4.45), (10.25, 3.45), width=1.2)
    c.arrow((11.75, 3.45), (12.1, 4.3), width=1.2)
    pt.molecule(c, (12.35, 4.9), "SO3", r=0.22, turn=20)
    words(c, 10.85, 1.3, "the wall of one pore")
    says(c, 13.3, 5.9, "drawn as an idea, not to scale")
