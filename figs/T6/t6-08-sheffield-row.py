"""T6, Chapter 8, Section 2. The three probes behind the three vessels in a row, Sheffield."""

from _t6 import GREY, LINE, TANK, page, plot, says, tint, words
from _t6_08 import FULL, READINGS, ROW, figure, salt, same

H = 3.2
SHADES = (TANK, "#0F6868", "#6D28D9")
for _n, _m, _k in (("row-1", 264, 1.8), ("row-2", 563, 3.5), ("row-3", 885, 6.4)):
    same(ROW[_n][1]["mean"], _m, 0)
    same(ROW[_n][1]["n"], _k, 1)


@figure("t6-08-sheffield-row", size=(FULL, H), kind="graph",
        alt="Three measured curves of salt against time. Behind the first vessel a hill at once, with its mean at 264 seconds. Behind the second a lower and wider hill with the mean at 563 seconds. Behind the third a still lower one with the mean at 885 seconds. Above the graph three small tanks in a row with a probe behind each.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.75, 12.6, 5.7), (0, 2000), (0, 6.8), (0, 500, 1000, 1500, 2000), (0, 2, 4, 6), "time in s", "salt in g/L")
    for k, (name, colour) in enumerate(zip(("row-1", "row-2", "row-3"), SHADES, strict=True)):
        rows = [(t, v) for t, v in salt(name, READINGS[name][0][1]) if t <= 2000]
        c.path([at(t, v) for t, v in rows], color=colour, width=2.0)
        m, s = ROW[name][1]["mean"], ROW[name][1]["spread"] ** 0.5 * ROW[name][1]["mean"]
        top = max(v for t, v in rows)
        tt = next(t for t, v in rows if v == top)
        dx, dy = ((0.45, -0.1), (0.5, 0.3), (0.5, 0.3))[k]
        words(c, at(tt, top)[0] + dx, at(tt, top)[1] + dy, f"behind {k + 1}: mean {m:.0f} s, $\\sigma$ = {s:.0f} s", pos="right", colour=colour)
        x = 7.3 + 1.75 * k
        c.path([(x, 7.45), (x, 6.8), (x + 0.8, 6.8), (x + 0.8, 7.45)], color=colour, width=1.8, fill=tint(colour, 0.8))
        c.segment((x + 0.4, 7.7), (x + 0.4, 6.97), color="ink", width=1.1)
        c.segment((x + 0.22, 6.97), (x + 0.58, 6.97), color="ink", width=1.8)
        c.arrow((x + 0.85, 7.2), (x + 1.7, 7.2), color=LINE, width=1.1)
        c.circle((x + 1.22, 7.2), 0.1, fill=colour, color=colour, width=0.6)
        words(c, x + 1.22, 6.8, str(k + 1), colour=colour)
    c.arrow((6.4, 7.2), (7.22, 7.2), color=LINE, width=1.1)
    words(c, 6.3, 7.2, "salt goes in", pos="left", colour=GREY)
    says(c, 13.3, 0.3, "measured, one pulse; the first reading of each probe is taken as clear water")
