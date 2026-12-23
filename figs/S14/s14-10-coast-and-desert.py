"""S14, Chapter 10, fig:ice-coast-and-desert. A normal 15 July, hour by hour, at the sea and in the desert."""

from _s14 import page
from _s14_10 import HOT, WET, rows

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

HOUR, SEA, DRY = rows("S14/day-and-night/extract/hours.csv", ("hour", "san_diego_C", "imperial_C"))
assert (min(SEA), max(SEA), min(DRY), max(DRY)) == (19.3, 23.0, 26.7, 41.2) and len(HOUR) == 24


@figure("s14-10-coast-and-desert", size=(FULL, 3.1), kind="graph",
        alt="Two curves of the temperature over one day. San Diego at the sea stays between 19.3 and 23.0 °C and is nearly flat. Imperial in the desert falls to 26.7 °C at 5 o'clock and "
            "climbs to 41.2 °C in the afternoon.")
def day(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (0, 24), (15, 45), box=(1.6, 1.3, 12.9, 7.4))
    for t in range(15, 46, 5):
        c.segment(f(0, t), f(24, t), color="light", width=0.8)
        c.text(f(0, t), f"{t} °C", pos="left", size="small")
    for h in range(0, 25, 3):
        c.segment(f(h, 15), f(h, 15.5), width=0.9)
        c.text((f(h, 0)[0], 0.98), str(h), size="small")
    c.path([f(0, 45), f(0, 15), f(24, 15)], width=1.0)
    for ys, colour, words, x, y, square in ((DRY, HOT, "Imperial, in the desert", 1.2, 36.2, True), (SEA, WET, "San Diego, at the sea", 8.2, 17.4, False)):
        c.path([f(h, t) for h, t in zip(HOUR, ys, strict=True)], color=colour, width=1.6)
        for h, t in zip(HOUR, ys, strict=True):
            p, r = f(h, t), 0.075
            if square:
                c.polygon([(p[0] - r, p[1] - r), (p[0] + r, p[1] - r), (p[0] + r, p[1] + r), (p[0] - r, p[1] + r)], color=colour, fill=colour, width=0.3)
            else:
                c.circle(p, r, color=colour, fill="white", width=1.2)
        c.text(f(x, y), words, pos="right", gap=0, size="small", color=colour, halo=True)
    for h, t, up in ((15, 41.2, 0.36), (5, 26.7, -0.38), (13, 23.0, 0.36), (4, 19.3, -0.38)):
        p = f(h, t)
        c.text((p[0], p[1] + up), f"{t:.1f}", size="small", halo=True)
    c.text((7.25, 0.4), "hour of the day", size="small")
