"""P4, Chapter 3, fig:hon-lab-table-1921. The three columns of run 26: read, computed, and computed from the end."""

from _p4_03 import END, FORMED, FORWARD, FULL, GONE26, HIDDEN, P26, START, T26, USED, dots, frame, page

from chb.figlib import figure


@figure("p4-03-lab-table-1921", size=(FULL, 2.6), kind="graph",
        alt="Pressures against the time for run 26. The upper dots, the pressure P in the bulb, rise from 425 to 664 mmHg towards a dashed line at 673.7. "
            "The lower dots, the reacted part x, rise from 73 to 320 mmHg towards a dashed line at 331.3.")
def table(c):
    page(c, FULL, 2.6)
    f = frame(c, (0, 40), (0, 720), (1.15, 0.95, 8.3, 5.9))
    f.axes("t", "", "min", "", xticks=(0, 10, 20, 30, 40), yticks=(0, 200, 400, 600), over=0.2)
    c.text((1.35, 6.25), "mmHg", pos="right", gap=0)
    for y, colour in ((END, FORMED), (START, HIDDEN)):
        c.segment(f(0, y), f(40, y), color=colour, width=0.9, dash="dashed")
    dots(c, f, T26, P26, color=FORMED)
    dots(c, f, T26, GONE26, color=USED)
    for y, a, b, colour in ((END, "P at the end, 673.7", "read on the gauge", FORMED), (START, "x at the end, 331.3", "computed, with the pairs", HIDDEN)):
        c.text((f(40, 0)[0] + 0.35, f(0, y)[1] + 0.1), a, pos="right", gap=0, color=colour)
        c.text((f(40, 0)[0] + 0.35, f(0, y)[1] - 0.35), b, pos="right", gap=0, color="muted")
    c.label(f(14, 520), "P", pos="center", color=FORMED)
    c.label(f(14, 175), "x", pos="center", color=USED)
    c.text((f(40, 0)[0] + 0.35, f(0, 205)[1]), "a curve drawn by hand", pos="right", gap=0, color=FORWARD)
    c.text((f(40, 0)[0] + 0.35, f(0, 205)[1] - 0.45), "gave the values of P", pos="right", gap=0, color=FORWARD)
