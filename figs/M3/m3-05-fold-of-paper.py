"""M3, Chapter 5, fig:idx-fold. How much stiffer a strip becomes when it is folded into waves, against the height of the wave: (h/t) squared, t = 0.1 mm. A model."""

from _propmap import FULL, LOAD, MARK, figure, note, page, paper, say


@figure("m3-05-fold-of-paper", size=(FULL, 3.2), kind="graph",
        alt="The factor by which a strip gets stiffer against the height of its waves, both with powers of ten. The line has the slope 2. A wave of 1 millimetre gives 100 times, 3 millimetres 900 times, 10 millimetres 10 000 times. Beside each point a small wave of its height.")
def fold(c):
    page(c, FULL, 3.2)
    at = paper(c, (1.9, 1.3, 12.4, 7.0), (0.5, 20), (20, 50000), "height of the wave in mm", "times as stiff as the flat strip")
    c.path([at(h, (h / 0.1) ** 2) for h in (0.5, 20)], color=LOAD, width=1.8)
    for h, dx, dy in ((1, 1.0, -0.7), (3, 0.55, -1.25), (10, -0.5, -1.9)):
        x, y = at(h, (h / 0.1) ** 2)
        c.circle((x, y), 0.1, color="white", width=0.5, fill=LOAD, layer=MARK)
        w, up = min(0.13 * h**0.5 + 0.05, 0.27), 0.065 * h
        c.path([(x + dx + k * w, y + dy + (up if k % 2 else -up)) for k in range(9)], color="ink", width=1.4)
        say(c, x - 0.15, y + 0.3, f"{(h / 0.1) ** 2:,.0f}" if h == 10 else f"{(h / 0.1) ** 2:.0f}", pos="left", color=LOAD)
    note(c, 13.3, 0.3, "model")
