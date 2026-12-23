"""E1, Chapter 7, fig:bak-dough-against-time. The rise of the model dough at three temperatures."""

from _e1_07 import page, ph, rise

from chb.figlib import WIDE, figure

H = 3.0
HOURS = [i / 40 for i in range(121)]
LINES = ((40, "#BE123C"), (30, "#B45309"), (20, "#1D4ED8"))
assert [round(rise(1, t), 1) for t, _ in LINES] == [5.0, 4.0, 2.0] and round(rise(2.1, 20), 1) == 4.0


@figure("e1-07-dough-against-time", size=(WIDE, H), kind="graph",
        alt="A graph of the rise in centimetres against the time in hours, with three curves. After one hour the dough at 40 degrees has risen by 5 cm, the one at 30 "
            "degrees by 4 cm and the one at 20 degrees by 2 cm. The cool dough reaches 4 cm after a bit more than two hours.")
def dough_against_time(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 3), (0, 9), box=(0.9, 1.0, 8.9, 6.6))
    f.axes("", "", xticks=(0, 1, 2, 3), yticks=(0, 2, 4, 6, 8), over=(0.2, 0.25))
    c.text((0.9, 7.2), "rise of the dough (cm)", pos="right", gap=2)
    c.text((8.9, 0.35), "time (h)", pos="left", gap=0)
    c.path([tuple(f(0, 4)), tuple(f(2.1, 4))], color="muted", width=0.6, dash="dashed")
    for t, colour in LINES:
        c.path([tuple(p) for p in f.pts(HOURS, [rise(h, t) for h in HOURS])], color=colour, width=1.6)
        c.text(f(3, rise(3, t)), f"{t} °C", pos="right", gap=4, color=colour)
        c.point(f(1, rise(1, t)), color=colour, r=2.2)
        c.text(f(1, rise(1, t)), f"{rise(1, t):.0f} cm", pos="above left" if t == 40 else "below right", gap=3, color=colour)
