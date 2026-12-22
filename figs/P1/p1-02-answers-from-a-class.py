"""P1, Chapter 2, fig:mol-answers-from-a-class. Three answers from a class, copied from Larson (1997, page 6)."""

from _p1_02 import MARK, tint

from chb.figlib import FULL, figure

CARDS = (
    ("A", ("Add the mass of sodium", "to the mass of chloride.", "Then measure out sodium", "chloride till you get",
           "that weight."), ("Two because you have", "two molecules.")),
    ("B", ("I would get enough", "sodium chloride to get", "6.02 × 10²³ grams."), ()),
    ("C", (), ("Take the gram atomic", "mass and multiply by", "6.02 × 10²³.")),
)
STEP = 0.52


@figure("p1-02-answers-from-a-class", size=(FULL, 2.75), kind="drawing",
        alt="Three slips of paper, each with the two questions. A: to measure a mole out, add the mass of sodium to the "
            "mass of chloride and weigh that; the number of units is two. B: get enough sodium chloride to get 6.02 "
            "times ten to the 23 grams. C: for the number, multiply the gram atomic mass by 6.02 times ten to the 23.")
def answers(c):
    w, h = 6.0, 6.9
    for k, (name, how, many) in enumerate(CARDS):
        x = 6.5 * k
        c.polygon([(x, 0), (x + w, 0), (x + w, h), (x, h)], fill=tint("ink", 0.96), color="muted", width=0.7)
        c.text((x + 0.3, h - 0.5), name, pos="right", gap=0, color=MARK)
        for y, head, lines in ((h - 1.25, "How do you measure it?", how), (h - 4.75, "How many units?", many)):
            c.text((x + 0.3, y), head, pos="right", gap=0, color="mutedtext")
            for i, words in enumerate(lines):
                c.text((x + 0.3, y - STEP * (i + 1)), words, pos="right", gap=0)
            if not lines:
                c.segment((x + 0.35, y - STEP - 0.15), (x + w - 0.5, y - STEP - 0.15), color="light", width=0.8)
