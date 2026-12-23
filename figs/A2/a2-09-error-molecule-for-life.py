"""A2, Chapter 9, fig:exh-error-life. The idea that a molecule keeps its atoms, and what happens to the hydrogen on oxygen."""

from _a2_09 import FULL, STRUT, WRONG, balls, cross, figure, frame, hook, page


@figure("a2-09-error-molecule-for-life", size=(FULL, 2.4), aspect="auto", kind="story",
        alt="Two boxes. Left, the idea, with a cross: a year later the red ring is still on the same OH of the same molecule. Right, what happens, with a hook: the "
            "OH of the alcohol has another hydrogen without a ring, and the hydrogen with the red ring sits in a molecule of water.")
def life(c):
    page(c, FULL, 2.4)
    frame(c, 0.2, 0.2, 6.45, 5.45, "the idea")
    frame(c, 7.0, 0.2, 13.25, 5.45, "what happens")
    balls(c, "ethanol", 3.1, 4.0, last="H", ring=WRONG)
    c.text((3.3, 2.8), STRUT + "one year later", color="mutedtext")
    balls(c, "ethanol", 3.1, 1.5, last="H", ring=WRONG)
    cross(c, 6.0, 0.7, 0.22)
    balls(c, "ethanol", 9.1, 4.0, last="H", ring=WRONG)
    c.text((9.6, 2.8), STRUT + "much less than a second later", color="mutedtext")
    balls(c, "ethanol", 8.9, 1.5, last="H")
    c.circle((11.65 + 0.408, 1.8 - 0.33), 0.33, color=WRONG, fill="#FCE7EC", width=1.6)
    balls(c, "water", 11.65, 1.8, both=("H", "H"))
    hook(c, 12.75, 0.7, 0.22)
