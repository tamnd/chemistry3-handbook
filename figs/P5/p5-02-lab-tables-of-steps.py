"""P5, Chapter 2, fig:jmp-lab-table. The sheet of the lab with ten strips: the three states and two empty columns."""

from _p5_02 import FULL, box, figure, page, says
from chb.figlib.table import Table

H = 2.95
HEAD = ["$x$", r"$\psi_1$", r"$\psi_2$", r"$\psi_3$", r"$\psi_1\cdot x\cdot\psi_2$", r"$\psi_1\cdot x\cdot\psi_3$"]


def two(v):
    v = round(v, 2) + 0.0
    return f"{v:.2f}".replace("-", "−")


@figure("p5-02-lab-tables-of-steps", size=(FULL, H), kind="drawing",
        alt="A table with ten rows for the places 0.05 to 0.95. The columns give the heights of the states 1, 2 and 3 with two digits. The last two columns, the products for 1 to 2 and for 1 to 3, are filled in for the first two rows only: 0.005 and 0.007, 0.109 and 0.134.")
def draw(c):
    page(c, FULL, H)
    rows = []
    for k in range(10):
        x = 0.05 + 0.1 * k
        a, b, d = (round(box(n, x), 2) for n in (1, 2, 3))
        rows.append([f"{x:.2f}", two(a), two(b), two(d), *((f"{a * x * b:.3f}", f"{a * x * d:.3f}") if k < 2 else ("", ""))])
    assert rows[0][4:] == ["0.005", "0.007"] and rows[1][4:] == ["0.109", "0.134"], rows[:2]
    Table(c, rows, head=HEAD, widths=[1.7, 1.8, 1.8, 1.8, 3.0, 3.0], height=0.58, at=(0.15, 7.25))
    for k in range(1, 10):
        c.segment((0.15, 6.67 - 0.58 * k), (13.25, 6.67 - 0.58 * k), color="light", width=0.6)
    for x in (7.25, 10.25):
        c.segment((x, 7.25), (x, 0.87), color="light", width=0.8)
    says(c, 13.3, 0.4, "calculated: the states, and two rows. The others are yours.")
