"""O1, Chapter 6, fig:mir-check-tubes. Four tubes with sugar water, drawn in step with their lengths."""

from _o1_06 import page, tint, tube, words

from chb.figlib import FULL, figure

COLOURS = "real"
TUBES = ((10, 0.10), (20, 0.10), (10, 0.25), (5, 0.15))


@figure("o1-06-check-which-tube", size=(FULL, 1.75), aspect="auto", kind="apparatus",
        alt="Four tubes with sugar water. Tube 1: 10 cm, 0.10 g in each mL. Tube 2: 20 cm, 0.10 g/mL. Tube 3: 10 cm, 0.25 g/mL. Tube 4: 5 cm, "
            "0.15 g/mL.")
def four(c):
    page(c, FULL, 1.75)
    place = ((0.75, 3.35), (6.1, 3.35), (0.75, 1.2), (6.1, 1.2))
    work = [length * rho for length, rho in TUBES]
    assert sorted(range(4), key=lambda i: work[i]) == [3, 0, 1, 2]
    for k, ((length, rho), (x, y)) in enumerate(zip(TUBES, place)):
        tube(c, x, x + 0.34 * length, y, 0.4, fill=tint("#5B8DB8", 0.95 - 2.2 * rho), beam=False)
        words(c, x - 0.45, y, rf"\textbf{{{k + 1}}}")
        words(c, x, y - 0.75, f"{length} cm, {rho:.2f} g/mL", pos="right")
