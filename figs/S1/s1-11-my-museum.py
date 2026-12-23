"""S1, Chapter 11, fig:new-my-museum. Seven things, two picture cards and nine labels on a table with a step. Mai stands behind it."""

from _s1 import CM, MATERIALS, TABLE_EDGE, Art, box, ground, page, person, thing
from _s1_02 import cup

from chb.figlib import FULL, figure

COLOURS = "real"
LOW = (("spoon", "wood", 0.92), ("spoon", "metal", 0.92), ("ball", "plastic", 1.0), ("book", "paper", 0.95), ("towel", "cloth", 0.95))
HIGH = (("boot", "rubber", 0.88), ("stone", "stone", 0.92), ("glass", "glass", 0.8), ("cup", "pottery", 0.8))


@figure("s1-11-my-museum", size=(FULL, 3.5), kind="story",
        alt="Mai stands behind a table with a step. On the step stand a rubber boot, a stone, a card with a picture of a glass and a card with a picture of a cup. In front "
            "lie a wooden spoon, a metal spoon, a plastic ball, a paper book and a towel of cloth. Each of the nine has a label with the word for its material.")
def my_museum(c):
    page(c, FULL, 3.5)
    ground(c, 0.05, 0.05, 13.4, CM * 3.5 - 0.05)
    a = Art(c)
    person(c, "mai", (11.75, 3.25), 0.86, left=(-1.2, 2.0), right=(1.05, 2.0), look=(-0.9, -0.5), legs=False)
    a.shape(box(0.35, 3.0, 13.1, 5.15, 0.05), "#D2A067", TABLE_EDGE, 1.3)
    a.shape(box(0.35, 4.95, 13.1, 5.2, 0.05), "#E9BE8A", TABLE_EDGE, 1.3)
    a.shape(box(0.15, 0.1, 13.3, 1.35, 0.05), "#D2A067", TABLE_EDGE, 1.3)
    a.shape(box(0.15, 1.15, 13.3, 1.4, 0.05), "#E9BE8A", TABLE_EDGE, 1.3)

    def label(x, y, word):
        a.shape(box(x - 1.12, y, x + 1.12, y + 0.72, 0.08), "#FFFFFF", MATERIALS["paper"][1], 1.2)
        a.word((x, y + 0.36), word)

    for k, (name, material, s) in enumerate(LOW):
        x = 1.5 + 2.6 * k
        thing(Art(c, (x, 1.4), s), name, material)
        label(x, 0.38, material)
    for k, (name, material, s) in enumerate(HIGH):
        x = 1.5 + 2.6 * k
        if material in ("glass", "pottery"):
            a.shape(box(x - 0.95, 5.2, x + 0.95, 7.7, 0.06), "#FFFFFF", MATERIALS["paper"][1], 1.4)
            q = Art(c, (x - (0.0 if material == "glass" else 0.12), 5.65), s)
            if material == "glass":
                thing(q.sub(s=1.4), name, material)
            else:
                cup(q, material)
        else:
            thing(Art(c, (x, 5.2), s), name, material)
        label(x, 4.12, material)
