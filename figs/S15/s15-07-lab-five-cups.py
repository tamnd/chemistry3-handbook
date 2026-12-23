"""S15, Chapter 7, fig:run-lab-five-cups. The table before the home lab with five cups."""

from _s15 import MARK, STRUT, open_cup, page, pocket_scale, spoon

from chb.figlib import FULL, figure, tint


def glasses(c, x, y):
    for s in (-1, 1):
        c.rounded_rect(x + s * 0.55 - 0.46, y - 0.3, x + s * 0.55 + 0.46, y + 0.3, 0.14, width=1.4, fill=tint("#0369A1", 0.9))
        c.path([(x + s * 1.01, y + 0.12), (x + s * 1.35, y + 0.28)], width=1.4)
    c.segment((x - 0.09, y + 0.08), (x + 0.09, y + 0.08), width=1.4)


@figure("s15-07-lab-five-cups", size=(FULL, 2.45), kind="apparatus",
        alt="A table. Behind stand five wide open cups with vinegar, with the marks 1 to 5. In front lie a pocket scale, five small paper cups with 1, 2, 3, 4 and 5 g of soda, a spoon, and safety glasses.")
def f(c):
    page(c, FULL, 2.45)
    c.segment((0.2, 3.6), (13.25, 3.6), color="muted", width=0.8)
    for k in range(5):
        x = 1.6 + 2.56 * k
        open_cup(c, x, 3.6, 2.2, 1.35, 0.42)
        c.text((x, 5.35), STRUT + f"cup {k + 1}", color=MARK)
    c.segment((0.2, 1.05), (13.25, 1.05), color="muted", width=0.8)
    pocket_scale(c, 1.55, 1.05, "0.00 g", 2.6)
    for k in range(5):
        x, h = 3.75 + 1.0 * k, 0.1 + 0.07 * k
        c.path([(x - 0.27, 1.05), (x + 0.27, 1.05), (x + 0.38, 1.85), (x - 0.38, 1.85)], closed=True, width=0.8, fill="white")
        c.path([(x - 0.26, 1.85), (x - 0.1, 1.85 + h), (x + 0.12, 1.85 + h), (x + 0.26, 1.85)], closed=True, width=0.6, fill=tint("ink", 0.9))
        c.text((x, 0.7), STRUT + f"{k + 1} g")
    spoon(c, 8.95, 1.3, 1.6, full=False)
    glasses(c, 11.9, 1.45)
    c.text((1.55, 0.7), STRUT + "scale")
    c.text((9.6, 0.7), STRUT + "dry spoon")
    c.text((11.9, 0.7), STRUT + "glasses")
    c.text((5.75, 0.2), STRUT + "soda in paper cups")
