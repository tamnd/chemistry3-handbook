"""F3, Chapter 4, fig:tru-targets-without-the-middle. The holes of the four scales on sheets of white paper."""

from _f3_04 import holes

from chb.figlib import FULL, figure

# The sheets lie in a mixed order and are cut out anew: (x, y) is the place of the true value on the sheet, so that
# neither the order nor the edge of a sheet gives the answer away.
SHEETS = {"C": (0.3, 0.2), "B": (-2.4, -0.3), "D": (-1.7, 0.1), "A": (0.5, 0.6)}


@figure("f3-04-targets-without-the-middle", size=(FULL, 1.45), kind="drawing",
        alt="Four white sheets with five holes each and no rings. On sheets 1 and 3 the holes lie far apart. On sheets 2 and "
            "4 they lie close together. Nothing on a sheet shows where the centre of the target was.")
def targets_without_the_middle(c):
    for i, (name, (x, y)) in enumerate(SHEETS.items()):
        m = i * 9.6
        c.path([(m - 4, -3.4), (m + 4, -3.4), (m + 4, 3.4), (m - 4, 3.4)], closed=True, color="muted", width=0.8,
               fill="white")
        holes(c, name, m + x, y, 1.0)
        c.text((m, -4.3), f"sheet {i + 1}")
