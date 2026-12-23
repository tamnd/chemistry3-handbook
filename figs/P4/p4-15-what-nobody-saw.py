"""P4, Chapter 15, fig:clo-nobody-saw. What each group changed and what it did not look at."""

from _p4_15 import FULL, HOI, NEW, OLD, UNDER, page, tint

from chb.figlib import figure


@figure("p4-15-what-nobody-saw",
        size=(FULL, 2.75),
        aspect="auto",
        kind="drawing",
        alt="A table with seven rows and two columns, 2019 and 2025. Vitamin C: changed, changed. Iodine: changed, changed. "
        "Peroxide: the same in all, changed. Warmth of the water: 40 degrees, once, in both. A gas: not looked at, in both. "
        "Sour or not (pH): not looked at, in both. The hidden HOI: not looked at, in both.")
def what_nobody_saw(c):
    page(c, FULL, 2.75)
    rows = (
        ("vitamin C", 1, 1),
        ("iodine", 1, 1),
        ("peroxide", 0, 1),
        ("warmth", 2, 2),
        ("a gas", 3, 3),
        ("how sour (pH)", 3, 3),
        ("the hidden $" + HOI + "$", 3, 3),
    )
    words = ("the same in all", "changed", "water of 40 °C, once", "")
    for x, year, col in ((6.2, "2019", OLD), (10.9, "2025", NEW)):
        c.text((x, 6.55), year, pos="center", color=col)
    for i, (name, a, b) in enumerate(rows):
        y = 5.75 - 0.85 * i
        c.text((0.3, y), name, pos="right", gap=0)
        for x, k, col in ((6.2, a, OLD), (10.9, b, NEW)):
            fill = tint(col, 0.7) if k == 1 else tint(col, 0.94) if k < 3 else "white"
            c.rounded_rect(
                x - 2.2,
                y - 0.35,
                x + 2.2,
                y + 0.35,
                0.1,
                color=col if k < 3 else "muted",
                fill=fill,
                width=0.8 if k < 3 else 0.5,
                dash="solid" if k < 3 else "dashed",
                layer=UNDER,
            )
            if words[k]:
                c.text((x, y), words[k], pos="center")
