"""P7, Chapter 1, fig:mob-where-the-question-stands. From the number of a meter to one ion, one division at a time."""

from _p7 import STRUT, page
from _p7_ideas import box, link

from chb.figlib import FULL, figure


@figure("p7-01-where-the-question-stands", size=(FULL, 1.75), kind="story",
        alt="Four boxes in a row with arrows between them. The resistance R, then the conductivity, then the molar conductivity, "
            "then the share of one ion, its speed. The words at the arrows say what is taken out: the size of the box, the "
            "amount of salt, the other ion. The first two steps are done, and the third comes next.")
def stands(c):
    page(c, FULL, 1.75)
    y = 2.35
    boxes = [box(c, x, y, w, 1.15, lines, strong=k == 2) for k, (x, w, lines) in enumerate((
        (1.05, 1.9, ["resistance", "$R$"]), (4.7, 2.3, ["conductivity", r"$\kappa$"]),
        (8.45, 2.2, ["of one mole", r"$\Lambda$"]), (12.2, 2.0, ["one ion", r"$\lambda,\ u$"])))]
    for a, b, words, done in zip(boxes, boxes[1:], (("without", "the box"), ("without", "the amount"), ("without", "the partner")), (True, True, False), strict=False):
        link(c, a, b, dash="solid" if done else "dashed", width=1.1)
        m = (a[0] + a[2] / 2 + b[0] - b[2] / 2) / 2
        c.text((m, y + 1.6), STRUT + words[0])
        c.text((m, y + 1.15), STRUT + words[1])
    c.text((8.45, 1.1), STRUT + "you are here")
    c.arrow((8.45, 1.35), (8.45, 1.72), width=0.9)
    c.text((12.2, 1.1), STRUT + "the next sections")
