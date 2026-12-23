"""A1, Chapter 6, fig:act-correct. Four stations from the constant of the table to the reading of the meter."""

from _a1_06 import ANALYTE, GREY, PKA, RIGHT, STRUT, W, page, step
from _a1_ideas import box, link

from chb.figlib import FULL, figure

K, S = PKA["phthalic acid"][1], step(0.1)
assert f"{K:.2f} {S:.3f} {K - 3 * S:.2f}" == "5.41 0.107 5.09"


@figure("a1-06-correct-a-constant", size=(FULL, 1.75), aspect="auto", kind="map",
        alt="Four boxes joined by arrows. The table gives 5.41 for no ions. The squared charges are 1 and 4, so three steps. The ionic strength is 0.100 mol/L, so one step is 0.107. "
            "The meter will say 5.41 minus 3 times 0.107, which is 5.09.")
def stations(c):
    page(c, FULL, 1.75)
    boxes = []
    for k, (head, lines, ink) in enumerate((("the table", ["no ions at all", r"$\mathrm{p}K_\mathrm{a} = 5.41$"], GREY),
                                            ("the charges", [r"$2^2 - 1^2 = 3$", "three steps"], ANALYTE),
                                            ("the crowd", [r"$I = 0.100$ mol/L", r"$s = 0.107$"], ANALYTE),
                                            ("the glass", [r"$5.41 - 3 \times 0.107$", r"$= 5.09$"], RIGHT))):
        x = 1.55 + 3.45 * k
        boxes.append(box(c, x, 1.75, 2.85, 1.5, lines, ink, strong=k == 3, line=0.55))
        c.text((x, 2.95), STRUT + f"{k + 1}. {head}")
        if k:
            link(c, boxes[-2], boxes[-1])
    c.text((W / 2, 0.45), STRUT + "Bower and Bates measured 5.08.", color="mutedtext")
