"""F4, Chapter 11, fig:han-problem-models. Four clay models: which letter has each centre?"""

from _f4_06 import TETRAHEDRON, balls
from _f4_11 import order, page, turns

from chb.figlib import FULL, figure

COLOURS = "real"
# the balls by the places of the tetrahedron; black is CH3 in A, B and C, and CH2SH in D
FOUR = {"A": (("COOH", "NH2", "CH3", "H"), "R"), "B": (("CH3", "NH2", "COOH", "H"), "S"), "C": (("COOH", "CH3", "H", "NH2"), "R"),
        "D": (("COOH", "NH2", "CH3", "H"), "S")}


@figure("f4-11-problem-model-letter", size=(FULL, 1.75), aspect="auto", kind="molecule-3d",
        alt="Four clay models with a grey ball in the middle. The balls above, at the left in front, at the right in front and behind are: A red, "
            "blue, black, white; B black, blue, red, white; C red, black, white, blue; D red, blue, black, white.")
def problem_model_letter(c):
    page(c, FULL, 1.75)
    for k, (name, (who, want)) in enumerate(FOUR.items()):
        at = dict(zip(who, (TETRAHEDRON[p] for p in ("up", "left", "right", "back")), strict=True))
        real = {("CH2SH" if g == "CH3" and name == "D" else g): v for g, v in at.items()}
        got = turns([real[g] for g in order(tuple(real))])
        assert got == want, (name, got)
        x = 1.75 + 3.33 * k
        balls(c, (x, 2.2), at, scale=1.1, r=0.4, core=0.28, turn=20, tilt=24)
        c.text((x - 1.35, 3.7), rf"\textbf{{{name}}}")
