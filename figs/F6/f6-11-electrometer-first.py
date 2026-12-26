"""F6, Chapter 11, fig:irb-electrometer-first. From which share of radium atoms on each instrument sees it."""

from _f6_11 import FULL, GREY, INK, SLIP, SOURCE, bold, figure, math, page, rect, say, share

BALANCE = share(138)                                    # one unit above barium: 1/88
LIGHT = 1 / 5000                                        # 0.02 percent, page 19
RAYS = LIGHT / 5000                                     # "several thousand times"


@figure("f6-11-electrometer-first", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="Three bars over a scale of the share of radium, from one in a thousand million at the left to pure radium at the right, each step ten times the step before. The bar of the balance begins at about one in ninety. The bar of the spectrum begins at one in 5000. "
            "The bar of the electrometer goes on far to the left, and its left end is not sharp.")
def first(c):
    page(c, FULL, 2.1)
    x = lambda s: 12.9 + 1.12 * math.log10(s)
    for k in range(10):
        c.segment((x(10.0**-k), 1.15), (x(10.0**-k), 5.0), color="#E5E7EB", width=0.6)
        c.segment((x(10.0**-k), 1.07), (x(10.0**-k), 1.2), color=GREY, width=1.0)
    c.segment((x(1e-9), 1.15), (x(1), 1.15), color=GREY, width=1.2)
    for s, w in ((1, "all"), (1e-3, "1 in 1000"), (1e-6, "1 in a million"), (1e-9, "1 in $10^9$")):
        say(c, x(s), 0.78, w, color=GREY)
    say(c, 7.6, 0.25, "share of radium in the barium", color=GREY)
    for y, s, name, col in ((4.35, BALANCE, "balance", INK), (3.15, LIGHT, "line in the light", SOURCE), (1.95, RAYS, "rays", SLIP)):
        rect(c, x(s), y - 0.3, x(1), y + 0.3, col, col, 0.8)
        say(c, x(s) - 0.18 if name != "rays" else x(s) - 0.95, y, bold(name) + {"balance": ": from 1 in 90 on", "line in the light": ": from 1 in 5000 on", "rays": ""}[name], pos="left")
    for k in range(4):                                  # the end of the lowest bar is not sharp
        a = x(RAYS) - 0.2 * k
        rect(c, a - 0.12, 1.65, a - 0.02, 2.25, SLIP, SLIP, 0.3)
    say(c, 8.4, 1.95, "thousands of times further down", color="white")
