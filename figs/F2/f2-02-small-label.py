"""F2, Chapter 2, fig:lbl-small-label. A flask with one word on it, and the same flask with a label that helps a stranger."""

from _f2_label import GLASS, LIQUID, card, left, pictures, tint

from chb.figlib import FULL, figure

COLOURS = "real"


def flask(c, x, w=3.4, h=5.4):
    n = 0.5
    c.path([(x - w / 2 + 0.36, 1.6), (x - w / 2, 0.1), (x + w / 2, 0.1), (x + w / 2 - 0.36, 1.6)], closed=True, fill=tint(LIQUID, 0.8), color=None)
    c.path([(x - n, h), (x - n, 3.9), (x - w / 2, 0.25), (x - w / 2 + 0.12, 0.05), (x + w / 2 - 0.12, 0.05), (x + w / 2, 0.25), (x + n, 3.9), (x + n, h)],
           color=GLASS, width=1.6)
    c.rounded_rect(x - n + 0.06, h - 0.35, x + n - 0.06, h + 0.3, 0.05, fill="#6B7280", color="ink", width=0.7)


@figure("f2-02-small-label", size=(FULL, 2.3), kind="drawing",
        alt="Left, a flask with the word acid. Right, the same flask with a larger label: acetic acid in water, 30 % by mass, the corrosion sign, Danger, "
            "Causes severe skin burns and eye damage, and the lines name and date.")
def small_label(c):
    c.view(0, 13.4, 0, 5.8)
    flask(c, 2.1)
    card(c, 1.4, 1.2, 2.8, 1.95)
    c.text((2.1, 1.58), "acid", size="large", gap=0)
    c.arrow((4.0, 2.8), (5.0, 2.8), width=1.6)
    c.path([(7.7, 2.0), (8.8, 5.55), (8.8, 0.15), (7.7, 1.2)], closed=True, fill="#F1F5F9", color=None)
    flask(c, 7.0)
    card(c, 6.3, 1.2, 7.7, 1.95)
    card(c, 8.8, 0.15, 13.3, 5.55)
    left(c, 9.0, 5.1, "Acetic acid", size="large")
    left(c, 9.0, 4.55, r"in water, 30 \% by mass")
    pictures(c, 8.95, 3.3, 0.8, ["GHS05"])
    left(c, 10.75, 3.3, "Danger", size="large")
    left(c, 9.0, 2.1, ["Causes severe skin burns", "and eye damage."])
    left(c, 9.0, 0.95, "your name, 14 October")
    for y in (1.75, 1.58, 1.41):
        c.segment((6.45, y), (7.55, y), color="muted", width=0.8)
