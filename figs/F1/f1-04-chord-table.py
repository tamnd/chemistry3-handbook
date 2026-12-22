"""F1, Chapter 4, fig:slo-chord-table. The slope of the square between 3 and 3 plus a step, for smaller and smaller steps."""

from chb.figlib import WIDE, figure, table

ROWS = []
for step, digits in ((1.0, 0), (0.1, 1), (0.01, 2), (0.001, 3)):
    x = 3 + step
    ROWS.append((f"{step:g}", f"{x:.{digits}f}", f"{x * x:.{2 * digits}f}", f"{(x * x - 9) / step:.{digits}f}"))
assert [r[3] for r in ROWS] == ["7", "6.1", "6.01", "6.001"] and ROWS[1][2] == "9.61" and ROWS[2][2] == "9.0601"


@figure("f1-04-chord-table", size=(WIDE, 1.35), kind="drawing",
        alt="A table of four steps from the side 3 cm. For the step 1 the mean slope is 7, for 0.1 it is 6.1, for 0.01 it is "
            "6.01 and for 0.001 it is 6.001 cm.")
def chord_table(c):
    t = table.Table(c, ROWS, head=("step (cm)", "new side (cm)", "area (cm$^2$)", "slope (cm)"), least=2.3, height=0.52)
    t.tint(col=3)
