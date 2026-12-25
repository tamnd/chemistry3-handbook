"""B2, Chapter 6: lactate on its way through a body, the 24 electrons at four stations, four cells for a check, the map, and the summary."""

from _b2_06 import (
    ALCOHOL,
    ELECTRON,
    FULL,
    GREY,
    HEAT,
    INK,
    LACTATE,
    OXYGEN,
    PHOSPHATE,
    RIGHT,
    SUGAR,
    YEAST,
    card,
    figure,
    page,
    rect,
    sugar,
    tint,
    words,
)
from _b2_ideas import box, link
from _b2_map import HEIGHT, WIDTH, Map

BLOOD = "#DC2626"


def lactate(c, x, y, r=0.13):
    """A lactate: three carbon atoms and a minus sign."""
    for k in range(3):
        c.circle((x + (k - 1) * 1.7 * r, y + (0.5 * r if k == 1 else 0)), r, fill=LACTATE, color="white", width=0.4)


@figure("b2-06-lactate-travels", size=(FULL, 3.0), kind="drawing",
        alt="A band of blood in the middle. Above it on the left a muscle in a sprint gives lactate to the blood. Above on the right the heart takes lactate and oxygen and gives off carbon dioxide and water. "
            "Below, the liver takes lactate from the blood, and glucose goes back through the blood to the muscle.")
def travels(c):
    page(c, FULL, 3.0)
    rect(c, 0.2, 3.3, 13.2, 4.3, tint(BLOOD, 0.86), tint(BLOOD, 0.4), 1.0)
    words(c, 0.45, 3.8, "blood", BLOOD, "right")
    for x, y, w, said, ink in ((3.0, 6.3, 4.3, "a muscle in a sprint", YEAST), (10.3, 6.3, 4.3, "the heart, with oxygen", RIGHT), (6.6, 1.15, 4.2, "the liver", ALCOHOL)):
        c.rounded_rect(x - w / 2, y - 0.75, x + w / 2, y + 0.75, 0.4, fill=tint(ink, 0.88), color=ink, width=1.5)
        words(c, x, y + 0.35, said, ink)
    words(c, 3.0, 5.9, "glucose to lactate, 2 ATP", size="footnotesize")
    words(c, 10.3, 5.9, r"lactate to $\mathrm{CO_2}$ and water", size="footnotesize")
    words(c, 6.6, 1.1, "2 lactate to glucose,", size="footnotesize")
    words(c, 6.6, 0.7, "for 6 ATP", size="footnotesize")
    c.arrow((3.9, 5.5), (3.9, 4.05), color=LACTATE, width=1.8)
    c.arrow((4.5, 3.8), (9.0, 3.8), color=LACTATE, width=1.4)
    for x in (5.4, 6.6, 7.8):
        lactate(c, x, 4.05)
    c.arrow((9.6, 4.05), (9.6, 5.5), color=LACTATE, width=1.8)
    c.arrow((7.6, 3.65), (7.6, 1.95), color=LACTATE, width=1.8)
    words(c, 4.1, 4.75, "lactate", LACTATE, "right")
    c.path([(5.4, 1.95), (5.0, 3.0), (3.6, 3.55), (2.3, 3.95), (2.0, 5.5)], color=SUGAR, width=1.8, smooth=True, arrow="->")
    sugar(c, 3.0, 3.0, 0.22)
    words(c, 2.65, 2.7, "glucose", SUGAR, "left")
    words(c, 9.0, 1.2, "Cori cycle: muscle, liver, muscle", GREY, "right", size="footnotesize")


STATIONS = (("glucose", ((SUGAR, 24),), "one glucose"), ("after glycolysis", ((ELECTRON, 4), (INK, 20)), "4 on trays, 20 in pyruvate"),
            ("in the blood", ((LACTATE, 12), (LACTATE, 12)), "2 lactate"), ("in the heart", ((OXYGEN, 24),), "on oxygen, as water"))


@figure("b2-06-follow-the-electrons", size=(FULL, 2.5), kind="drawing",
        alt="Four cards with 24 dots each. In the first all are in a glucose. In the second four are on two trays and twenty in two pyruvate. In the third there are two groups of twelve in two lactate. In the last all 24 are on oxygen.")
