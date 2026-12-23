"""P3, Chapter 4, fig:one-real-events-on-a-scale. Work out divided by work in, for more and more steps."""

from _p3_04 import BIG, GREY, STOCK, WORK, page, say, steps, tint

from chb.figlib import FULL, figure

H = 1.75
SHARE = {n: steps(n)[0] / steps(n)[1] for n in (1, 2, 5, 20)}
assert {n: round(100 * s) for n, s in SHARE.items()} == {1: 50, 2: 70, 5: 87, 20: 96}


@figure("p3-04-real-events-on-a-scale", size=(FULL, H), kind="graph",
        alt="A scale from 0 to 100 percent. At 0 stands a gas that streams into an empty flask. One step gives 50 percent, two steps 70, five steps 87 and twenty steps "
            "96 percent. At 100 stands the slowest path, with an open mark.")
def scale(c):
    page(c, FULL, H)
    x0, x1, y = 1.25, 12.2, 2.1
    at = lambda s: x0 + (x1 - x0) * s
    c.polygon([(x0, y - 0.13), (x1, y - 0.13), (x1, y + 0.13), (x0, y + 0.13)], fill=tint(WORK, 0.75), color=None)
    c.segment((x0, y), (x1, y), color=STOCK, width=0.9)
    for s in (0, 0.25, 0.5, 0.75, 1):
        c.segment((at(s), y - 0.18), (at(s), y - 0.02), color=STOCK, width=0.8)
        say(c, at(s), y - 0.2, f"{100 * s:.0f} \\%", "mutedtext", "below", gap=2)
    c.circle((at(0), y), 0.12, color=None, fill=WORK)
    say(c, 0, y + 1.3, "into an empty", pos="right", gap=0)
    say(c, 0, y + 0.88, "flask", pos="right", gap=0)
    for n, up in ((1, 0.5), (2, 0.5), (5, 0.5), (20, 1.1)):
        x = at(SHARE[n])
        c.segment((x, y), (x, y + up), color=GREY, width=0.5)
        c.circle((x, y), 0.12, color=None, fill=WORK)
        say(c, x, y + up, "1 step" if n == 1 else f"{n} steps", pos="above", gap=1)
    c.circle((x1, y), 0.13, color=WORK, fill="white", width=1.4)
    say(c, BIG, y + 0.75, "slowest", WORK, "left", gap=0)
    say(c, BIG, y + 0.36, "path", WORK, "left", gap=0)
    say(c, (x0 + x1) / 2, 0.55, "work won on the way out, divided by the work for the way in", "mutedtext")
