"""E1, Chapter 7, fig:bak-yeast-by-warmth. The speed of yeast against the temperature: a curve through three cardinal temperatures."""

from _e1_07 import BEST, COLD, END, page, ph, speed

from chb.figlib import BACK, WIDE, figure, tint

H = 2.9
AT = [COLD + (END - COLD) * i / 200 for i in range(201)]
assert round(speed(30), 2) == 0.76 and round(speed(20), 2) == 0.36 and max(AT, key=speed) - BEST < 0.3


@figure("e1-07-yeast-by-warmth", size=(WIDE, H), kind="graph",
        alt="A graph of the speed of yeast against the temperature. It is zero below 3 degrees, climbs to 36 percent at 20 and 76 percent at 30 degrees, is highest at 40 "
            "degrees and falls steeply to zero at 52 degrees.")
def yeast_by_warmth(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 70), (0, 1.0), box=(0.9, 1.0, 10.0, 6.0))
    f.axes("", "", xticks=(0, 10, 20, 30, 40, 50, 60, 70), yticks=(0, 0.5, 1.0), yticklabels=("0", r"50\,\%", r"100\,\%"), over=(0.2, 0.35))
    c.text((0.9, 6.85), "speed", pos="right", gap=2)
    c.text((10.0, 0.35), "temperature (°C)", pos="left", gap=0)
    c.path([tuple(f(50, 0)), tuple(f(70, 0)), tuple(f(70, 1)), tuple(f(50, 1))], closed=True, color=None, fill=tint("#BE123C", 0.9), layer=BACK)
    c.path([tuple(p) for p in f.pts(AT, [speed(t) for t in AT])], color="ink", width=1.8)
    c.text(f(60, 0.55), "the cells", color="#BE123C")
    c.text(f(60, 0.45), "die", color="#BE123C")
    for t in (20, 30):
        c.point(f(t, speed(t)), r=2.0)
        c.text(f(t, speed(t)), f"{100 * speed(t):.0f} \\%", pos="above left", gap=3)
    c.point(f(BEST, 1), r=2.0)
    c.text(f(BEST, 1), "fastest", pos="above", gap=4)
    c.text(f(5, 0.09), "at rest", color="mutedtext")
