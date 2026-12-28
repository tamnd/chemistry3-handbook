"""T6, Chapter 7, lab 2. One round with three cups: from the last to the first."""

from _t6 import GREY, TANK, page, rect, says, tint, words
from _t6_07 import FULL, THREE, WATER, cup, figure, same

H = 2.9
same(THREE[4][0], 0.198, 3)


@figure("t6-07-lab-three-cups", size=(FULL, H), kind="apparatus",
        alt="Three cups in a row on a tray, after four rounds: the first one is pale, the second and the third are darker. Four arrows with numbers show one round: first a small cup of the third goes to the sink, then one of the second goes into the third, then one of the first into the second, and last one of clear water into the first. Each cup has a label with LAB, which stands for: lab, do not drink.")
def way(c):
    page(c, FULL, H)
    rect(c, 1.4, 0.95, 12.2, 1.2, colour=GREY, width=1.2, fill=tint(GREY, 0.6))
    xs = (3.3, 6.6, 9.9)
    for x, s, n in zip(xs, THREE[4], (1, 2, 3), strict=True):
        cup(c, x, 1.2, w=1.75, h=2.7, level=0.6, colour=s)
        rect(c, x - 0.62, 3.0, x + 0.62, 3.6, colour=GREY, width=0.7, fill="#ffffff")
        words(c, x, 3.3, "LAB")
        words(c, x, 0.55, f"cup {n}")
    for a, b, k, col, what in ((9.9, 12.6, 1, TANK, "to the sink"), (6.6, 9.9, 2, TANK, ""), (3.3, 6.6, 3, TANK, ""), (0.6, 3.3, 4, WATER, "clear water")):
        p, q = a + 0.35 if k < 4 else a, b - 0.35 if k > 1 else b
        c.path([(p, 4.15), (p + 0.35, 4.85), ((p + q) / 2, 5.1), (q - 0.35, 4.85), (q, 4.15)], color=col, width=1.6, arrow="->")
        c.circle(((p + q) / 2, 5.1), 0.24, fill="#ffffff", color=col, width=1.2)
        words(c, (p + q) / 2, 5.1, str(k))
        if what:
            words(c, (p + q) / 2, 5.65, what)
    words(c, 6.6, 6.55, "one round: four times 50 mL, from the last cup to the first")
    says(c, 13.3, 7.05, "model, after 4 rounds; LAB: lab, do not drink")
