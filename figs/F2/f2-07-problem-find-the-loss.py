"""F2, Chapter 7, fig:cry-problem-loss. The way of 2.00 g of benzoic acid, with a question mark at each loss."""

from _f2_07 import PUSH, STEEL, tint
from _f2_07_curves import BENZOIC, at

from chb.figlib import FULL, figure

LIQUOR, WASH, PAPER_LEFT = at(BENZOIC, 20), 10 * at(BENZOIC, 20) / 100, 0.03
assert abs(2.00 - LIQUOR - 2 * WASH - PAPER_LEFT - 1.62) < 0.005 and at(BENZOIC, 100) > 2


@figure("f2-07-problem-find-the-loss", size=(FULL, 2.4), kind="map",
        alt="A chain of five boxes from left to right. Raw solid, 2.00 grams. Dissolved in 100 grams of boiling water. Cooled to 20 degrees and filtered: an arrow down, mother liquor, question mark. "
            "Washed twice with 10 grams of water of 20 degrees: two arrows down, a question mark at each. Dry on the paper: an arrow down, 0.03 grams stay on the paper. At the end: yield, question mark.")
def loss(c):
    c.view(0, 26.4, -0.3, 9.2)
    boxes = [("raw", ("2.00 g",)), ("dissolve", ("100 g of", "boiling water")), ("filter", ("cooled to", "20 °C")), ("wash twice", ("each time 10 g", "of water, 20 °C")), ("dry", ("scraped off", "the paper"))]
    w, step = 4.5, 5.35
    for i, (name, words) in enumerate(boxes):
        x = 0.1 + step * i
        c.rounded_rect(x, 4.6, x + w, 8.7, 0.25, fill=tint(STEEL, 0.92), width=0.9)
        c.text((x + w / 2, 7.95), name, gap=0)
        for k, line in enumerate(words):
            c.text((x + w / 2, 6.65 - 0.95 * k), line, gap=0, size="small")
        if i < 4:
            c.arrow((x + w + 0.04, 6.65), (x + step - 0.04, 6.65), width=1.2)
    for x, up, down in ((2, 0, ("mother liquor", "?")), (3, -1.15, ("wash 1", "?")), (3, 1.15, ("wash 2", "?")), (4, 0, ("on the paper", "0.03 g"))):
        m = 0.1 + step * x + w / 2 + up
        c.arrow((m, 4.55), (m, 2.75), color=PUSH, width=1.4)
        c.text((m, 2.1), down[0], gap=0, size="small")
        c.text((m, 1.1), down[1], gap=0, color=PUSH)
    c.text((2.35, 1.6), "yield: ?", gap=0, color=PUSH)
