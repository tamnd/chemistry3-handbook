"""S15, Chapter 11, fig:bur-solution-ion-boxes. The three boxes with their ions and the new molecules of water."""

from _s15 import page
from _s15_11 import ion_box

from chb.figlib import FULL, figure

START = {"H+": 8, "Cl-": 8}
MIDDLE = {"H+": 4, "Cl-": 8, "Na+": 4, "H2O": 4}
END = {"Cl-": 8, "Na+": 8, "H2O": 8}
for _b in (START, MIDDLE, END):
    assert _b.get("H+", 0) + _b.get("Na+", 0) == _b["Cl-"]


def mixed(box):
    """The things of a box one after the other, so that no kind stands in one block."""
    left, out = dict(box), []
    while any(left.values()):
        for s in left:
            if left[s]:
                left[s] -= 1
                out.append(s)
    return out


@figure("s15-11-solution-ion-boxes", size=(FULL, 2.8), kind="particles",
        alt="Three boxes. At the start: eight H+ and eight Cl-. After four units of NaOH: four H+, eight Cl-, four Na+ and four molecules of water. At the end: no H+, eight Cl-, eight Na+ and eight molecules of water.")
def f(c):
    page(c, FULL, 2.8)
    for x, b, name in ((0.1, START, "at the start"), (4.6, MIDDLE, "after 4 units of NaOH"), (9.1, END, "at the end")):
        ion_box(c, x, 0.75, 4.25, 6.1, mixed(b), 4, name, dy=0.98, r=0.25)
