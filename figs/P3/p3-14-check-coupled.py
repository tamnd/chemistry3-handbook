"""P3, Chapter 14, fig:cou-check-coupled. Four pairs of reactions in their vessels, for a question."""

from _p3_14 import CARBON, FULL, METAL, OXYGEN, figure, o2, page, solid, tint, words

H = 3.3
WATER = "#2F6690"


def vessel(c, x, y, w, h, open_=False):
    if open_:
        c.path([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], width=1.2)
    else:
        c.rounded_rect(x, y, x + w, y + h, 0.2, width=1.2)


def liquid(c, x, y, w, h):
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color=None, fill=tint(WATER, 0.85))


@figure("p3-14-check-coupled", size=(FULL, H), kind="drawing",
        alt="Four numbered drawings. 1: lead oxide and carbon together in one hot vessel. 2: lead oxide in one closed vessel and carbon with oxygen in another closed vessel. 3: two beakers with metal "
            "strips, joined by a wire and by a paper. 4: one beaker of water in which an acid meets a base, and beside them sugar changes its shape.")
def pairs(c):
    page(c, FULL, H)
    c.segment((6.73, 0.2), (6.73, 8.2), color="light", width=0.8)
    c.segment((0.2, 4.2), (13.2, 4.2), color="light", width=0.8)
    for n, (x, y) in enumerate(((0.2, 8.0), (6.95, 8.0), (0.2, 3.85), (6.95, 3.85)), 1):
        c.text((x, y), f"{n}", pos="right")
    # 1
    vessel(c, 1.6, 5.3, 3.9, 2.5)
    solid(c, (2.0, 5.55), ["momom", "omomo"], {"m": METAL, "o": OXYGEN}, 0.16)
    solid(c, (3.85, 5.55), ["cccc", "ccc"], {"c": CARBON}, 0.16)
    words(c, (3.55, 4.75), "lead oxide and carbon, hot", size="footnotesize")
    # 2
    vessel(c, 7.5, 5.3, 2.4, 2.5)
    vessel(c, 10.5, 5.3, 2.4, 2.5)
    solid(c, (7.95, 5.55), ["momom", "omomo"], {"m": METAL, "o": OXYGEN}, 0.16)
    solid(c, (11.05, 5.55), ["ccccc", "cccc"], {"c": CARBON}, 0.16)
    o2(c, (11.2, 7.0), turn=0.4)
    o2(c, (12.2, 7.3), turn=-0.6)
    words(c, (8.7, 4.75), "lead oxide, hot", size="footnotesize")
    words(c, (11.7, 4.75), "carbon and oxygen, hot", size="footnotesize")
    # 3
    for x, metal, word in ((1.0, "#6B7280", "zinc dissolves"), (4.2, "#B45309", "copper settles")):
        liquid(c, x, 1.0, 1.9, 1.3)
        vessel(c, x, 1.0, 1.9, 1.7, True)
        c.rounded_rect(x + 0.75, 1.25, x + 1.1, 3.2, 0.05, color=metal, fill=tint(metal, 0.5), width=0.9)
        words(c, (x + 0.95, 0.55), word, size="footnotesize")
    c.path([(1.92, 3.2), (1.92, 3.66), (5.12, 3.66), (5.12, 3.2)], width=1.2)
    words(c, (3.5, 3.93), "wire", size="footnotesize")
    c.path([(2.55, 1.7), (2.55, 2.95), (4.55, 2.95), (4.55, 1.7)], color="#A8A29E", width=3.5)
    words(c, (3.55, 3.22), "wet paper", size="footnotesize")
    # 4
    liquid(c, 7.5, 1.0, 5.4, 1.9)
    vessel(c, 7.5, 1.0, 5.4, 2.4, True)
    words(c, (8.8, 1.95), [r"$\ce{H+ + OH-}$", r"$\ce{-> H2O}$"], size="footnotesize")
    words(c, (11.3, 1.95), ["sugar, form A", r"$\to$ sugar, form B"], size="footnotesize")
    words(c, (10.2, 0.55), "both in the same water", size="footnotesize")