def follow(c):
    page(c, FULL, 2.5)
    for k, (head, groups, said) in enumerate(STATIONS):
        x0 = 0.1 + 3.4 * k
        card(c, x0, 0.2, x0 + 2.95, 5.6)
        words(c, x0 + 1.47, 6.0, head, GREY)
        assert sum(n for _, n in groups) == 24
        y = 5.2
        for ink, n in groups:
            rows = -(-n // 6) if n != 4 else 1
            wide = 4 if n == 4 else 6
            c.rounded_rect(x0 + 0.17, y - 0.5 * rows - 0.12, x0 + 2.78, y, 0.12, fill=tint(ink, 0.9), color=ink, width=0.9)
            for i in range(n):
                c.circle((x0 + 1.47 + (i % wide - (wide - 1) / 2) * 0.4, y - 0.31 - 0.5 * (i // wide)), 0.11, fill=ELECTRON, color=None)
            y -= 0.5 * rows + 0.4
        parts = said.split(", ")
        for i, part in enumerate(parts):
            words(c, x0 + 1.47, 0.95 + 0.42 * (len(parts) - 1) / 2 - 0.42 * i, part, size="footnotesize")
        if k < 3:
            c.arrow((x0 + 2.98, 3.3), (x0 + 3.37, 3.3), color=INK, width=1.4)


@figure("b2-06-check-lactate", size=(FULL, 2.6), kind="drawing",
        alt="Four cells around a band of blood: a muscle in a sprint, a red blood cell without mitochondria, a heart cell with mitochondria, and a liver cell. No arrows are drawn between the cells and the blood.")
def without_arrows(c):
    page(c, FULL, 2.6)
    rect(c, 0.2, 2.8, 13.2, 3.8, tint(BLOOD, 0.86), tint(BLOOD, 0.4), 1.0)
    words(c, 6.7, 3.3, "blood, with lactate and glucose", BLOOD)
    for x, y, said, more, ink in ((3.2, 5.55, "a muscle in a sprint", "makes NADH very fast", YEAST), (10.2, 5.55, "a red blood cell", "no mitochondria", BLOOD),
                                  (3.2, 1.05, "a heart cell", "many mitochondria, much oxygen", RIGHT), (10.2, 1.05, "a liver cell", "builds glucose", ALCOHOL)):
        c.rounded_rect(x - 2.6, y - 0.75, x + 2.6, y + 0.75, 0.4, fill=tint(ink, 0.9), color=ink, width=1.4)
        words(c, x, y + 0.28, said, ink)
        words(c, x, y - 0.28, more, size="footnotesize")


@figure("b2-06-map-fermentation", size=(WIDTH, HEIGHT), kind="drawing",
        alt="The map of metabolism. The street from pyruvate to lactate and alcohol is strong, the two streets of glycolysis are dark, and all others are pale. The mark of the reader is at pyruvate.")
def where(c):
    page(c, WIDTH, HEIGHT)
    Map(c, lit=("fermentation",), seen=("food", "glycolysis"), here="pyruvate")


@figure("b2-06-summary-empty-trays", size=(FULL, 3.3), kind="drawing",
        alt="A map of ideas. In the middle: the trays must come round. It leads to few trays, glycolysis stops without them; to alcohol, carbon dioxide leaves first; to lactate, one step. "
            "Both lead to: 24 electrons are still in the products. From there: 2 ATP and not 30, and lactate is a fuel for the heart.")
def ideas(c):
    page(c, FULL, 3.3)
    a = box(c, 2.4, 7.4, 4.3, 1.1, ["a small stock of trays:", "it must come round"], ELECTRON, True)
    b = box(c, 10.6, 7.4, 5.0, 1.1, ["with oxygen elsewhere:", "the next chapters"], GREY)
    d = box(c, 2.4, 5.0, 4.3, 1.1, ["yeast: the gas leaves,", "then ethanal takes them"], ALCOHOL)
    e = box(c, 9.0, 5.0, 4.6, 1.1, ["muscle, red blood cell:", "one step to lactate"], LACTATE)
    f = box(c, 5.6, 2.8, 6.2, 0.75, "all 24 electrons are still in the products", INK, True)
    g = box(c, 2.4, 0.8, 4.4, 1.1, ["2 ATP and not 30:", "15 times as much sugar"], PHOSPHATE)
    h = box(c, 9.6, 0.8, 5.6, 1.1, ["94 percent is left in lactate:", "a fuel for the heart"], HEAT)
    for p, q in ((a, b), (a, d), (a, e), (d, f), (e, f), (f, g), (f, h)):
        link(c, p, q)
