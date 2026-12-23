"""E1, Chapter 7, fig:bak-warm-the-dough. The rise of the model dough after one, two and three hours against the temperature."""

from _e1_07 import page, ph, rise

from chb.figlib import WIDE, figure

H = 3.0
AT = [5 + 45 * i / 180 for i in range(181)]
LINES = ((3, "#0F172A"), (2, "#B45309"), (1, "#1D4ED8"))
assert rise(3, 5) < 0.2 and round(rise(3, 40), 1) == 8.5


@figure("e1-07-warm-the-dough", size=(WIDE, H), kind="graph",
        alt="A graph of the rise against the temperature from 5 to 50 degrees, with one hill for each time: one, two and three hours. All three hills are highest at 40 "
            "degrees. At 5 degrees nothing has risen, and to the right of 40 degrees the curves fall.")
def warm_the_dough(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 50), (0, 9), box=(0.9, 1.0, 8.6, 6.6))
    f.axes("", "", xticks=(0, 10, 20, 30, 40, 50), yticks=(0, 2, 4, 6, 8), over=(0.2, 0.25))
    c.text((0.9, 7.2), "rise of the dough (cm)", pos="right", gap=2)
    c.text((8.7, 0.35), "temperature (°C)", pos="left", gap=0)
    for h, colour in LINES:
        c.path([tuple(p) for p in f.pts(AT, [rise(h, t) for t in AT])], color=colour, width=1.6)
        c.text(f(50, rise(h, 50)), f"{h} hours" if h > 1 else "1 hour", pos="right", gap=4, color=colour)
    c.segment(f(40, 0), f(40, rise(3, 40)), color="muted", width=0.6, dash="dashed")
