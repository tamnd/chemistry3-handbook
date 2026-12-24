"""F6, Chapter 9, fig:crd-islands. Four triads as islands with open questions between them. The weights are those of 1869."""

from _f6_09 import FULL, GREY, W, card, figure, page, say, tint

ISLANDS = ((2.95, 5.3, ("Li", "Na", "K")), (W - 2.95, 5.3, ("Cl", "Br", "I")), (2.95, 1.45, ("Ca", "Sr", "Ba")), (W - 2.95, 1.45, ("S", "Se", "Te")))
SAND = "#C9A227"


@figure("f6-09-triads-alone", size=(FULL, 2.65), aspect="auto", kind="drawing",
        alt="Four islands with three cards each: Li 7, Na 23, K 39; Cl 35.5, Br 80, I 127; Ca 40, Sr 87.6, Ba 137; S 32, Se 79.4, Te 128. Dashed lines with question marks go from each island to the next.")
def islands(c):
    page(c, FULL, 2.65)
    c.polygon([(0, 0), (W, 0), (W, 6.73), (0, 6.73)], color=None, fill="#EEF5FA")
    for a, b in ((0, 1), (0, 2), (1, 3), (2, 3), (0, 3), (1, 2)):
        (x, y, _), (u, v, _) = ISLANDS[a], ISLANDS[b]
        c.segment((x, y), (u, v), color=GREY, width=1.1, dash="dashed")
    for x, y in ((W / 2, 5.3), (W / 2, 1.45), (2.95, 3.375), (W - 2.95, 3.375), (W / 2, 3.375)):
        c.circle((x, y), 0.32, color=GREY, fill="white", width=0.9)
        say(c, x, y, "?", size="normalsize", color=GREY)
    for x, y, three in ISLANDS:
        c.rounded_rect(x - 2.6, y - 0.98, x + 2.6, y + 0.98, 0.9, color=SAND, fill=tint(SAND, 0.75), width=1.0)
        for k, s in enumerate(three):
            card(c, x - 1.5 + 1.5 * k, y, s)
