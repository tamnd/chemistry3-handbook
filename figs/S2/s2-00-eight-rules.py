"""S2, Front matter, fig:s2-eight-rules. The eight rules of the labs, one picture for each."""

from _s2 import box, floor, number, oval, person, pool, rim, table, tube
from _s2_00 import INK, NO, WATER, YES, Art, cross, dish, grid, small, tick
from _s2_fridge import fridge
from _s2_ice import block

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-00-eight-rules", size=(FULL, 3.5), kind="drawing",
        alt="Eight numbered cards. Six have a green tick: 1, Grandfather stands beside Mai. 2, a block of ice lies on a plate, and Sam waits beside "
            "it with a question mark over his head. 3, Grandfather wipes water from the floor. 6, Grandfather stands at the open freezer. 7, Mai and "
            "Grandfather go hand in hand beside a pond. 8, Mai dries her hands with a towel. Two have a red cross: 4, Sam holds ice at his open "
            "mouth. 5, a kettle with a white cloud at its spout.")
def eight_rules(c):
    good = (1, 2, 3, 6, 7, 8)
    for k, (x0, y0, x1, y1) in enumerate(grid(c, 8, 4, 3.5, fills=[YES if n + 1 in good else NO for n in range(8)])):
        n, x, y, a = k + 1, (x0 + x1) / 2, y0 + 0.25, Art(c)
        if n == 1:
            person(c, "grandfather", (x + 0.5, y), 0.36, look=(-1, -0.8))
            person(c, "mai", (x - 0.85, y), 0.38, look=(1, 0.5))
        elif n == 2:
            person(c, "sam", (x - 0.8, y), 0.42, look=(1, -0.5))
            table(c, x - 0.1, x1 - 0.1, y + 1.35, 0.4, leg=y)
            dish(Art(c, (x + 0.72, y + 1.15), 0.6), 1.0)
            block(Art(c, (x + 0.72, y + 1.1), 0.36), 0.05, puddle=0)
            a.shape(tube([(x + 0.4, y + 2.42), (x - 0.12, y + 2.2)], 0.24, 0.04, soft=False), "#FFFFFF", INK, 1.2)
            a.shape(oval((x + 0.6, y + 2.6), 0.42, 0.4), "#FFFFFF", INK, 1.2)
            a.word((x + 0.6, y + 2.58), r"\textbf{?}")
        elif n == 3:
            pool(Art(c, (x + 0.55, y + 0.35), 0.55), rim(1.0))
            p = person(c, "grandfather", (x - 0.75, y + 0.05), 0.36, right=(2.0, 1.4), look=(1, -1))
            q = p.T([(2.0, 1.4)])[0]
            a.stroke([(q[0] - 0.12, q[1] + 0.75), (q[0] + 0.34, y + 0.5)], "#7A4B22", 4.2, soft=False)
            a.shape(box(q[0] - 0.05, y + 0.28, q[0] + 0.75, y + 0.56, 0.08), "#F6C93C", "#8A6410", 1.2)
        elif n == 4:
            p = person(c, "sam", (x - 0.2, y), 0.5, right=(1.35, 3.55), mood="o")
            q = p.T([(0.72, 4.35)])[0]
            a.shape(box(q[0] - 0.2, q[1] - 0.2, q[0] + 0.2, q[1] + 0.2, 0.06), "#D9EEF8", "#4F87B0", 1.4)
        elif n == 5:
            small(c, (x0 + 0.25, y0 + 0.4, x1 - 0.25, y1 - 1.1), "steam")
        elif n == 6:
            fridge(Art(c, (x + 0.55, y), 0.46), freezer="open")
            person(c, "grandfather", (x - 0.78, y), 0.36, right=(1.6, 4.4), look=(1, 0.5))
        elif n == 7:
            pool(Art(c, (x + 0.75, y + 0.5), 0.62), rim(1.0))
            person(c, "mai", (x - 0.12, y), 0.38, left=(-1.05, 2.5), look=(1, 0))
            person(c, "grandfather", (x - 1.0, y), 0.34, right=(1.05, 2.1), look=(1, -0.5))
        else:
            p = person(c, "mai", (x, y), 0.5, left=(-0.75, 2.6), right=(0.75, 2.6), look=(0, -1))
            p.shape(box(-0.85, 1.35, 0.85, 2.75, 0.1), "#F6C93C", "#8A6410", 1.3)
            for u in (1.6, 2.35):
                p.stroke([(-0.82, u), (0.82, u)], "#FFFFFF", 3.0, soft=False)
            for u in (-0.8, 0.8):
                p.dot((u, 2.62), 0.27, "#F4CFA6", INK, 1.1)
        number(c, (x0 + 0.5, y1 - 0.5), n)
        (tick if n in good else cross)(Art(c, (x1 - 0.5, y1 - 0.5), 0.6))
