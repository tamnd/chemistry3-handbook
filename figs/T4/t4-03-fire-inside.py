"""T4, Chapter 3, Section 4. A vessel with a flame at the top and a bed below. It shows an idea, and no size can be read from it."""

from _t4_03 import FULL, GREY, MASS, METAL, NICKEL, REFORM, arrow, figure, flame, page, rect, rings, says, tint, words

H = 2.9


@figure("t4-03-fire-inside", size=(FULL, H), kind="apparatus",
        alt="A tall vessel cut open. Methane, steam and oxygen come in at the top and burn in part in an empty room. Below it lies a bed of rings with nickel, where the rest of the methane reacts with steam. The gas leaves at the bottom. A thick lining keeps the heat inside. No fire is outside.")
def way(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 4.6, 8.2, 1.1, 6.3
    c.rounded_rect(x0, y0, x1, y1, 0.8, width=1.4, fill=tint(METAL, 0.45))
    c.rounded_rect(x0 + 0.18, y0 + 0.18, x1 - 0.18, y1 - 0.18, 0.7, width=0.6, fill=tint(REFORM, 0.6))
    c.rounded_rect(x0 + 0.5, y0 + 0.4, x1 - 0.5, y1 - 0.4, 0.45, width=0.8, fill="#ffffff")
    rings(c, x0 + 0.62, 1.85, x1 - 0.6, 3.75, step=0.42, r=0.17)
    c.segment((x0 + 0.5, 1.8), (x1 - 0.5, 1.8), width=1.2)
    flame(c, 6.4, 4.05, 1.1)
    for x in (5.85, 6.95):
        c.arrow((x, 4.6), (x, 3.95), width=1.0)
    rect(c, 6.2, y1 - 0.42, 6.6, y1 + 0.35, width=1.0, fill="#ffffff")
    arrow(c, [(3.6, 6.9), (6.4, 6.9), (6.4, 5.75)], "mass")
    words(c, 3.5, 6.9, "methane and steam", pos="left", colour=MASS)
    arrow(c, [(9.2, 6.4), (6.65, 6.4)], "mass", colour=REFORM)
    words(c, 9.3, 6.4, "oxygen or air{}", pos="right", colour=REFORM)
    arrow(c, [(6.4, 1.5), (6.4, 0.4), (9.2, 0.4)], "mass")
    words(c, 9.3, 0.4, "CO, H₂, CO₂, steam", pos="right", colour=MASS)
    for y, lines in ((4.8, ["a part of the methane burns"]), (2.8, ["the rest reacts with steam:", "the bed gets cooler"])):
        c.segment((x1 - 0.7, y), (9.2, y), color=GREY, width=0.6)
        words(c, 9.3, y, lines, pos="right")
    c.segment((x0 + 0.33, 3.4), (3.6, 3.4), color=GREY, width=0.6)
    words(c, 3.5, 3.4, ["the lining keeps", "the heat inside"], pos="left")
    words(c, 3.5, 2.2, "nickel on rings", pos="left", colour=NICKEL)
    c.segment((3.6, 2.2), (x0 + 0.75, 2.2), color=GREY, width=0.6)
    says(c, 4.2, 0.4, "drawn without a scale")
