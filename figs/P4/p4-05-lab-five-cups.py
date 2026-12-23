"""P4, Chapter 5, fig:war-lab-five-cups. The plan of the home lab: ten cups, two in each water, in a mixed order, two halves of one tablet per water."""

from _p4_05 import COLD, FULL, INK, WARM, card, cup, math, mix, page, text, tint

from chb.figlib import FILL, figure

H = 2.9
ORDER = (25, 5, 45, 15, 35)
TEMPS = tuple(sorted(ORDER))


def half(c, x, y, side, r=0.27):
    """Half of a round tablet with a broken edge."""
    a = [math.pi / 2 + side * math.pi * i / 16 for i in range(17)]
    pts = [(x + r * math.cos(t), y + r * math.sin(t)) for t in a]
    edge = [(x + 0.035 * (-1) ** j, y - r + 2 * r * j / 6) for j in range(1, 6)]
    c.path([*pts, *edge], closed=True, width=0.8, color=INK, fill=tint("#F59E0B", 0.6), layer=FILL)


@figure("p4-05-lab-five-cups", size=(FULL, H), kind="drawing",
        alt="Five columns for 5, 15, 25, 35 and 45 degrees. In each column stand two cups and above them the two halves of one tablet. The numbers of the runs on the cups are 2 and 7, 4 and 9, "
            "1 and 6, 5 and 10, 3 and 8.")
def cups(c):
    page(c, FULL, H)
    for i, t in enumerate(TEMPS):
        x, first = 1.36 + 2.685 * i, ORDER.index(t) + 1
        col = mix(COLD, WARM, i / 4)
        card(c, x - 1.27, 0.1, x + 1.27, 7.2, fill="white")
        text(c, x, 6.78, f"{t}\\,°C", col)
        half(c, x - 0.12, 5.95, 1)
        half(c, x + 0.12, 5.95, -1)
        text(c, x, 5.38, "one tablet", "muted", size="footnotesize")
        for side, n in ((-1, first), (1, first + 5)):
            u = x + side * 0.6
            c.arrow((u, 5.0), (u, 4.15), color="muted")
            cup(c, u, 1.75, 0.98, 2.1, 0.45, color=col, k=0.72)
            text(c, u, 2.22, str(n), INK)
        text(c, x, 1.25, "runs", "muted", size="footnotesize")
        text(c, x, 0.7, f"{first} and {first + 5}", INK)
