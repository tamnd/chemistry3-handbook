"""S15, Chapter 3, fig:tbl-lab-tenth-setup. Four equal cups, a spoon, a ruler and a pocket scale for the home lab."""

from _s15 import MARK, STRUT, page, pocket_scale, spoon

from chb.figlib import FULL, figure


@figure("s15-03-lab-tenth-setup", size=(FULL, 1.65), kind="apparatus",
        alt="Four equal clear plastic cups in a row with the labels salt, sugar, baking soda and water, all still empty. On the right a pocket scale that shows 0.00 g and a spoon.")
def f(c):
    page(c, FULL, 1.65)
    for x, name in ((1.4, "salt"), (3.9, "sugar"), (6.4, "baking soda"), (8.9, "water")):
        c.path([(x - 0.85, 3.6), (x - 0.7, 1.3), (x + 0.7, 1.3), (x + 0.85, 3.6)], width=1.2)
        c.rounded_rect(x - 1.05, 2.0, x + 1.05, 2.55, 0.05, width=0.7, fill="white")
        c.text((x, 2.27), STRUT + name)
    top = pocket_scale(c, 11.8, 1.3, "0.00 g", 2.6)
    spoon(c, 11.0, 3.3, w=2.0, full=False)
    c.segment((0.2, 1.3), (13.2, 1.3), color="muted", width=0.7)
    c.text((5.15, 0.85), "four equal clear plastic cups, dry, with their names on them")
    c.text((5.15, 0.4), "and the mark: lab, not food", color=MARK)
    c.text((11.8, 0.85), "step 0.01 g")
