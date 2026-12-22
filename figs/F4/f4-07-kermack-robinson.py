"""F4, Chapter 7, fig:arr-kermack. Formula V of Kermack and Robinson, 1922, page 433, drawn again: 4, 2, 4, 2, 4 electrons."""

from _f4_arrows import PT, bent
from _f4_tags import page

from chb.figlib import FULL, figure, molecules

H = 1.55
GROUPS = [2, 1, 1, 1, 1, 2]
SHARED = [4, 2, 4, 2, 4]


@figure("f4-07-kermack-robinson", size=(FULL, H), aspect="auto", kind="structure",
        alt="A chain of six carbon atoms with dots for the shared electrons: 4, 2, 4, 2 and 4. Curved arrows lead from the first "
            "group of 4 to the 2 beside it and from the second group of 4 to the next 2. A small arrow leads from a plus sign to the "
            "left end, and another one from the right end to a minus sign.")
def kermack_robinson(c):
    page(c, FULL, H)
    after = [n - (1 if n == 4 else -1) for n in SHARED]
    assert after == [3] * 5 and sum(after) + 1 == sum(SHARED) == 16
    y, x0, step = 2.35, 2.0, 1.85
    for i, h in enumerate(GROUPS):
        molecules._letters(c, (x0 + step * i, y), "C", h, "right", color="ink")
    marks = []
    for i, n in enumerate(SHARED):
        x = x0 + step * (i + 0.5) + 0.12
        marks.append(x)
        for k in range(n):
            c.point((x, y + 3.6 * PT * (k - (n - 1) / 2)), color="ink", r=1.0)
        c.text((x, y + 0.75), str(n), color="muted")
    for a, b in ((marks[0], marks[1]), (marks[2], marks[3])):
        bent(c, (a, y - 0.42), (b - 0.05, y - 0.42), -0.42, "accent", width=1.1)
    end = x0 + step * 5
    c.path([(x0 - 0.62, y - 0.32), (x0 - 0.3, y - 0.05)], color="accent", width=1.1, arrow="->")
    c.path([(end + 0.0, y + 0.3), (end + 0.42, y + 0.52)], color="accent", width=1.1, arrow="->")
    c.label((x0 - 0.8, y - 0.1), "+", pos="center")
    c.label((end + 0.72, y + 0.55), "-", pos="center")
    c.text((x0 + step * 2.5 + 0.1, 0.45), "each arrow of 1922 moves one electron: then each gap holds 3", color="muted")
