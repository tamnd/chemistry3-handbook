"""P4, Chapter 5, fig:war-check-ten-degrees. Three reactions that are equally fast at 25 °C: 40, 80 and 120 kJ/mol."""

from _p4_05 import INK, LINE, READY, USED, WIDE, factor, frame, page, text

from chb.figlib import figure

H = 2.7
assert [round(factor(e, 25, 35), 1) for e in (40, 80, 120)] == [1.7, 2.8, 4.8]


@figure("p4-05-check-ten-degrees", size=(WIDE, H), kind="graph",
        alt="Three curves of the constant, divided by its value at 25 degrees, against the temperature from 10 to 40 degrees. All go through 1 at 25 degrees. At 35 "
            "degrees curve A stands at 4.8, curve B at 2.8 and curve C at 1.7.")
def three(c):
    page(c, WIDE, H)
    f = frame(c, (10, 40), (0, 6), (0.9, 0.95, 8.8, 6.0))
    f.axes("t", r"k/k_{25}", r"^\circ\mathrm{C}", "", xticks=(10, 15, 20, 25, 30, 35, 40), yticks=(0, 1, 2, 3, 4, 5, 6), over=0.25)
    for e, name, col, end in ((120, "A", READY, 36.4), (80, "B", LINE, 40), (40, "C", USED, 40)):
        f.curve(lambda t, e=e: factor(e, 25, t), 10, end, color=col, width=1.4)
        text(c, *f(end, factor(e, 25, end)), name, col, "right", gap=4)
    c.circle(f(25, 1), 0.09, n=30, color=INK, fill="white", width=1.1)
