"""E1, Chapter 7, fig:bak-lab-dough-table. An empty sheet of squares for the reader's own curves, with two pale lines of the model."""

from _e1_07 import page, ph, rise

from chb.figlib import BACK, WIDE, figure

H = 3.0
HOURS = [i / 40 for i in range(61)]
assert round(rise(1.5, 20), 1) == 2.9 and round(rise(1.5, 30), 1) == 5.5


@figure("e1-07-lab-dough-table", size=(WIDE, H), kind="graph",
        alt="A sheet of squares with the time from 0 to 90 minutes and the rise from 0 to 8 cm. It is empty but for two pale grey lines of the model, one for 20 and one for "
            "30 degrees.")
def lab_dough_table(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 90), (0, 8), box=(0.9, 1.0, 8.9, 6.6))
    for x in range(0, 91, 5):
        c.segment(f(x, 0), f(x, 8), color="#D4D4D8", width=0.7 if x % 15 == 0 else 0.3, layer=BACK)
    for y in range(17):
        c.segment(f(0, y / 2), f(90, y / 2), color="#D4D4D8", width=0.7 if y % 2 == 0 else 0.3, layer=BACK)
    f.axes("", "", xticks=(0, 15, 30, 45, 60, 75, 90), yticks=(0, 2, 4, 6, 8), over=(0.2, 0.25))
    c.text((0.9, 7.2), "rise (cm)", pos="right", gap=2)
    c.text((8.9, 0.35), "time (min)", pos="left", gap=0)
    for t in (20, 30):
        c.path([tuple(p) for p in f.pts([60 * h for h in HOURS], [rise(h, t) for h in HOURS])], color="#A1A1AA", width=1.0)
        c.text(f(90, rise(1.5, t)), f"model {t} °C", pos="right", gap=4, color="mutedtext")
