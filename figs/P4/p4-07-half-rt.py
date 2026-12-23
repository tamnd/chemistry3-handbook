"""P4, Chapter 7, fig:hit-half-rt. How much the slope is larger than the threshold in the model."""

from _p4_07 import INK, MODEL, ROOM, WIDE, frame, label, page, rt

from chb.figlib import figure

H = 2.55


@figure("p4-07-half-rt", size=(WIDE, H), kind="graph",
        alt="A straight line from zero. The slope is larger than the threshold by 1.2 kJ/mol at 298 K and by 4.2 kJ/mol at 1000 K.")
def half_rt(c):
    page(c, WIDE, H)
    f = frame(c, (0, 1100), (0, 5), (1.45, 1.0, 9.9, 5.6))
    f.axes("T", r"E_\mathrm{a}-E_0", r"\mathrm{K}", r"\mathrm{kJ/mol}", xticks=(0, 200, 400, 600, 800, 1000), yticks=(0, 1, 2, 3, 4), over=0.25)
    f.curve(lambda t: rt(t) / 2, 0, 1090, color=MODEL, width=1.8)
    for t, word in ((ROOM, "a room, 1.2 kJ/mol"), (700, "2.9 kJ/mol"), (1000, "4.2 kJ/mol")):
        assert f"{rt(t) / 2:.1f}" in word
        c.point(f(t, rt(t) / 2), color=MODEL, r=2.4)
        q = f(t, rt(t) / 2)
        label(c, q[0], q[1] - 0.2, word, INK, gap=6)
    label(c, *f(330, 3.9), r"$\frac{1}{2}RT$", MODEL, size="")
