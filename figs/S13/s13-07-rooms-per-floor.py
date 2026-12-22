"""S13, Chapter 7, fig:roo-rooms-per-floor. How many rooms the first three shells have: bars that are built from rooms."""

from _s13 import page
from _s13_07 import ROOMS, room

from chb.figlib import FULL, figure


@figure("s13-07-rooms-per-floor", size=(FULL, 2.75), kind="graph",
        alt="Three bars that are built from boxes, one box for each room. Shell 1 has 1 room, s. Shell 2 has 4 rooms, 1 s and 3 p. Shell 3 has 9 rooms, 1 s, "
            "3 p and 5 d. The places are 2, 8 and 18.")
def bars(c):
    page(c, FULL, 2.75)
    u, x0, y0 = 0.55, 1.5, 1.0
    c.segment((x0, y0), (13.0, y0), color="ink", width=0.8)
    c.segment((x0, y0), (x0, y0 + 9.4 * u), color="ink", width=0.8)
    for v in (0, 3, 6, 9):
        c.segment((x0 - 0.1, y0 + v * u), (x0, y0 + v * u), color="ink", width=0.7)
        c.label((x0 - 0.1, y0 + v * u), str(v), pos="left", size="footnotesize", tick=True)
    c.text((x0 - 1.4, y0 + 9.9 * u), "rooms", pos="right")
    for n in (1, 2, 3):
        x, k = 2.6 + 3.6 * (n - 1), 0
        for kind in "spd"[:n]:
            start = k
            for _ in range(ROOMS[kind]):
                room(c, x, y0 + k * u, "ud", u, kind)
                k += 1
            c.label((x, y0 + (start + k) / 2 * u), rf"{n}\mathrm{{{kind}}}", pos="left", size="footnotesize", gap=4)
        assert k == n * n
        c.text((x + u + 0.15, y0 + k * u - 0.22 + (0.42 if k == 1 else 0)), "1 room" if k == 1 else f"{k} rooms", pos="right")
        c.text((x + u + 0.15, y0 + k * u - 0.7 + (0.42 if k == 1 else 0)), rf"\textbf{{{2 * k} places}}", pos="right")
        c.text((x + u / 2, y0 - 0.38), f"shell {n}", pos="center")
