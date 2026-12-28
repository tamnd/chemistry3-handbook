"""Q2, Chapter 1, fig:pln-lab-form. The empty form for the activity."""
from _q2_01 import BACK, FULL, HYBRID, PARTS, STRUT, card, figure, page, tint


@figure("q2-01-lab-form-to-copy", size=(FULL, 3.4), kind="drawing",
        alt="An empty form with seven rows. On the left stand the names: question, difference, model, method, allowed error, test, end. Each row has dotted lines to write on, and on the right a narrow column with the heading holes for the other person.")
def empty(c):
    page(c, FULL, 3.4)
    card(c, 0.2, 0.2, 13.25, 7.75, color="ink", width=1.0)
    c.polygon([(11.6, 0.23), (13.22, 0.23), (13.22, 7.72), (11.6, 7.72)], color=None, fill=tint(HYBRID, 0.94), layer=BACK)
    c.text((12.42, 8.1), STRUT + "holes", color=HYBRID)
    c.text((0.35, 8.1), STRUT + "My question of today", pos="right", gap=0, color="muted")
    h = 7.55 / 7
    for i, name in enumerate(PARTS):
        y = 7.75 - h * i
        if i:
            c.segment((0.2, y), (13.25, y), color="light", width=0.8)
        c.text((0.35, y - h / 2), STRUT + f"{i + 1}  {name}", pos="right", gap=0, color=HYBRID)
        for k in (1, 2):
            c.segment((3.3, y - h * (0.42 * k + 0.02)), (11.4, y - h * (0.42 * k + 0.02)), color="muted", width=0.5, dash="dotted")
    c.segment((3.1, 0.2), (3.1, 7.75), color="light", width=0.8)
