"""I2, Chapter 9, fig:hsb-summary. Hard and soft on one page."""

from _i2_09 import HARD, METAL, SOFT, STEP, STRUT, page, push, tint

from chb.figlib import FULL, figure

ROWS = (("the step $s$", "negative: iron(III) $-4.56$", "positive: mercury(II) $+5.73$"), ("the cloud", "tight, or a high charge", "loose, lower right of the d block"),
        ("in the ground", "with oxygen: red iron ore", "with sulfur: cinnabar"), ("what pushes", "water goes free, Al with F", "a bond gives heat, Hg with I"),
        ("on heating", "a little stronger", "weaker"))


@figure("i2-09-summary-hard-soft", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="A table with two columns, hard and soft. The step: negative, iron(III) minus 4.56, or positive, mercury(II) plus 5.73. The cloud: tight or a high charge, or loose, lower "
            "right of the d block. In the ground: with oxygen, or with sulfur. What pushes: water goes free, or a bond gives heat. On heating: a little stronger, or weaker. Below: "
            "the rule sorts, it does not explain. Ask for a number.")
def summary(c):
    page(c, FULL, 2.45)
    assert round(STEP["Fe3+"], 2) == -4.56 and round(STEP["Hg2+"], 2) == 5.73
    assert push("Al3+", "F")[2] > 40 > 0 > push("Al3+", "F")[1] and push("Hg2+", "I")[1] > 10 * push("Hg2+", "I")[2]
    for a, b, hue, word in ((2.75, 7.75, HARD, "hard"), (7.95, 13.36, SOFT, "soft")):
        c.polygon([(a, 1.0), (b, 1.0), (b, 6.1), (a, 6.1)], fill=tint(hue, 0.9), color=hue, width=0.9)
        c.text(((a + b) / 2, 5.72), STRUT + r"\textbf{" + word + "}", gap=0, color=hue)
    for k, (name, h, s) in enumerate(ROWS):
        y = 5.0 - 0.82 * k
        c.text((0.1, y), STRUT + name, pos="right", gap=0, color="mutedtext")
        c.text((2.95, y), STRUT + h, pos="right", gap=0)
        c.text((8.15, y), STRUT + s, pos="right", gap=0)
        c.segment((0.1, y + 0.41), (13.36, y + 0.41), color="light", width=0.7)
    c.text((6.73, 0.45), STRUT + r"The rule sorts, it does not explain. \textbf{Ask for a number.}", gap=0, color=METAL)
