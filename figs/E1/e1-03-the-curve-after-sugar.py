"""E1, Chapter 3, fig:tee-curve. The pH in the film after one minute with sugar water: three points of a study and our line."""

from _e1 import tint
from _e1_03 import ACID, STRUT, film_ph

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

SEEN = ((0, 7.0), (7, 5.1), (12, 5.5))                      # mankar2024
assert all(abs(film_ph(t) - v) < 0.05 for t, v in SEEN) and film_ph(30) < 6.6


@figure("e1-03-the-curve-after-sugar", size=(FULL, 2.45), kind="graph",
        alt="A curve of pH against minutes. It falls from 7.0 to 5.1 within 7 minutes, is back at 5.5 after 12 minutes, and rises slowly to 6.5 at half an hour and 6.8 at one "
            "hour. The part below 5.5 is grey.")
def curve(c):
    f = ph.Frame(c, (0, 60), (4.8, 7.3), box=(0, 0, 12.2, 4.6))
    c.path([f(0, 4.8), f(60, 4.8), f(60, 5.5), f(0, 5.5)], closed=True, color=None, fill=tint("#6B7280", 0.8), layer=BACK)
    f.axes(None, None, xticks=[0, 10, 20, 30, 40, 50, 60], yticks=[5.0, 5.5, 6.0, 6.5, 7.0])
    c.path([f(t / 4, film_ph(t / 4)) for t in range(0, 241)], color=ACID, width=1.8)
    c.points([f(*p) for p in SEEN], color=ACID, r=3.4)
    c.text(f(1.2, 7.0), STRUT + "start: 7.0", pos="right", gap=4)
    c.text(f(8.2, 4.98), STRUT + "after 7 minutes: 5.1", pos="right", gap=3)
    c.text(f(12.6, 5.62), STRUT + "after 12 minutes: 5.5", pos="right", gap=6)
    c.text(f(59, 5.2), STRUT + "here a tooth usually loses mineral", pos="left", gap=0)
    c.text((6.1, -0.95), STRUT + "minutes after the sugar")
    c.text((0.1, 4.95), STRUT + "pH in the film", pos="right", gap=0)
    c.view(-0.95, 12.5, -1.2, 5.2)
