"""P1, Chapter 5, fig:lin-bohr-model. The first three circles of Bohr, true to scale among themselves, and what the model
gets right and wrong. The caption says that the atom does not look like this."""

from _p1_05 import A0

from chb.figlib import FULL, figure

RADII = [round(n * n * A0) for n in (1, 2, 3)]
assert RADII == [53, 212, 476]


@figure("p1-05-bohr-model", size=(FULL, 2.6), kind="drawing",
        alt="On the left a nucleus with three dashed circles around it, with radii of 53, 212 and 476 picometres. On the "
            "right two lists. Right: the energies when there is one electron, the value of the Rydberg constant, the size "
            "of the atom. Wrong: the path of the electron, every atom with two or more electrons, and no reason for the "
            "allowed circles.")
def bohr_model(c):
    k, x0, y0 = 2.45 / RADII[2], 2.6, 2.5
    for n, r in zip((1, 2, 3), RADII, strict=True):
        c.circle((x0, y0), k * r, color="muted", width=0.9, dash="dashed")
    c.circle((x0, y0), 0.07, color=None, fill="#B91C1C")
    c.text((x0, y0 + k * RADII[0] + 0.02), "53", pos="above", gap=3, size="footnotesize")
    c.text((x0, y0 + k * RADII[1] + 0.02), "212", pos="above", gap=3, size="footnotesize")
    c.text((x0, y0 + k * RADII[2] + 0.02), "476 pm", pos="above", gap=3, size="footnotesize")
    for y, head, col, rows in (
            (4.7, "Right", "#15803D", ("the energies, if there is one electron", "the value of the Rydberg constant",
                                       "the size of the atom, about 0.1 nm")),
            (2.2, "Wrong", "#B91C1C", ("the path of the electron", "every atom with two or more electrons",
                                       "no reason why only these circles are allowed"))):
        c.text((6.1, y), head, pos="right", gap=0, color=col)
        for i, t in enumerate(rows):
            c.circle((6.25, y - 0.55 * (i + 1)), 0.05, color=None, fill=col)
            c.text((6.5, y - 0.55 * (i + 1)), t, pos="right", gap=0)
