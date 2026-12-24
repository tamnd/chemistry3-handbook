"""S15, Chapter 5, fig:pct-how-the-slip-is-made. The idea of a combustion analysis: a crumb burns in oxygen, and two gases are caught."""

from _s15 import MARK, box, link
from _s15_05 import ball, slip, slip_of, words

from chb.figlib import FULL, figure

A = slip_of({"C": 1, "H": 2, "O": 1})


@figure("s15-05-how-the-slip-is-made", size=(FULL, 1.75), kind="drawing",
        alt="A map from left to right. A crumb of the powder and pure oxygen go into a hot tube. Carbon dioxide and water come out, and each is caught and weighed. They give C and H, the rest is O, and the slip is ready.")
def f(c):
    c.view(0, 2.54 * FULL, 0.72, 0.72 + 2.54 * 1.75)
    crumb = box(c, 1.25, 4.2, 2.1, 1.0, ["a weighed", "crumb"])
    oxygen = box(c, 1.25, 1.7, 2.1, 1.0, ["pure", "oxygen"], colour="#C20000")
    tube = box(c, 4.6, 2.95, 2.2, 1.2, ["burns in a", "hot tube"], colour="#B45309", strong=True)
    c2 = box(c, 8.0, 4.2, 2.5, 1.5, ["carbon dioxide", ""], colour="#6B7280")
    h2 = box(c, 8.0, 1.7, 2.5, 1.5, ["water", ""], colour="#0369A1")
    for dx, s in ((-0.34, "O"), (0.34, "O"), (0, "C")):
        ball(c, 8.0 + dx, 3.88, s, r=0.24)
    for dx, dy, s in ((-0.3, -0.16, "H"), (0.3, -0.16, "H"), (0, 0, "O")):
        ball(c, 8.0 + dx, 1.42 + dy, s, r=0.25, show="none" if s == "H" else "symbol")
    for a, b in ((crumb, tube), (oxygen, tube), (tube, c2), (tube, h2)):
        link(c, a, b)
    paper = (11.9, 2.95, 2.4, 1.9)
    slip(c, 11.9, 3.88, A, w=2.4)
    link(c, c2, paper)
    words(c, 10.02, 4.25, "all the C", color="mutedtext")
    link(c, h2, paper)
    words(c, 10.02, 1.65, "all the H", color="mutedtext")
    words(c, 11.9, 1.45, ["the rest of", "the crumb is O"], color=MARK)
    c.path([(11.9, 1.68), (11.9, 1.95)], color=MARK, width=0.9, arrow="->")
