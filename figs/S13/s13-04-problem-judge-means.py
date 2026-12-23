"""S13, Chapter 4, fig:iso-problem-judge-means. A problem: which of the marks can be the mean of boron?"""

from _s13 import page
from _s13_04 import HEAVY, ISO, LIGHT, atom, mean

from chb.figlib import FULL, figure

M1, M2 = (m for _, m, _ in ISO["B"])
MARKS = (("A", 9.9), ("B", 10.2), ("C", 10.5), ("D", 10.81))
assert MARKS[0][1] < M1 < MARKS[1][1] < (M1 + M2) / 2 < MARKS[3][1] < M2 and f"{mean('B'):.2f}" == "10.81"


@figure("s13-04-problem-judge-means", size=(FULL, 1.6), kind="graph",
        alt="A line of masses from 9.8 to 11.2 u with boron-10 at 10.01, 20 percent, and boron-11 at 11.01, 80 percent. Four marks stand under the line: A at "
            "9.9, B at 10.2, C at 10.5 and D at 10.81.")
def marks(c):
    page(c, FULL, 1.6)

    def x(m):
        return 0.8 + 8.4 * (m - 9.8)

    y = 1.9
    c.segment((x(9.8), y), (x(11.2), y), color="ink", width=1.0)
    for m, ink, a, share in ((M1, LIGHT, 10, "20 percent"), (M2, HEAVY, 11, "80 percent")):
        atom(c, x(m), y + 0.5, 0.33, ink, a)
        c.segment((x(m), y), (x(m), y + 0.17), color=ink, width=1.2)
        c.text((x(m), y + 1.2), share, pos="center", color=ink)
    for name, m in MARKS:
        c.arrow((x(m), y - 0.75), (x(m), y - 0.05), color="ink", width=1.1)
        c.text((x(m), y - 1.05), name, pos="center")
