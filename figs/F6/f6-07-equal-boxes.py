"""F6, Chapter 7, fig:krl-equal-boxes. Four equal boxes with six molecules in each, and the weight of the gas."""

from _f6_07 import FULL, GREY, INK, MOLECULE, SOURCE, box, figure, molecule, page, say


BOXES = (("hydrogen", ("H", "H")), ("oxygen", ("O", "O")), ("hydrogen chloride", ("H", "Cl")), ("carbon dioxide", ("O", "C", "O")))
AT = ((0.72, 2.45), (1.95, 2.75), (0.8, 1.55), (2.1, 1.75), (0.95, 0.6), (2.15, 0.75))


@figure("f6-07-equal-boxes", size=(FULL, 2.2), aspect="auto", kind="particles",
        alt="Four boxes of the same size, each with six molecules: hydrogen, oxygen, hydrogen chloride and carbon dioxide. Under "
            "them the weight of one molecule, 2, 32, 36.5 and 44, and how many times as heavy as hydrogen the gas is: 1, 16, "
            "18.25 and 22.")
def equal_boxes(c):
    page(c, FULL, 2.2)
    for k, (name, atoms) in enumerate(BOXES):
        x0, y0 = 0.1 + 3.4 * k, 1.95
        box(c, x0, y0, x0 + 2.95, y0 + 3.3, "#F4F9FC", GREY, 1.4)
        for x, y in AT:
            molecule(c, x0 + x, y0 + y, atoms, 0.165 if len(atoms) == 3 else 0.24)
        m = MOLECULE[name]
        say(c, x0 + 1.47, 1.5, name, color=INK)
        say(c, x0 + 1.47, 1.0, f"one molecule {m:g}", color=SOURCE)
        say(c, x0 + 1.47, 0.5, f"{m / 2:g} times hydrogen" if k else "the ruler", color=GREY)
