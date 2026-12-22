"""F4, Chapter 1, fig:nam-problem-lost. Three open cups on a scale, before and after the foam. The readings are made up; the
program checks that they fit the computed losses for 3.0 g of the three sodas, a little below each."""

from _f4_names import COUNT, MARK, STRUT, cup, gas, page

from chb.figlib import FULL, figure

BEFORE = 208.30
AFTER = {"A": 206.85, "B": 207.13, "C": 207.90}
for (letter, after), name in zip(AFTER.items(), ("baking soda", "washing soda", "its crystals"), strict=True):
    assert 0.85 < (BEFORE - after) / gas(name, 3.0) < 0.95, letter


@figure("f4-01-problem-lost-mass", size=(FULL, 2.2), aspect="auto", kind="apparatus",
        alt="Three open cups, each on a scale. All read 208.30 g before the foam. After the foam cup A reads 206.85 g, cup B 207.13 g "
            "and cup C 207.90 g.")
def problem_lost_mass(c):
    page(c, FULL, 2.2)
    for k, (letter, after) in enumerate(AFTER.items()):
        x = 2.24 + 4.49 * k
        cup(c, x, 3.0, 1.5, 1.9, level=0.55)
        c.rounded_rect(x - 1.5, 2.7, x + 1.5, 2.95, 0.06, fill="white", width=1.0)
        c.polygon([(x - 1.75, 0.2), (x + 1.75, 0.2), (x + 1.5, 2.7), (x - 1.5, 2.7)], fill="#F4F2EC", width=1.0)
        c.text((x, 5.3), STRUT + letter)
        c.text((x, 1.95), STRUT + f"before {BEFORE:.2f} g", color="mutedtext")
        c.text((x, 1.2), STRUT + "after", color="mutedtext")
        c.text((x, 0.65), STRUT + f"{after:.2f} g", color=(MARK, COUNT, MARK)[k])
