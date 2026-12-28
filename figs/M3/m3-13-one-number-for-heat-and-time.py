"""M3, Chapter 13. The lives of 23 bars of a nickel alloy at three temperatures, first against the time, then against one number."""

from _m3 import CERAMIC, CRACK, PULL, dot, line, page, plot, says, tint, words
from _m3_13 import logs, program

from chb.figlib import FULL, figure


@figure("m3-13-one-number-for-heat-and-time", size=(FULL, 3.4), kind="graph",
        alt="Two graphs side by side with the stress in megapascals upwards. Left, against the hours until the bar breaks on a "
            "scale with powers of ten, the bars lie on three separate curves: 650 degrees Celsius on top, 700 in the middle, 750 "
            "below. Right, against the number of Larson and Miller in thousands from 20 to 26, the same 23 bars lie close to one "
            "falling curve.")
def views(c):
    page(c, FULL, 3.4)
    r = program().rupture()
    assert len(r) == 23
    col = {650: PULL, 700: CERAMIC, 750: CRACK}
    at = logs(c, (1.5, 1.7, 6.6, 7.1), (100, 1e5), (0, 500), ((2, "100"), (3, "1000"), (4, "10,000"), (5, "")), (0, 100, 200, 300, 400, 500), "hours until it breaks", "stress in MPa", log=False)
    to = plot(c, (8.0, 1.7, 13.0, 7.1), (20, 26), (0, 500), range(20, 26, 1), (0, 100, 200, 300, 400, 500), "the number $P$, in thousands", "stress in MPa", grid=True)
    for T in col:
        pts = [(h, s) for k, s, h in r if round(k - 273.15) == T]
        line(c, at, pts, colour=tint(col[T], 0.4), width=1.2)
        for h, s in pts:
            dot(c, *at(h, s), colour=col[T], r=0.09)
            dot(c, *to(program().larson(T + 273.15, h) / 1000, s), colour=col[T], r=0.09)
    for T, h, s in ((650, 5200, 380), (700, 3000, 285), (750, 260, 120)):
        words(c, *at(h, s), f"{T} °C", colour=col[T])
    says(c, 13.2, 0.25, "measured")
