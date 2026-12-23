"""E1, Chapter 6, fig:pan-solution-scratch. The ground of the scratch when the three molecules of oxygen have reacted."""

from _e1 import page
from _e1_06_scratch import BARE, CHROME, IRON, OXYGEN, R, atom, ground, old_skin

from chb.figlib import HALF, MARK, figure

PLACES = (2.6, 3.65, 4.7, 5.75, 6.8, 7.85)
assert len(PLACES) == 6 and len(BARE) == 4


@figure("e1-06-solution-scratch", size=(HALF, 1.75), kind="particles",
        alt="The ground of the scratch after the reaction. The four chromium atoms are now small ions with a plus, six oxygen ions with a minus lie above them, and together with the old skin they close the surface.")
def closed(c):
    page(c, HALF, 1.75)
    x, y = 0.9, 2.15
    ground(c, x, y, ions=True)
    old_skin(c, x, y)
    for i in PLACES:
        p = (x + 2 * R * i, y + 1.8 * R)
        atom(c, p, 0.95 * R, OXYGEN, MARK)
        c.text(p, r"\textbf{--}", pos="center", gap=0)
    c.text((3.2, 3.6), "a closed skin", pos="center")
    for a, colour, name in ((0.35, IRON, "iron"), (1.9, CHROME, "chromium"), (4.2, OXYGEN, "oxygen")):
        atom(c, (a, 0.3), 0.7 * R, colour)
        c.text((a + 0.25, 0.3), name, pos="right", gap=0)
