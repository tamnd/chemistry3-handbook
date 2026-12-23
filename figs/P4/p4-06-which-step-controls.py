"""P4, Chapter 6, fig:nev-which-step-controls. Two taps in a row, and between them a pipe with a pump back to the tank."""

from _p4_06 import BACK, FULL, UNDER, WATER, page, tint

from chb.figlib import figure


def tap(c, x, y, words):
    c.path([(x - 0.3, y - 0.3), (x + 0.3, y + 0.3), (x + 0.3, y - 0.3), (x - 0.3, y + 0.3)], closed=True, width=1.0, fill="white")
    c.segment((x, y), (x, y + 0.55), width=1.2)
    c.segment((x - 0.28, y + 0.55), (x + 0.28, y + 0.55), width=1.8)
    c.text((x, y - 0.4), words, pos="below", gap=3)


@figure("p4-06-which-step-controls", size=(FULL, 2.45), kind="drawing",
        alt="A tank on the left. A pipe leads from its foot through a first tap, past a junction and through a second tap to a glass on the right. From the "
            "junction a side pipe with a pump goes up and back into the top of the tank.")
def taps(c):
    page(c, FULL, 2.45)
    c.path([(0.5, 1.2), (2.7, 1.2), (2.7, 4.1), (0.5, 4.1)], closed=True, color=None, fill=tint(WATER, 0.75), layer=UNDER)
    c.path([(0.5, 5.0), (0.5, 1.2), (2.7, 1.2), (2.7, 5.0)], width=1.1)
    c.segment((0.5, 4.1), (2.7, 4.1), color=WATER)
    pipe = {"color": WATER, "width": 3.4}
    c.path([(2.75, 1.7), (11.3, 1.7), (11.3, 1.25)], **pipe)
    c.path([(7.0, 1.7), (7.0, 5.5), (1.6, 5.5), (1.6, 4.65)], **pipe)
    c.arrow((5.2, 5.95), (3.4, 5.95), color=BACK, width=1.2)
    c.text((5.35, 5.95), "back to the tank", pos="right", gap=2, color=BACK)
    tap(c, 4.9, 1.7, "first tap")
    tap(c, 9.0, 1.7, "second tap")
    c.path([(10.8, 1.1), (10.9, 0.1), (11.7, 0.1), (11.8, 1.1)], width=1.1)
    c.path([(10.86, 0.5), (10.9, 0.1), (11.7, 0.1), (11.74, 0.5)], closed=True, color=None, fill=tint(WATER, 0.6), layer=UNDER)
    c.circle((7.0, 3.6), 0.42, width=1.1, fill="white")
    c.path([(6.72, 3.42), (7.28, 3.42), (7.0, 3.95)], closed=True, width=1.0, fill=tint(BACK, 0.6))
    c.text((7.42, 3.6), "pump", pos="right", gap=3)
    c.text((1.6, 2.7), "tank", pos="center")
    c.text((12.0, 0.6), "glass", pos="right", gap=0)
