"""S14, Chapter 9, fig:gec-lab-curves. Empty axes for the readings of the home lab."""

from _s14 import MARK, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

HIGH, LOW = 22, 6


@figure("s14-09-lab-two-curves", size=(FULL, 3.0), kind="graph",
        alt="Empty axes with a grid. Time from 0 to 10 minutes, temperature from 6 to 22 °C. A dashed line at 20 °C is the room. A key says: a dot for water, a cross for "
            "alcohol. There are no readings.")
def curves(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0, 10), (LOW, HIGH), box=(1.7, 1.2, 12.9, 6.7))
    for m in range(11):
        c.segment(f(m, LOW), f(m, HIGH), color="light", width=0.6)
        c.text((f(m, LOW)[0], 0.88), str(m), size="small")
    for t in range(LOW, HIGH + 1):
        c.segment(f(0, t), f(10, t), color="light", width=0.6 if t % 2 else 1.0)
        if t % 2 == 0:
            c.text(f(0, t), f"{t} °C", pos="left", size="small")
    c.path([f(0, HIGH), f(0, LOW), f(10, LOW)], width=1.0)
    c.segment(f(0, 20), f(10, 20), color=MARK, width=1.4, dash="dashed")
    c.text(f(9.95, 20.55), "the room", pos="left", gap=0, size="small", color=MARK)
    c.text((7.3, 0.35), "minutes after the cloth gets wet", size="small")
    c.circle((4.6, 7.1), 0.1, color=MARK, fill=MARK, width=0.4)
    c.text((4.85, 7.1), "water", pos="right", gap=0, size="small")
    for s in (1, -1):
        c.segment((7.4, 7.1 - 0.1 * s), (7.6, 7.1 + 0.1 * s), color="#B45309", width=1.6)
    c.text((7.8, 7.1), "alcohol", pos="right", gap=0, size="small")
