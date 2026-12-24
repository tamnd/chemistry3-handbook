"""B1, Chapter 10, fig:swe-name-the-link. Three pairs of glucose rings as plates: beta-1,3, alpha-1,6 and alpha-1,1-alpha."""

from _b1 import page
from _b1_10 import Plate, group, number, plates, stop, tag, wedge
from chb.figlib import FULL, figure

H, S = 1.75, 0.72


@figure("b1-10-check-name-the-link", size=(FULL, H), kind="structure",
        alt="Three pairs of glucose rings with the letters A, B and C, seen from above with numbered corners. Full wedges come out of the paper and broken ones go behind it. A: a full wedge from carbon 1 of the left ring to an oxygen atom, and a full wedge from there to carbon 3 of the right ring. B: a broken wedge from carbon 1 to an oxygen atom, then carbon 6 of the right ring, which stands on a full wedge at carbon 5. C: broken wedges from carbon 1 of both rings to one oxygen atom. In A and B carbon 1 of the right ring has an OH group.")
def f(c):
    page(c, FULL, H)
    y = 2.1
    for x, letter in ((0.25, "A"), (4.75, "B"), (9.15, "C")):
        tag(c, letter, x, 4.1)
    a = Plate(c, 0.95, y, turn=60, size=S)
    b = Plate(c, 3.6, y, turn=0, size=S, show=(1,))
    plates(c, a, 1, "up", b, 3, "up")
    a = Plate(c, 5.75, y + 0.45, form="a", turn=60, size=S)
    b = Plate(c, 7.95, y - 0.8, turn=60, size=S, show=(1,), six=False)
    six = b.end(5)
    o = six - (0.45, -0.25)
    wedge(c, b[5], six, "w")
    c.segment(six, stop(six, o), color="ink", width=1.2)
    group(c, o, "O")
    wedge(c, a[1], stop(a[1], o), "h")
    number(c, six + (0.18, 0.16), 6)
    a = Plate(c, 10.0, y, form="a", turn=60, size=S)
    b = Plate(c, 12.65, y, form="a", turn=240, size=S)
    plates(c, a, 1, "down", b, 1, "down")
