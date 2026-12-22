"""F3, Chapter 9, fig:fit-read-back-trumpet. The uncertainty of the read-back against its place in the range."""

import math

from _f3_09 import FRACTION, LINE, ORDER, READ, REST, SO2, frame, near

from chb.figlib import WIDE, figure


def u_back(x, m):
    """u(x0) for m readings of the unknown, each as good as a point of the line; m = None leaves the reading out."""
    return SO2.u / SO2.b * math.sqrt((1 / m if m else 0) + 1 / 5 + (x - SO2.xm) ** 2 / SO2.sxx)


assert near(u_back(SO2.xm, None), 0.0159, 4) and near(u_back(40, None), 0.0272, 4) and near(u_back(30, None), 0.0469, 4)
assert near(u_back(SO2.xm, 1), 0.0390, 4) and near(u_back(40, 1), 0.0448, 4) and near(u_back(30, 1), 0.0589, 4)


@figure("f3-09-read-back-trumpet", size=(WIDE, 2.5), kind="graph",
        alt="The uncertainty of x against x, two curves that are lowest at 50, the mean of the standards. For the line without the "
            "reading: 0.016 at 50, 0.027 at 40 and 60, 0.047 at 30 and 70. With one reading: 0.039, 0.045 and 0.059. "
            "The five standards stand between 40 and 60.")
def trumpet(c):
    f = frame(c, (28, 72), (0, 0.07), (0, 0, 9.0, 4.8), x="x", y="u(x_0)", xunit="µmol/mol", xticks=(30, 40, 50, 60, 70),
              yticks=(0, 0.02, 0.04, 0.06))
    xs = [30 + 0.5 * k for k in range(81)]
    c.path([f(x, u_back(x, 1)) for x in xs], color=REST, width=1.3)
    c.path([f(x, u_back(x, None)) for x in xs], color=LINE, width=1.3)
    for k in ORDER:
        c.point(f(FRACTION[k], 0.003), color=READ, r=2.4)
    c.text(f(50, 0.047), "the line and one reading", pos="above", color=REST, gap=2)
    c.text(f(50, 0.0175), "the line only", pos="above", color=LINE, gap=5)
    c.text(f(50, 0.006), "the standards", pos="above", color=READ, gap=1, size="footnotesize")
