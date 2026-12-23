"""P3, Chapter 4, fig:one-nearly-balanced. The price of heat over a gap, in entropy and in time."""

from _p3_04 import BIG, COLD, ENTROPY, GREY, HEAT, ROOM, STOCK, page, say, tint

from chb.figlib import FULL, figure

H = 2.6
GAPS = (20, 2, 0.2)
MADE = [1000 / ROOM - 1000 / (ROOM + g) for g in GAPS]
assert [f"{x:.3g}" for x in MADE] == ["0.218", "0.0231", "0.00233"]


@figure("p3-04-nearly-balanced", size=(FULL, H), kind="drawing",
        alt="Three pairs of a plate and a room. With a gap of 20 kelvin the new entropy is 0.218 joules per kelvin and the time is 1. With 2 kelvin it is 0.0231 and "
            "the time is 10. With 0.2 kelvin it is 0.00233 and the time is 100. The bars of the entropy shrink while the bars of the time grow.")
def gaps(c):
    page(c, FULL, H)
    left, step = 2.75, 3.7
    say(c, 0, 5.55, "the gap", pos="right", gap=0)
    say(c, 0, 3.0, "new entropy", ENTROPY, "right", gap=0)
    say(c, 0, 1.0, "time", pos="right", gap=0)
    for k, (g, s) in enumerate(zip(GAPS, MADE, strict=True)):
        x = left + k * step
        hot = 4.75 + 1.3 * (0.18 + 0.82 * [1, 0.4, 0.1][k])
        c.polygon([(x, 4.75), (x + 1.2, 4.75), (x + 1.2, hot), (x, hot)], fill=tint(HEAT, 0.55), color=HEAT, width=0.9)
        c.polygon([(x + 1.75, 4.75), (x + 2.95, 4.75), (x + 2.95, 4.98), (x + 1.75, 4.98)], fill=tint(COLD, 0.6), color=COLD, width=0.9)
        c.arrow((x + 1.26, 4.87), (x + 1.7, 4.87), color=HEAT, width=[2.6, 1.4, 0.7][k])
        say(c, x + 0.6, 4.72, "plate", "mutedtext", "below", gap=1)
        say(c, x + 2.35, 4.72, "room", "mutedtext", "below", gap=1)
        say(c, x + 2.35, 5.75, f"${g:g}$ K", HEAT, size="normalsize")
        c.polygon([(x, 2.85), (x + 2.95 * s / MADE[0], 2.85), (x + 2.95 * s / MADE[0], 3.2), (x, 3.2)], fill=tint(ENTROPY, 0.5), color=ENTROPY, width=0.7)
        say(c, x, 2.5, f"${s:.3g}$ J/K", ENTROPY, "right", gap=0)
        t = 10 ** (k - 2)
        c.polygon([(x, 0.85), (x + 2.95 * t, 0.85), (x + 2.95 * t, 1.2), (x, 1.2)], fill=tint(GREY, 0.5), color=STOCK, width=0.7)
        say(c, x, 0.5, f"$\\times {10 ** k}$", pos="right", gap=0)
    assert left + 2 * step + 2.95 < BIG
