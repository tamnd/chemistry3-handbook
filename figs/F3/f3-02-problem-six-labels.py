"""F3, Chapter 2, fig:usi-problem-six-labels. Six labels with percent, per mille, ppm and mg/L. The products are made up."""

from _f3_02 import GOOD, POINT, tint

from chb.figlib import FULL, figure

LABELS = (("a", "Vinegar", r"5\% acid"), ("b", "Beer", r"4.8\% vol"), ("c", "Silver ring", "925"),
          ("d", "Toothpaste", "1450 ppm fluoride"), ("e", "Mineral water", "sodium 14 mg/L"), ("f", "Chocolate", r"70\% cocoa"))


@figure("f3-02-problem-six-labels", size=(FULL, 1.8), kind="drawing",
        alt="Six labels. Vinegar: 5 percent acid. Beer: 4.8 percent vol. Silver ring: 925. Toothpaste: 1450 ppm fluoride. Mineral water: sodium 14 mg/L. "
            "Chocolate: 70 percent cocoa.")
def six_labels(c):
    for k, (letter, thing, words) in enumerate(LABELS):
        x, y = 8.2 * (k % 3), -2.9 * (k // 3)
        c.rounded_rect(x, y, x + 6.9, y + 2.2, 0.25, color=GOOD, width=1.0, fill=tint(GOOD, 0.9))
        c.text((x - 0.2, y + 1.9), f"({letter})", pos="left", gap=0)
        c.text((x + 3.45, y + 1.55), thing, pos="center", color=GOOD)
        c.text((x + 3.45, y + 0.65), words, pos="center", color=POINT)
